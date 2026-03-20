from flask import Flask, render_template, abort
from datetime import date
from datetime import datetime
from zoneinfo import ZoneInfo
from db import (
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
from fetcher.scheduler import init_scheduler


app = Flask(__name__)

NEWS = [
    {
        "headline": "Norris Takes Dominant Win At Season Opener In Melbourne",
        "category": "Race Report",
    },
    {
        "headline": "Red Bull Reveals Aggressive Floor Update Ahead Of Jeddah",
        "category": "Technical",
    },
    {
        "headline": "Hamilton Speaks On His First Race In Ferrari Red",
        "category": "Driver News",
    },
    {
        "headline": "Early Standings Signal Three-Way Title Fight In 2026",
        "category": "Championship",
    },
]

CIRCUIT_TIMEZONES = {
    "Melbourne": "Australia/Melbourne",
    "Jeddah": "Asia/Riyadh",
    "Shanghai": "Asia/Shanghai",
    "Suzuka": "Asia/Tokyo",
    "Bahrain": "Asia/Bahrain",
    "Jeddah": "Asia/Riyadh",
    "Miami": "America/New_York",
    "Imola": "Europe/Rome",
    "Monaco": "Europe/Monaco",
    "Montreal": "America/Toronto",
    "Barcelona": "Europe/Madrid",
    "Spielberg": "Europe/Vienna",
    "Silverstone": "Europe/London",
    "Budapest": "Europe/Budapest",
    "Spa-Francorchamps": "Europe/Brussels",
    "Zandvoort": "Europe/Amsterdam",
    "Monza": "Europe/Rome",
    "Baku": "Asia/Baku",
    "Singapore": "Asia/Singapore",
    "Austin": "America/Chicago",
    "Mexico City": "America/Mexico_City",
    "São Paulo": "America/Sao_Paulo",
    "Las Vegas": "America/Los_Angeles",
    "Lusail": "Asia/Qatar",
    "Abu Dhabi": "Asia/Dubai",
    "Portimão": "Europe/Lisbon",
    "Sakhir": "Asia/Bahrain",
    "Yas Island": "Asia/Dubai",
}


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
    driver_standings = get_driver_standings()
    constructor_standings = get_constructor_standings()
    top3_drivers = driver_standings[:3]
    top3_teams = constructor_standings[:3]
    last_race = get_last_race_results()

    schedule = get_schedule()
    today = date.today().isoformat()
    next_race = next((race for race in schedule if race["date"] >= today), None)
    return render_template(
        "index.html",
        top3_drivers=top3_drivers,
        top3_teams=top3_teams,
        next_race=next_race,
        last_race=last_race,
        news=NEWS,
    )


@app.route("/drivers")
def drivers_list():
    drivers = get_all_drivers()
    return render_template("drivers.html", drivers=drivers)


@app.route("/teams")
def teams_list():
    teams = get_all_teams()
    return render_template("teams.html", teams=teams)


@app.route("/standings")
def standings():
    driver_standings = get_driver_standings()
    constructor_standings = get_constructor_standings()
    return render_template(
        "standings.html",
        driver_standings=driver_standings,
        constructor_standings=constructor_standings,
    )


@app.route("/calendar")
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
            race["time_local"] = tz_string
        else:
            race["time_local"] = None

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
    driver = get_driver_by_slug(driver_id)
    if driver is None:
        abort(404)

    race_results = get_driver_race_results(driver_id)
    return render_template("driver_detail.html", driver=driver, race_results=race_results, section="drivers")


@app.route("/teams/<team_id>")
def team_detail(team_id):
    team = get_team_by_slug(team_id)
    if team is None:
        abort(404)

    race_results = get_team_race_results(team_id)
    return render_template("team_detail.html", team=team, drivers=team["drivers"], race_results=race_results, section="teams")


if __name__ == "__main__":
    app.run(debug=True)
