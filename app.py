from flask import Flask, render_template, abort
from datetime import date
from f1_cache import (
    get_driver_standings,
    get_constructor_standings,
    get_schedule,
    get_last_race_results,
)
from fetcher.scheduler import init_scheduler
from f1_data import (
    DRIVERS,
    TEAMS,
    NEWS,
    get_driver,
    get_team,
    enrich_driver,
)


app = Flask(__name__)



@app.template_filter('format_date')
def format_date_filter(date_str):
    from datetime import datetime
    try:
        return datetime.strptime(date_str, "%Y-%m-%d").strftime("%-d %b %Y")
    except (ValueError, TypeError):
        return date_str or ""

import os
if os.environ.get("WERKZEUG_RUN_MAIN") in ("1", "true") or not app.debug:
    scheduler = init_scheduler()
    


@app.route("/")
def index():
    driver_standings = get_driver_standings() or []
    constructor_standings = get_constructor_standings() or []
    top3_drivers = [enrich_driver(d) for d in driver_standings[:3]]
    top3_teams = [get_team(t["team_id"]) for t in constructor_standings[:3]]

    schedule = get_schedule() or []
    today = date.today().isoformat()
    next_race = next((race for race in schedule if race["date"] >= today), None)
    return render_template(
        "index.html",
        top3_drivers=top3_drivers,
        top3_teams=top3_teams,
        next_race=next_race,
        news=NEWS,
    )


@app.route("/drivers")
def drivers_list():
    drivers = [enrich_driver(d) for d in DRIVERS]
    return render_template("drivers.html", drivers=drivers)


@app.route("/teams")
def teams_list():
    return render_template("teams.html", teams=TEAMS)


@app.route("/standings")
def standings():
    driver_standings = get_driver_standings() or []
    constructor_standings = get_constructor_standings() or []
    return render_template(
        "standings.html",
        driver_standings=[enrich_driver(d) for d in driver_standings],
        constructor_standings=constructor_standings,
    )


@app.route("/calendar")
def calendar():
    schedule = get_schedule() or []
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

    return render_template("calendar.html", races=races_with_status)


@app.route("/refresh")
def refresh():
    from fetcher.jolpica import fetch_all
    success = fetch_all()
    if success:
        return "Cache refreshed successfully.", 200
    return "Cache refresh failed.", 500


@app.route("/drivers/<driver_id>")
def driver_detail(driver_id):
    driver = get_driver(driver_id)
    if driver is None:
        abort(404)

    driver = enrich_driver(driver)
    return render_template("driver_detail.html", driver=driver)


@app.route("/teams/<team_id>")
def team_detail(team_id):
    team = get_team(team_id)
    if team is None:
        abort(404)

    drivers = [get_driver(did) for did in team["driver_ids"]]
    return render_template("team_detail.html", team=team, drivers=drivers)


if __name__ == "__main__":
    app.run(debug=True)
