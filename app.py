from flask import Flask, render_template, abort
from datetime import date
from f1_data import (
    DRIVERS,
    TEAMS,
    RACES,
    NEWS,
    get_driver,
    get_team,
    enrich_driver_with_color,
)

app = Flask(__name__)


@app.route("/")
def index():
    top3_drivers = sorted(DRIVERS, key=lambda d: d["points"], reverse=True)[:3]
    top3_drivers = [enrich_driver_with_color(d) for d in top3_drivers]
    top3_teams = sorted(TEAMS, key=lambda t: t["points"], reverse=True)[:3]
    next_race = next((race for race in RACES if race["date"] >= date.today()), None)
    return render_template(
        "index.html",
        top3_drivers=top3_drivers,
        top3_teams=top3_teams,
        next_race=next_race,
        news=NEWS,
    )


@app.route("/drivers")
def drivers_list():
    drivers = [enrich_driver_with_color(d) for d in DRIVERS]
    return render_template("drivers.html", drivers=drivers)


@app.route("/teams")
def teams_list():
    return render_template("teams.html", teams=TEAMS)


@app.route("/standings")
def standings():
    driver_standings = sorted(DRIVERS, key=lambda d: d["points"], reverse=True)
    driver_standings = [enrich_driver_with_color(d) for d in driver_standings]
    team_standings = sorted(TEAMS, key=lambda t: t["points"], reverse=True)
    return render_template(
        "standings.html",
        driver_standings=driver_standings,
        team_standings=team_standings,
    )


@app.route("/calendar")
def calendar():
    today = date.today()
    past_races = [race for race in RACES if race["date"] < today]
    future_races = [race for race in RACES if race["date"] >= today]

    previous = max(past_races, key=lambda race: race["date"]) if past_races else None
    next_race = min(future_races, key=lambda race: race["date"]) if future_races else None

    races_with_status = []
    for race in RACES:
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

    return render_template("calendar.html", races=races_with_status, next_race=next_race)


@app.route("/drivers/<driver_id>")
def driver_detail(driver_id):
    driver = get_driver(driver_id)
    if driver is None:
        abort(404)

    driver = enrich_driver_with_color(driver)
    team = get_team(driver["team_id"])
    return render_template("driver_detail.html", driver=driver, team=team)


@app.route("/teams/<team_id>")
def team_detail(team_id):
    team = get_team(team_id)
    if team is None:
        abort(404)

    drivers = [get_driver(did) for did in team["driver_ids"]]
    return render_template("team_detail.html", team=team, drivers=drivers)


if __name__ == "__main__":
    app.run(debug=True)
