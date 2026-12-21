"""Season selection for F1 Decoded.

The site shows the latest season that has at least one finished race.
Through the winter that is still the season just ended; it moves to the
new season on its own once the first race has results. The choice is made
at startup and re-checked before every scheduled fetch.

Set F1_SEASON to pin a season and skip detection.
"""

import os
from datetime import datetime, timezone

import requests

JOLPICA_BASE_URL = "https://api.jolpi.ca/ergast/f1"

# The season whose driver lineup f1_data.py describes. Used only as a last
# resort when Jolpica can't be reached and the database is empty.
LINEUP_SEASON = 2026

# Days after a season's final race before the dashboard stops showing the
# finished season and starts looking ahead to the next one.
COMING_SOON_DELAY_DAYS = int(os.environ.get("F1_COMING_SOON_DELAY_DAYS", "14"))

_active_season = None


def _has_finished_race(season):
    """True/False if Jolpica answered, None if it couldn't be reached."""
    try:
        response = requests.get(f"{JOLPICA_BASE_URL}/{season}/last/results.json", timeout=10)
        response.raise_for_status()
        races = response.json()["MRData"]["RaceTable"]["Races"]
        return bool(races)
    except Exception as e:
        print(f"[season] Could not check season {season}: {e}")
        return None


def detect_season():
    """Latest season with a finished race: this year, else last year. None if unknown."""
    override = os.environ.get("F1_SEASON")
    if override:
        return int(override)

    year = datetime.now(timezone.utc).year
    for season in (year, year - 1):
        finished = _has_finished_race(season)
        if finished is None:
            return None
        if finished:
            return season
    return None


def _latest_season_in_db():
    try:
        from db import get_connection

        conn = get_connection()
        try:
            row = conn.execute("SELECT MAX(season) AS season FROM races").fetchone()
            return row["season"] if row and row["season"] else None
        finally:
            conn.close()
    except Exception:
        return None


def refresh_season():
    """Re-detect the active season. Keeps the previous value if detection fails."""
    global _active_season
    detected = detect_season()
    if detected is not None:
        if detected != _active_season:
            print(f"[season] Active season: {detected}")
        _active_season = detected
    elif _active_season is None:
        _active_season = _latest_season_in_db() or LINEUP_SEASON
        print(f"[season] Detection failed; using {_active_season}")
    return _active_season


def get_season():
    """The active season, detecting it on first use."""
    if _active_season is None:
        refresh_season()
    return _active_season
