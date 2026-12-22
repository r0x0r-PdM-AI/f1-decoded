import os
from flask import Flask, jsonify, abort
from flask_cors import CORS
from datetime import date
from datetime import datetime
from zoneinfo import ZoneInfo
from db import (
    create_tables,
    get_connection,
    get_driver_standings,
    get_constructor_standings,
    get_schedule,
    get_last_race_results,
    get_all_drivers,
    get_all_teams,
    get_driver_by_slug,
    get_team_by_slug,
    get_driver_race_results,
    get_team_race_results,
)
from config import COMING_SOON_DELAY_DAYS, get_season
from fetcher.news import NEWS, fetch_news
from fetcher.scheduler import init_scheduler, is_ready
from fetcher.circuit_timezones import CIRCUIT_TIMEZONES


app = Flask(__name__)
cors_origins = os.environ.get("CORS_ORIGINS", "*")
CORS(app, origins=cors_origins)


def bootstrap_if_needed():
    from seed import seed

    # Safe on an existing database: it only adds tables and columns that are missing.
    create_tables()

    conn = get_connection()
    try:
        try:
            row = conn.execute("SELECT COUNT(*) AS count FROM drivers").fetchone()
            driver_count = row["count"] if row is not None else 0
        except Exception:
            driver_count = 0
    finally:
        conn.close()

    if driver_count == 0:
        # Seeding is local and quick. The data fetch runs in the background
        # (see fetcher/scheduler.py), so startup never waits on Jolpica.
        print("[bootstrap] No drivers found. Seeding the database...")
        seed()
        print("[bootstrap] Seed complete.")


bootstrap_if_needed()

if os.environ.get("WERKZEUG_RUN_MAIN") in ("1", "true") or not app.debug:
    scheduler = init_scheduler()


@app.route("/api/health")
def health():
    # 503 until the first fetch after a deploy has run, so a health check
    # doesn't send visitors to a server that only has seed data yet.
    if not is_ready():
        return jsonify(status="starting"), 503
    return jsonify(status="ok"), 200


@app.route("/api/dashboard")
def api_dashboard():
    driver_standings = get_driver_standings()
    constructor_standings = get_constructor_standings()
    top3_drivers = driver_standings[:3]
    top3_teams = constructor_standings[:3]
    last_race = get_last_race_results()

    schedule = get_schedule()
    today = date.today().isoformat()
    next_race = next((race for race in schedule if race["date"] >= today), None)

    next_season = None if next_race else _next_season_view(schedule, today)

    return jsonify(
        top3_drivers=top3_drivers,
        top3_teams=top3_teams,
        next_race=next_race,
        next_season=next_season,
        last_race=last_race,
        news=NEWS,
    )


def _next_season_view(schedule, today):
    """Between seasons, what the dashboard should say about the next season.

    Returns None while the finished season is still the story (fewer than
    COMING_SOON_DELAY_DAYS since its final race). After that, returns the next
    season and its opener, or opener None if the calendar isn't published yet.
    """
    past_dates = [race["date"] for race in schedule if race["date"] < today]
    if not past_dates:
        return None
    days_since_finale = (date.fromisoformat(today) - date.fromisoformat(max(past_dates))).days
    if days_since_finale < COMING_SOON_DELAY_DAYS:
        return None

    season = get_season() + 1
    opener = next((race for race in get_schedule(season) if race["date"] >= today), None)
    return {"season": season, "opener": opener}

def _upcoming_season():
    """The next season's year once the site has moved on to it, else None.

    Uses the same rule as the dashboard: COMING_SOON_DELAY_DAYS after the
    finale, until the new season's first race makes it the current season.
    """
    schedule = get_schedule()
    today = date.today().isoformat()
    if any(race["date"] >= today for race in schedule):
        return None
    view = _next_season_view(schedule, today)
    return view["season"] if view else None


@app.route("/api/news")
def api_news():
    return jsonify(news=NEWS)

@app.route("/api/drivers")
def drivers_list():
    drivers = get_all_drivers()
    return jsonify(drivers=drivers, season=get_season(), next_season=_upcoming_season())


@app.route("/api/teams")
def teams_list():
    teams = get_all_teams()
    return jsonify(teams=teams, season=get_season(), next_season=_upcoming_season())


@app.route("/api/standings")
def standings():
    driver_standings = get_driver_standings()
    constructor_standings = get_constructor_standings()
    return jsonify(
        driver_standings=driver_standings,
        constructor_standings=constructor_standings,
        season=get_season(),
    )


@app.route("/api/calendar")
def calendar():
    schedule = get_schedule()
    today = date.today().isoformat()
    past_races = [race for race in schedule if race["date"] < today]
    future_races = [race for race in schedule if race["date"] >= today]

    previous = max(past_races, key=lambda race: race["date"]) if past_races else None
    next_race = min(future_races, key=lambda race: race["date"]) if future_races else None

    races_with_status = []
    for race in schedule:
        race_copy = race.copy()
        if previous and race["round"] == previous["round"]:
            race_copy["status"] = "previous"
        elif next_race and race["round"] == next_race["round"]:
            race_copy["status"] = "next"
        elif race["date"] < today:
            race_copy["status"] = "past"
        else:
            race_copy["status"] = "upcoming"
        races_with_status.append(race_copy)

    for race in races_with_status:
        tz_string = CIRCUIT_TIMEZONES.get(race["locality"])
        if tz_string and race["time_utc"] is not None:
            time_utc_clean = race["time_utc"].rstrip("Z")
            utc_dt = datetime.strptime(
                f"{race['date']} {time_utc_clean}",
                "%Y-%m-%d %H:%M:%S",
            ).replace(tzinfo=ZoneInfo("UTC"))
            local_dt = utc_dt.astimezone(ZoneInfo(tz_string))
            race["timezone"] = tz_string
        else:
            race["timezone"] = None

    return jsonify(races=races_with_status)


@app.route("/api/refresh")
def refresh():
    from fetcher.jolpica import fetch_all
    success = fetch_all()
    if success:
        return jsonify(message="Cache refreshed successfully."), 200
    return jsonify(message="Cache refresh failed."), 500


@app.route("/api/drivers/<driver_id>")
def driver_detail(driver_id):
    driver = get_driver_by_slug(driver_id)
    if driver is None:
        abort(404)

    race_results = get_driver_race_results(driver_id)
    return jsonify(driver=driver, race_results=race_results)


@app.route("/api/teams/<team_id>")
def team_detail(team_id):
    team = get_team_by_slug(team_id)
    if team is None:
        abort(404)

    race_results = get_team_race_results(team_id)
    return jsonify(
        team=team,
        drivers=team["drivers"],
        race_results=race_results,
    )

@app.route("/api/ticker")
def api_ticker():
    items = []

    if last_race := get_last_race_results():
        podium = last_race.get("podium", [])
        if podium:
            names = " · ".join(
                f"{p['position']}. {p['driver_name']}" for p in podium
            )
            items.append({
                "text": f"LAST RACE: {last_race['race_name']} — {names}"
            })

    if NEWS:
        items.append({"text": f"BREAKING: {NEWS[0]['headline']}"})

    schedule = get_schedule()
    today = date.today().isoformat()
    next_race = next((r for r in schedule if r["date"] >= today), None)
    if next_race:
        items.append({
            "text": f"NEXT RACE: {next_race['race_name']} · {next_race['locality']} · {next_race['country']} · {datetime.strptime(next_race['date'], '%Y-%m-%d').strftime('%d %b %Y').lstrip('0')}"
        })

    return jsonify(items=items)

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    debug = os.environ.get("FLASK_DEBUG", "0").lower() == "1"
    app.run(host="0.0.0.0", port=port, debug=debug)
