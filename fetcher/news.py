"""News fetcher for aggregating recent F1 headlines from multiple RSS feeds."""

import calendar

import feedparser
import requests

# feedparser has no timeout of its own, so fetch the feed with one first.
FEED_TIMEOUT = 10


FEEDS = [
    {"url": "https://www.autosport.com/rss/f1/news", "source": "Autosport"},
    {"url": "https://www.motorsport.com/rss/f1/news", "source": "Motorsport.com"},
    {"url": "https://the-race.com/feed", "source": "The Race"},
    {"url": "https://www.racefans.net/feed", "source": "RaceFans"},
    {"url": "https://feeds.bbci.co.uk/sport/formula1/rss.xml", "source": "BBC Sport"},
]


NEWS: list[dict] = []


def fetch_news() -> None:
    merged_entries = []

    for feed in FEEDS:
        try:
            response = requests.get(feed["url"], timeout=FEED_TIMEOUT)
            response.raise_for_status()
            parsed_feed = feedparser.parse(response.content)
            entries = getattr(parsed_feed, "entries", None)
            if not entries:
                continue

            for entry in entries:
                merged_entries.append(
                    {
                        "headline": entry.get("title", "").strip(),
                        "category": feed["source"],
                        "published": entry.get("published_parsed"),
                        "link": entry.get("link", ""),
                    }
                )
        except Exception:
            continue

    merged_entries = [entry for entry in merged_entries if entry["headline"]]
    merged_entries.sort(
        key=lambda entry: (
            entry["published"] is None,
            -calendar.timegm(entry["published"]) if entry["published"] is not None else 0,
        )
    )

    top_news = [
        {"headline": entry["headline"], "category": entry["category"], "link": entry["link"]}
        for entry in merged_entries[:4]
    ]

    NEWS.clear()
    NEWS.extend(top_news)