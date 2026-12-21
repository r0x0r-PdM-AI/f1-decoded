"""Driver photos from Wikimedia Commons, with the credit each licence requires.

Jolpica gives every driver a Wikipedia article. That article's lead image is
looked up on Commons, and the photo is kept only when Commons hosts it under a
free licence (CC BY, CC BY-SA, CC0, UK Open Government Licence or public domain). Anything else, including
non-free images stored only on English Wikipedia, is skipped and the site keeps
its grey placeholder for that driver.
"""

import html
import re
from urllib.parse import unquote, urlsplit, urlunsplit

import requests

from config import JOLPICA_BASE_URL, get_season
from db import get_connection

WIKIPEDIA_API = "https://en.wikipedia.org/w/api.php"
COMMONS_API = "https://commons.wikimedia.org/w/api.php"
# Wikimedia asks API clients to identify themselves.
HEADERS = {"User-Agent": "F1Decoded/1.0 (https://github.com/r0x0r-PdM-AI/f1-decoded)"}
THUMB_WIDTH = 400
BATCH_SIZE = 50  # Wikimedia's limit on titles per query
TIMEOUT = 15


def _batches(items, size=BATCH_SIZE):
    for start in range(0, len(items), size):
        yield items[start:start + size]


def _strip_query(url):
    """Drop tracking parameters Wikimedia adds to file URLs."""
    if not url:
        return None
    parts = urlsplit(url)
    return urlunsplit((parts.scheme, parts.netloc, parts.path, "", ""))


def _plain_text(value):
    """Turn Commons' HTML metadata (e.g. an author link) into plain text."""
    if not value:
        return ""
    text = re.sub(r"<[^>]+>", " ", str(value))
    return re.sub(r"\s+", " ", html.unescape(text)).strip()


def is_free_license(short_name):
    """True for licences that allow reuse with attribution or without conditions."""
    name = (short_name or "").strip().lower()
    if not name:
        return False
    # Non-commercial and no-derivatives licences are not free; Commons rejects them,
    # but check anyway in case a file slips through.
    if re.search(r"\b(nc|nd)\b", name.replace("-", " ")):
        return False
    return (
        name.startswith("cc by")
        or name.startswith("cc-by")
        or name.startswith("cc0")
        # UK Open Government Licence: free reuse with attribution, like CC BY.
        or name.startswith("ogl")
        or name.startswith("open government licence")
        or name.startswith("public domain")
        or name == "pd"
        or name.startswith("pd-")
    )


def _title_from_url(url):
    """Wikipedia article title from a URL like https://en.wikipedia.org/wiki/Nico_H%C3%BClkenberg."""
    if not url or "/wiki/" not in url:
        return None
    return unquote(url.split("/wiki/", 1)[1]).replace("_", " ")


def fetch_wikipedia_titles(season=None):
    """Map Jolpica driverId -> Wikipedia article title for every driver in the season."""
    season = season or get_season()
    response = requests.get(f"{JOLPICA_BASE_URL}/{season}/drivers.json?limit=100", timeout=TIMEOUT)
    response.raise_for_status()
    drivers = response.json()["MRData"]["DriverTable"]["Drivers"]
    titles = {}
    for driver in drivers:
        title = _title_from_url(driver.get("url"))
        if title:
            titles[driver["driverId"]] = title
    return titles


def lookup_lead_images(titles):
    """Map each article title to the file name of its lead image (no 'File:' prefix)."""
    images = {}
    for batch in _batches(list(titles)):
        response = requests.get(
            WIKIPEDIA_API,
            params={
                "action": "query",
                "format": "json",
                "formatversion": "2",
                "redirects": "1",
                "prop": "pageimages",
                "piprop": "name",
                "titles": "|".join(batch),
            },
            headers=HEADERS,
            timeout=TIMEOUT,
        )
        response.raise_for_status()
        query = response.json().get("query", {})

        # Follow the API's title rewrites back to the title that was asked for.
        renamed = {}
        for step in query.get("normalized", []) + query.get("redirects", []):
            renamed[step["from"]] = step["to"]

        def resolve(title):
            seen = set()
            while title in renamed and title not in seen:
                seen.add(title)
                title = renamed[title]
            return title

        by_final_title = {page["title"]: page.get("pageimage") for page in query.get("pages", [])}
        for title in batch:
            image = by_final_title.get(resolve(title))
            if image:
                images[title] = image
    return images


def lookup_commons_files(file_names):
    """Licence, author and thumbnail for each file, for files hosted on Commons only."""
    files = {}
    for batch in _batches(list(file_names)):
        response = requests.get(
            COMMONS_API,
            params={
                "action": "query",
                "format": "json",
                "formatversion": "2",
                "prop": "imageinfo",
                "iiprop": "url|extmetadata",
                "iiurlwidth": str(THUMB_WIDTH),
                "iiextmetadatafilter": "LicenseShortName|LicenseUrl|Artist|Credit|AttributionRequired",
                "titles": "|".join(f"File:{name}" for name in batch),
            },
            headers=HEADERS,
            timeout=TIMEOUT,
        )
        response.raise_for_status()
        query = response.json().get("query", {})

        renamed = {step["to"]: step["from"] for step in query.get("normalized", [])}
        for page in query.get("pages", []):
            # "missing" means the file is not on Commons, e.g. a non-free image
            # uploaded only to English Wikipedia.
            if page.get("missing") or not page.get("imageinfo"):
                continue
            info = page["imageinfo"][0]
            meta = info.get("extmetadata", {})

            def field(key):
                return (meta.get(key) or {}).get("value")

            license_name = _plain_text(field("LicenseShortName"))
            if not is_free_license(license_name):
                continue

            author = _plain_text(field("Artist")) or _plain_text(field("Credit"))
            no_conditions = license_name.lower().startswith(("cc0", "public domain", "pd"))
            attribution_required = (
                not no_conditions
                and str(field("AttributionRequired") or "true").lower() != "false"
            )
            if not author and attribution_required:
                continue  # can't give the credit the licence asks for

            asked_title = renamed.get(page["title"], page["title"])
            name = asked_title.split(":", 1)[1] if ":" in asked_title else asked_title
            files[name] = {
                "photo_url": _strip_query(info.get("thumburl") or info.get("url")),
                "photo_credit": author or None,
                "photo_license": license_name,
                "photo_license_url": _strip_query(field("LicenseUrl")),
                "photo_source_url": _strip_query(info.get("descriptionurl")),
            }
    return files


def update_driver_photos(season=None, refresh=False):
    """Store a freely licensed photo and its credit for drivers in the season.

    Only drivers not yet checked are looked up, unless refresh is True. The
    database is rebuilt on every deploy, so photos are refreshed then.
    Returns the number of drivers given a photo.
    """
    from fetcher.jolpica import DRIVER_ID_MAP

    season = season or get_season()
    conn = get_connection()
    try:
        query = "SELECT slug FROM drivers" if refresh else "SELECT slug FROM drivers WHERE photo_checked = 0"
        wanted = {row["slug"] for row in conn.execute(query).fetchall()}
        if not wanted:
            return 0

        try:
            titles_by_jolpica_id = fetch_wikipedia_titles(season)
        except Exception as e:
            print(f"Error fetching driver Wikipedia links: {e}")
            return 0

        titles_by_slug = {}
        for jolpica_id, title in titles_by_jolpica_id.items():
            slug = DRIVER_ID_MAP.get(jolpica_id, jolpica_id)
            if slug in wanted:
                titles_by_slug[slug] = title
        if not titles_by_slug:
            return 0

        try:
            images = lookup_lead_images(set(titles_by_slug.values()))
            files = lookup_commons_files(set(images.values()))
        except Exception as e:
            print(f"Error fetching driver photos from Wikimedia: {e}")
            return 0  # leave drivers unchecked so the next run tries again

        added = 0
        with conn:
            for slug, title in titles_by_slug.items():
                photo = files.get(images.get(title))
                if photo:
                    added += 1
                    conn.execute(
                        """
                        UPDATE drivers
                        SET photo_url = ?, photo_credit = ?, photo_license = ?,
                            photo_license_url = ?, photo_source_url = ?, photo_checked = 1
                        WHERE slug = ?
                        """,
                        (
                            photo["photo_url"],
                            photo["photo_credit"],
                            photo["photo_license"],
                            photo["photo_license_url"],
                            photo["photo_source_url"],
                            slug,
                        ),
                    )
                else:
                    conn.execute(
                        """
                        UPDATE drivers
                        SET photo_url = NULL, photo_credit = NULL, photo_license = NULL,
                            photo_license_url = NULL, photo_source_url = NULL, photo_checked = 1
                        WHERE slug = ?
                        """,
                        (slug,),
                    )
        print(f"Driver photos: {added} of {len(titles_by_slug)} drivers have a freely licensed photo")
        return added
    finally:
        conn.close()


if __name__ == "__main__":
    update_driver_photos(refresh=True)
