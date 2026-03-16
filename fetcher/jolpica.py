"""Jolpica API client for F1 Decoded. Fetches and caches F1 data locally as JSON."""

import json
import os
from datetime import datetime, timezone

import requests

# /ergast/f1 is a legacy-compatible path maintained by Jolpica.
BASE_URL = "https://api.jolpi.ca/ergast/f1"
DATA_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "data"))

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

def fetch_driver_standings():
    try:
        response = requests.get(BASE_URL + "/current/driverStandings.json")
        response.raise_for_status()
        data = response.json()
        standings = data["MRData"]["StandingsTable"]["StandingsLists"][0]["DriverStandings"]
        result = []
        for entry in standings:
            driver_id_raw = entry["Driver"]["driverId"]
            constructor_id_raw = entry["Constructors"][0]["constructorId"]
            result.append({
                "position": int(entry["positionText"]) if entry["positionText"] != "-" else None,
                "driver_id": DRIVER_ID_MAP.get(driver_id_raw, driver_id_raw),
                "code": entry["Driver"]["code"],
                "first_name": entry["Driver"]["givenName"],
                "last_name": entry["Driver"]["familyName"],
                "nationality": entry["Driver"]["nationality"],
                "team_id": CONSTRUCTOR_ID_MAP.get(constructor_id_raw, constructor_id_raw),
                "points": float(entry["points"]),
                "wins": int(entry["wins"]),
            })
        return result
    except Exception as e:
        print(f"Error fetching driver standings: {e}")
        return []


def fetch_constructor_standings():
    try:
        response = requests.get(BASE_URL + "/current/constructorStandings.json")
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


def fetch_schedule():
    try:
        response = requests.get(BASE_URL + "/2026.json")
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


def fetch_last_race_results():
    try:
        response = requests.get(BASE_URL + "/current/last/results.json")
        response.raise_for_status()
        data = response.json()
        race = data["MRData"]["RaceTable"]["Races"][0]
        results = []
        for entry in race["Results"]:
            driver_id_raw = entry["Driver"]["driverId"]
            constructor_id_raw = entry["Constructor"]["constructorId"]
            results.append({
                "position": int(entry["position"]),
                "driver_id": DRIVER_ID_MAP.get(driver_id_raw, driver_id_raw),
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
            })
        return {
            "round": int(race["round"]),
            "race_name": race["raceName"],
            "date": race["date"],
            "results": results,
        }
    except Exception as e:
        print(f"Error fetching last race results: {e}")
        return None


def fetch_all():
    try:
        os.makedirs(DATA_DIR, exist_ok=True)

        driver_standings = fetch_driver_standings()
        constructor_standings = fetch_constructor_standings()
        schedule = fetch_schedule()
        last_race_results = fetch_last_race_results()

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