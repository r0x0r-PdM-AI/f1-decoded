"""One-time database seeding script for F1 Decoded master data."""

from config import LINEUP_SEASON
from db import get_connection
from f1_data import DRIVERS, TEAMS


def seed():
    """Seed teams, drivers, and driver-team assignments for the f1_data.py lineup."""
    conn = get_connection()
    try:
        conn.execute("BEGIN")

        for team in TEAMS:
            conn.execute(
                """
                INSERT OR IGNORE INTO teams (
                    slug,
                    name,
                    nationality,
                    car_name,
                    principal,
                    color
                ) VALUES (?, ?, ?, ?, ?, ?)
                """,
                (
                    team["id"],
                    team["name"],
                    team.get("nationality"),
                    team.get("car_name"),
                    team.get("principal"),
                    team.get("color"),
                ),
            )

        team_map = {
            row["slug"]: row["id"]
            for row in conn.execute("SELECT id, slug FROM teams").fetchall()
        }

        for driver in DRIVERS:
            conn.execute(
                """
                INSERT OR IGNORE INTO drivers (
                    slug,
                    name,
                    nationality,
                    number
                ) VALUES (?, ?, ?, ?)
                """,
                (
                    driver["id"],
                    driver["name"],
                    driver.get("nationality"),
                    driver.get("number"),
                ),
            )

        driver_map = {
            row["slug"]: row["id"]
            for row in conn.execute("SELECT id, slug FROM drivers").fetchall()
        }

        for driver in DRIVERS:
            driver_slug = driver["id"]
            team_slug = driver.get("team_id")
            driver_id = driver_map.get(driver_slug)
            team_id = team_map.get(team_slug)

            if driver_id is None or team_id is None:
                print(
                    f"Warning: skipping driver_team_seasons for driver '{driver_slug}' "
                    f"and team '{team_slug}' (missing id mapping)."
                )
                continue

            conn.execute(
                """
                INSERT OR IGNORE INTO driver_team_seasons (
                    driver_id,
                    team_id,
                    season,
                    round_from,
                    round_to
                ) VALUES (?, ?, ?, ?, ?)
                """,
                (driver_id, team_id, LINEUP_SEASON, 1, None),
            )

        conn.commit()
    except Exception:
        conn.rollback()
        raise
    finally:
        conn.close()


if __name__ == "__main__":
    seed()
    print("Seed complete.")
