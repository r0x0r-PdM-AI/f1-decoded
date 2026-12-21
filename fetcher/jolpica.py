"""Jolpica API client for F1 Decoded. Fetches and caches F1 data locally as JSON."""

import json
import os
import re
import unicodedata
from datetime import datetime, timezone

import requests

from config import JOLPICA_BASE_URL, get_season, refresh_season
from db import get_connection

# /ergast/f1 is a legacy-compatible path maintained by Jolpica.
BASE_URL = JOLPICA_BASE_URL
DATA_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "data"))
# Every fetch names its season explicitly. Jolpica's "current" flips to the new
# year on 1 January, long before the new season has any results.

# Maps Jolpica driver IDs to F1 Decoded driver slugs.
DRIVER_ID_MAP = {
	"max_verstappen": "max-verstappen",
	"leclerc": "charles-leclerc",
	"russell": "george-russell",
	"norris": "lando-norris",
	"hamilton": "lewis-hamilton",
	"piastri": "oscar-piastri",
	"alonso": "fernando-alonso",
	"gasly": "pierre-gasly",
	"albon": "alexander-albon",
	"ocon": "esteban-ocon",
	"stroll": "lance-stroll",
	"hulkenberg": "nico-hulkenberg",
	"sainz": "carlos-sainz",
	"bottas": "valtteri-bottas",
	"bearman": "oliver-bearman",
	"colapinto": "franco-colapinto",
	"antonelli": "kimi-antonelli",
	"hadjar": "isack-hadjar",
	"lawson": "liam-lawson",
	"perez": "sergio-perez",
	"bortoleto": "gabriel-bortoleto",
	"arvid_lindblad": "arvid-lindblad",
}

def driver_slug(driver):
    """F1 Decoded slug for a Jolpica Driver object.

    Known drivers use DRIVER_ID_MAP. Anyone else (a new driver or a stand-in)
    gets a hyphenated slug from their name, e.g. Rafael Câmara -> rafael-camara,
    so their page links look like everyone else's.
    """
    driver_id = driver["driverId"]
    if driver_id in DRIVER_ID_MAP:
        return DRIVER_ID_MAP[driver_id]
    name = f"{driver.get('givenName', '')} {driver.get('familyName', '')}".strip() or driver_id
    ascii_name = unicodedata.normalize("NFKD", name).encode("ascii", "ignore").decode("ascii")
    return re.sub(r"[^a-z0-9]+", "-", ascii_name.lower()).strip("-") or driver_id.replace("_", "-")


# Maps Jolpica constructor IDs to F1 Decoded team slugs.
CONSTRUCTOR_ID_MAP = {
	"mercedes": "mercedes",
	"ferrari": "ferrari",
	"red_bull": "red-bull",
	"mclaren": "mclaren",
	"aston_martin": "aston-martin",
	"alpine": "alpine",
	"williams": "williams",
	"rb": "racing-bulls",
	"haas": "haas",
	"audi": "audi",
	"cadillac": "cadillac",
}

POSITION_DISPLAY_MAP = {
    "R": "RET",
    "D": "DSQ",
    "W": "WTD",
    "F": "DNQ",
    "N": "NC",
    "E": "EXC",
}


def _parse_race_results_payload(race):
    results = []
    for entry in race["Results"]:
        constructor_id_raw = entry["Constructor"]["constructorId"]
        results.append({
            "position": int(entry["positionText"]) if entry["positionText"].isdigit() else None,
            "position_display": POSITION_DISPLAY_MAP.get(entry["positionText"], entry["positionText"]),
            "driver_id": driver_slug(entry["Driver"]),
            "code": entry["Driver"]["code"],
            "first_name": entry["Driver"]["givenName"],
            "last_name": entry["Driver"]["familyName"],
            "team_id": CONSTRUCTOR_ID_MAP.get(constructor_id_raw, constructor_id_raw),
            "grid": int(entry["grid"]),
            "laps": int(entry["laps"]),
            "status": entry["status"],
            "points": float(entry["points"]),
            "race_time": entry.get("Time", {}).get("time", None),
            "fastest_lap": entry.get("FastestLap", {}).get("Time", {}).get("time", None),
            "fastest_lap_rank": int(entry.get("FastestLap", {}).get("rank", 0)),
        })

    return {
        "round": int(race["round"]),
        "race_name": race["raceName"],
        "date": race["date"],
        "results": results,
    }


def _ensure_team(conn, slug, name=None, nationality=None):
    """Return the team's id, adding a minimal row for a team new to the lineup."""
    row = conn.execute("SELECT id FROM teams WHERE slug = ?", (slug,)).fetchone()
    if row is not None:
        return row["id"]
    conn.execute(
        "INSERT INTO teams (slug, name, nationality) VALUES (?, ?, ?)",
        (slug, name or slug.replace("-", " ").title(), nationality),
    )
    print(f"Added team '{slug}' from Jolpica (no colour or car details yet)")
    return conn.execute("SELECT id FROM teams WHERE slug = ?", (slug,)).fetchone()["id"]


def _ensure_driver_in_season(conn, entry, season):
    """Return the driver's id, adding the driver and their team for this season if missing.

    This lets a new season's lineup come from Jolpica's standings instead of f1_data.py.
    """
    row = conn.execute("SELECT id FROM drivers WHERE slug = ?", (entry["driver_id"],)).fetchone()
    if row is None:
        name = f"{entry.get('first_name', '')} {entry.get('last_name', '')}".strip() or entry["driver_id"]
        number = entry.get("number")
        conn.execute(
            """
            INSERT INTO drivers (slug, name, first_name, last_name, code, nationality, number)
            VALUES (?, ?, ?, ?, ?, ?, ?)
            """,
            (
                entry["driver_id"],
                name,
                entry.get("first_name"),
                entry.get("last_name"),
                entry.get("code"),
                entry.get("nationality"),
                int(number) if number and str(number).isdigit() else None,
            ),
        )
        print(f"Added driver '{entry['driver_id']}' from Jolpica")
        row = conn.execute("SELECT id FROM drivers WHERE slug = ?", (entry["driver_id"],)).fetchone()

    driver_id = row["id"]
    has_season = conn.execute(
        "SELECT 1 FROM driver_team_seasons WHERE driver_id = ? AND season = ?",
        (driver_id, season),
    ).fetchone()
    if has_season is None and entry.get("team_id"):
        team_id = _ensure_team(conn, entry["team_id"])
        conn.execute(
            """
            INSERT INTO driver_team_seasons (driver_id, team_id, season, round_from, round_to)
            VALUES (?, ?, ?, 1, NULL)
            """,
            (driver_id, team_id, season),
        )
    return driver_id


def write_to_db(driver_standings, constructor_standings, schedule, race_results_data, season=None):
    season = season or get_season()
    conn = get_connection()
    try:
        conn.execute("BEGIN")

        if constructor_standings:
            for entry in constructor_standings:
                _ensure_team(conn, entry["team_id"], entry.get("name"), entry.get("nationality"))

        if driver_standings:
            has_null_codes = conn.execute(
                "SELECT 1 FROM drivers WHERE code IS NULL LIMIT 1"
            ).fetchone()
            if has_null_codes:
                for entry in driver_standings:
                    conn.execute(
                        """
                        UPDATE drivers
                        SET first_name = ?, last_name = ?, code = ?
                        WHERE slug = ? AND code IS NULL
                        """,
                        (
                            entry.get("first_name"),
                            entry.get("last_name"),
                            entry.get("code"),
                            entry["driver_id"],
                        ),
                    )

            for entry in driver_standings:
                driver_row = {"id": _ensure_driver_in_season(conn, entry, season)}

                conn.execute(
                    """
                    INSERT OR REPLACE INTO driver_standings
                        (season, driver_id, position, points, wins)
                    VALUES (?, ?, ?, ?, ?)
                    """,
                    (
                        season,
                        driver_row["id"],
                        entry.get("position"),
                        entry.get("points", 0),
                        entry.get("wins", 0),
                    ),
                )

        if constructor_standings:
            for entry in constructor_standings:
                team_row = conn.execute(
                    "SELECT id FROM teams WHERE slug = ?",
                    (entry["team_id"],),
                ).fetchone()
                if team_row is None:
                    print(f"Warning: missing team for standings slug '{entry['team_id']}'")
                    continue

                conn.execute(
                    """
                    INSERT OR REPLACE INTO constructor_standings
                        (season, team_id, position, points, wins)
                    VALUES (?, ?, ?, ?, ?)
                    """,
                    (
                        season,
                        team_row["id"],
                        entry.get("position"),
                        entry.get("points", 0),
                        entry.get("wins", 0),
                    ),
                )

        if schedule:
            for entry in schedule:
                conn.execute(
                    """
                    INSERT OR REPLACE INTO schedule
                        (season, round, race_name, circuit_name, locality,
                         country, date, time_utc)
                    VALUES (?, ?, ?, ?, ?, ?, ?, ?)
                    """,
                    (
                        season,
                        entry["round"],
                        entry["race_name"],
                        entry.get("circuit_name"),
                        entry.get("locality"),
                        entry.get("country"),
                        entry["date"],
                        entry.get("time_utc"),
                    ),
                )

        if race_results_data is not None:
            fastest_lap_driver_id = None
            for result in race_results_data.get("results", []):
                if result.get("fastest_lap_rank") == 1:
                    fastest_driver_row = conn.execute(
                        "SELECT id FROM drivers WHERE slug = ?",
                        (result["driver_id"],),
                    ).fetchone()
                    if fastest_driver_row is not None:
                        fastest_lap_driver_id = fastest_driver_row["id"]
                    break

            existing_race_row = conn.execute(
                "SELECT id FROM races WHERE season = ? AND round = ?",
                (season, race_results_data["round"]),
            ).fetchone()
            if existing_race_row is not None:
                conn.execute(
                    "DELETE FROM race_results WHERE race_id = ?",
                    (existing_race_row["id"],),
                )

            conn.execute(
                """
                INSERT OR REPLACE INTO races (season, round, fastest_lap_driver_id)
                VALUES (?, ?, ?)
                """,
                (season, race_results_data["round"], fastest_lap_driver_id),
            )

            race_row = conn.execute(
                "SELECT id FROM races WHERE season = ? AND round = ?",
                (season, race_results_data["round"]),
            ).fetchone()

            if race_row is None:
                raise RuntimeError(
                    f"Failed to resolve race for season {season}, round {race_results_data['round']}"
                )

            for result in race_results_data.get("results", []):
                driver_row = conn.execute(
                    "SELECT id FROM drivers WHERE slug = ?",
                    (result["driver_id"],),
                ).fetchone()
                team_row = conn.execute(
                    "SELECT id FROM teams WHERE slug = ?",
                    (result["team_id"],),
                ).fetchone()

                if driver_row is None or team_row is None:
                    print(
                        f"Warning: skipping race result for driver '{result['driver_id']}' "
                        f"and team '{result['team_id']}' (missing id mapping)."
                    )
                    continue

                conn.execute(
                    """
                    INSERT OR REPLACE INTO race_results
                        (race_id, driver_id, team_id, position, position_display, grid, laps,
                         status, points, finish_time, fastest_lap)
                    VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
                    """,
                    (
                        race_row["id"],
                        driver_row["id"],
                        team_row["id"],
                        result.get("position"),
                        result.get("position_display"),
                        result.get("grid"),
                        result.get("laps"),
                        result.get("status"),
                        result.get("points"),
                        result.get("race_time"),
                        result.get("fastest_lap"),
                    ),
                )

        conn.commit()
        return True
    except Exception as e:
        conn.rollback()
        print(f"Error writing to database: {e}")
        return False
    finally:
        conn.close()


def fetch_race_results_by_round(season, round):
    try:
        response = requests.get(f"{BASE_URL}/{season}/{round}/results.json")
        response.raise_for_status()
        data = response.json()
        race = data["MRData"]["RaceTable"]["Races"][0]
        return _parse_race_results_payload(race)
    except Exception as e:
        print(f"Error fetching race results for round {round}: {e}")
        return None


def backfill_missing_rounds(season=None):
    season = season or get_season()
    conn = get_connection()
    try:
        scheduled_rounds = conn.execute(
            """
            SELECT round, date FROM schedule
            WHERE season = ? AND date < date('now')
            ORDER BY round
            """,
            (season,),
        ).fetchall()
        existing_rounds = {
            row["round"]
            for row in conn.execute(
                "SELECT round FROM races WHERE season = ?",
                (season,),
            ).fetchall()
        }
    finally:
        conn.close()

    for row in scheduled_rounds:
        round_number = row["round"]
        if round_number in existing_rounds:
            continue

        race_results_data = fetch_race_results_by_round(season, round_number)
        if race_results_data and write_to_db(None, None, None, race_results_data, season=season):
            print(f"Backfilled round {round_number}")
        else:
            print(f"Warning: failed to backfill round {round_number}")

def fetch_driver_standings(season=None):
    season = season or get_season()
    try:
        response = requests.get(f"{BASE_URL}/{season}/driverStandings.json")
        response.raise_for_status()
        data = response.json()
        standings = data["MRData"]["StandingsTable"]["StandingsLists"][0]["DriverStandings"]
        result = []
        for entry in standings:
            constructor_id_raw = entry["Constructors"][0]["constructorId"]
            result.append({
                "position": int(entry["positionText"]) if entry["positionText"] != "-" else None,
                "driver_id": driver_slug(entry["Driver"]),
                "code": entry["Driver"]["code"],
                "first_name": entry["Driver"]["givenName"],
                "last_name": entry["Driver"]["familyName"],
                "nationality": entry["Driver"]["nationality"],
                "number": entry["Driver"].get("permanentNumber"),
                "team_id": CONSTRUCTOR_ID_MAP.get(constructor_id_raw, constructor_id_raw),
                "points": float(entry["points"]),
                "wins": int(entry["wins"]),
            })
        return result
    except Exception as e:
        print(f"Error fetching driver standings: {e}")
        return []


def fetch_constructor_standings(season=None):
    season = season or get_season()
    try:
        response = requests.get(f"{BASE_URL}/{season}/constructorStandings.json")
        response.raise_for_status()
        data = response.json()
        standings = data["MRData"]["StandingsTable"]["StandingsLists"][0]["ConstructorStandings"]
        result = []
        for entry in standings:
            constructor_id_raw = entry["Constructor"]["constructorId"]
            result.append({
                "position": int(entry["positionText"]) if entry["positionText"] != "-" else None,
                "team_id": CONSTRUCTOR_ID_MAP.get(constructor_id_raw, constructor_id_raw),
                "name": entry["Constructor"]["name"],
                "nationality": entry["Constructor"]["nationality"],
                "points": float(entry["points"]),
                "wins": int(entry["wins"]),
            })
        return result
    except Exception as e:
        print(f"Error fetching constructor standings: {e}")
        return []


def fetch_schedule(season=None):
    season = season or get_season()
    try:
        response = requests.get(f"{BASE_URL}/{season}.json")
        response.raise_for_status()
        data = response.json()
        races = data["MRData"]["RaceTable"]["Races"]
        result = []
        for entry in races:
            result.append({
                "round": int(entry["round"]),
                "race_name": entry["raceName"],
                "circuit_name": entry["Circuit"]["circuitName"],
                "locality": entry["Circuit"]["Location"]["locality"],
                "country": entry["Circuit"]["Location"]["country"],
                "date": entry["date"],
                "time_utc": entry.get("time", None),
            })
        return result
    except Exception as e:
        print(f"Error fetching schedule: {e}")
        return []


def fetch_last_race_results(season=None):
    season = season or get_season()
    try:
        response = requests.get(f"{BASE_URL}/{season}/last/results.json")
        response.raise_for_status()
        data = response.json()
        race = data["MRData"]["RaceTable"]["Races"][0]
        return _parse_race_results_payload(race)
    except Exception as e:
        print(f"Error fetching last race results: {e}")
        return None


def fetch_all(season=None):
    # Re-check the active season so the site moves to a new season after its first race.
    season = season or refresh_season()
    try:
        os.makedirs(DATA_DIR, exist_ok=True)

        driver_standings = fetch_driver_standings(season=season)
        constructor_standings = fetch_constructor_standings(season=season)
        schedule = fetch_schedule(season=season)
        last_race_results = fetch_last_race_results(season=season)

        write_to_db(
            driver_standings,
            constructor_standings,
            schedule,
            last_race_results,
            season=season,
        )

        # Keep next season's calendar so the dashboard can count down to its
        # opener over the winter. Jolpica returns an empty list until it's published.
        next_schedule = fetch_schedule(season=season + 1)
        if next_schedule:
            write_to_db(None, None, next_schedule, None, season=season + 1)

        # Photos are looked up once per driver; later runs only check new drivers.
        from fetcher.photos import update_driver_photos
        update_driver_photos(season=season)

        if driver_standings:
            driver_path = os.path.join(DATA_DIR, "driver_standings.json")
            with open(driver_path, "w", encoding="utf-8") as f:
                json.dump(driver_standings, f, indent=2, ensure_ascii=False)
            print(f"Wrote {driver_path}")
        else:
            print("Skipped driver_standings.json (no data)")

        if constructor_standings:
            constructor_path = os.path.join(DATA_DIR, "constructor_standings.json")
            with open(constructor_path, "w", encoding="utf-8") as f:
                json.dump(constructor_standings, f, indent=2, ensure_ascii=False)
            print(f"Wrote {constructor_path}")
        else:
            print("Skipped constructor_standings.json (no data)")

        if schedule:
            schedule_path = os.path.join(DATA_DIR, "schedule.json")
            with open(schedule_path, "w", encoding="utf-8") as f:
                json.dump(schedule, f, indent=2, ensure_ascii=False)
            print(f"Wrote {schedule_path}")
        else:
            print("Skipped schedule.json (no data)")

        if last_race_results:
            last_race_path = os.path.join(DATA_DIR, "last_race_results.json")
            with open(last_race_path, "w", encoding="utf-8") as f:
                json.dump(last_race_results, f, indent=2, ensure_ascii=False)
            print(f"Wrote {last_race_path}")
        else:
            print("Skipped last_race_results.json (no data)")

        last_updated_path = os.path.join(DATA_DIR, "last_updated.json")
        with open(last_updated_path, "w", encoding="utf-8") as f:
            json.dump({"timestamp": datetime.now(timezone.utc).isoformat()}, f, indent=2, ensure_ascii=False)
        print(f"Wrote {last_updated_path}")

        return True
    except Exception as e:
        print(f"Error fetching all data: {e}")
        return False


if __name__ == "__main__":
    fetch_all()