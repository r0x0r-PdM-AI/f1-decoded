import json
import os

DATA_DIR = os.path.join(os.path.dirname(__file__), "data")


def _read_json(filename):
    file_path = os.path.join(DATA_DIR, filename)
    try:
        with open(file_path, "r", encoding="utf-8") as f:
            return json.load(f)
    except (FileNotFoundError, json.JSONDecodeError, OSError):
        return None


def get_driver_standings():
    """Return cached driver standings data."""
    return _read_json("driver_standings.json")


def get_constructor_standings():
    """Return cached constructor standings data."""
    return _read_json("constructor_standings.json")


def get_schedule():
    """Return cached race schedule data."""
    return _read_json("schedule.json")


def get_last_race_results():
    """Return cached last race results data."""
    return _read_json("last_race_results.json")


def get_last_updated():
    """Return the cache last-updated timestamp string."""
    data = _read_json("last_updated.json")
    if not isinstance(data, dict):
        return None
    return data.get("timestamp")
