"""SQLite database setup and connection helpers for F1 Decoded."""

import os
import sqlite3

from config import get_season

DB_PATH = os.path.abspath(os.path.join(os.path.dirname(__file__), "f1.db"))


def get_connection():
    """Create a SQLite connection with row access by column name."""
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA foreign_keys = ON")
    return conn


def create_tables():
    """Create all Stage 6 database tables and supporting indexes."""
    with get_connection() as conn:
        conn.executescript(
            """
            CREATE TABLE IF NOT EXISTS drivers (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                slug TEXT UNIQUE NOT NULL,
                name TEXT NOT NULL,
                first_name TEXT,
                last_name TEXT,
                code TEXT,
                nationality TEXT,
                number INTEGER,
                photo_url TEXT,
                photo_credit TEXT,
                photo_license TEXT,
                photo_license_url TEXT,
                photo_source_url TEXT,
                photo_checked INTEGER NOT NULL DEFAULT 0
            );

            CREATE TABLE IF NOT EXISTS teams (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                slug TEXT UNIQUE NOT NULL,
                name TEXT NOT NULL,
                nationality TEXT,
                car_name TEXT,
                principal TEXT,
                color TEXT
            );

            CREATE TABLE IF NOT EXISTS driver_team_seasons (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                driver_id INTEGER NOT NULL REFERENCES drivers(id),
                team_id INTEGER NOT NULL REFERENCES teams(id),
                season INTEGER NOT NULL,
                round_from INTEGER NOT NULL DEFAULT 1,
                round_to INTEGER
            );

            CREATE TABLE IF NOT EXISTS driver_standings (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                season INTEGER NOT NULL,
                driver_id INTEGER NOT NULL REFERENCES drivers(id),
                position INTEGER,
                points REAL NOT NULL DEFAULT 0,
                wins INTEGER NOT NULL DEFAULT 0,
                UNIQUE(season, driver_id)
            );

            CREATE TABLE IF NOT EXISTS constructor_standings (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                season INTEGER NOT NULL,
                team_id INTEGER NOT NULL REFERENCES teams(id),
                position INTEGER,
                points REAL NOT NULL DEFAULT 0,
                wins INTEGER NOT NULL DEFAULT 0,
                UNIQUE(season, team_id)
            );

            CREATE TABLE IF NOT EXISTS schedule (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                season INTEGER NOT NULL,
                round INTEGER NOT NULL,
                race_name TEXT NOT NULL,
                circuit_name TEXT,
                locality TEXT,
                country TEXT,
                date TEXT NOT NULL,
                time_utc TEXT,
                UNIQUE(season, round)
            );

            CREATE TABLE IF NOT EXISTS races (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                season INTEGER NOT NULL,
                round INTEGER NOT NULL,
                fastest_lap_driver_id INTEGER REFERENCES drivers(id),
                UNIQUE(season, round)
            );

            CREATE TABLE IF NOT EXISTS race_results (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                race_id INTEGER NOT NULL REFERENCES races(id),
                driver_id INTEGER NOT NULL REFERENCES drivers(id),
                team_id INTEGER NOT NULL REFERENCES teams(id),
                position INTEGER,
                position_display TEXT,
                grid INTEGER,
                laps INTEGER,
                status TEXT,
                points REAL,
                finish_time TEXT,
                fastest_lap TEXT,
                UNIQUE(race_id, driver_id)
            );

            CREATE INDEX IF NOT EXISTS idx_dts_driver_season
            ON driver_team_seasons(driver_id, season);

            CREATE INDEX IF NOT EXISTS idx_dts_team_season
            ON driver_team_seasons(team_id, season);

            CREATE INDEX IF NOT EXISTS idx_results_race
            ON race_results(race_id);

            CREATE INDEX IF NOT EXISTS idx_standings_driver
            ON driver_standings(season, driver_id);

            CREATE INDEX IF NOT EXISTS idx_standings_team
            ON constructor_standings(season, team_id);
            """
        )
        _add_missing_columns(conn)


# Columns added after the first release. CREATE TABLE IF NOT EXISTS leaves an
# existing table alone, so add these to databases made before them.
_LATER_COLUMNS = {
    "drivers": [
        ("photo_url", "TEXT"),
        ("photo_credit", "TEXT"),
        ("photo_license", "TEXT"),
        ("photo_license_url", "TEXT"),
        ("photo_source_url", "TEXT"),
        ("photo_checked", "INTEGER NOT NULL DEFAULT 0"),
    ],
}


def _add_missing_columns(conn):
    for table, columns in _LATER_COLUMNS.items():
        existing = {row["name"] for row in conn.execute(f"PRAGMA table_info({table})").fetchall()}
        for name, definition in columns:
            if name not in existing:
                conn.execute(f"ALTER TABLE {table} ADD COLUMN {name} {definition}")


PHOTO_COLUMNS = """d.photo_url, d.photo_credit, d.photo_license,
                   d.photo_license_url, d.photo_source_url"""


LINEUP_SIZE = 2  # race seats per team


def _regular_driver_ids(conn, season):
    """Ids of the drivers who make up each team's lineup for the season.

    Each team's lineup is its two drivers with the most race starts for it.
    Stand-ins who drove a few races are left out of the lineup but stay in
    the standings and keep their own pages. Before a season's first race no
    one has a start, so everyone attached to a team counts.
    """
    rows = conn.execute(
        """
        SELECT dts.driver_id, dts.team_id,
               COUNT(rr.id) AS starts,
               COALESCE(MAX(r.round), 0) AS last_round
        FROM driver_team_seasons dts
        LEFT JOIN race_results rr ON rr.driver_id = dts.driver_id
          AND rr.team_id = dts.team_id
          AND rr.race_id IN (SELECT id FROM races WHERE season = ?)
        LEFT JOIN races r ON r.id = rr.race_id
        WHERE dts.season = ? AND dts.round_to IS NULL
        GROUP BY dts.driver_id, dts.team_id
        """,
        (season, season),
    ).fetchall()

    by_team = {}
    for row in rows:
        by_team.setdefault(row["team_id"], []).append(row)

    regular = set()
    for team_rows in by_team.values():
        team_rows.sort(key=lambda r: (r["starts"], r["last_round"]), reverse=True)
        if all(r["starts"] == 0 for r in team_rows):
            regular.update(r["driver_id"] for r in team_rows)
        else:
            regular.update(r["driver_id"] for r in team_rows[:LINEUP_SIZE])
    return regular


def get_driver_standings(season=None):
    season = season or get_season()
    conn = get_connection()
    try:
        rows = conn.execute(
            """
            SELECT ds.position, ds.points, ds.wins,
                   d.slug, d.name, d.code,
                   t.name as team_name, t.slug as team_slug, t.color
            FROM driver_standings ds
            JOIN drivers d ON ds.driver_id = d.id
            JOIN driver_team_seasons dts ON d.id = dts.driver_id
              AND dts.season = ?
              AND dts.round_to IS NULL
            JOIN teams t ON dts.team_id = t.id
            WHERE ds.season = ?
            ORDER BY ds.position ASC NULLS LAST
            """,
            (season, season),
        ).fetchall()
        return [dict(row) for row in rows]
    finally:
        conn.close()


def get_constructor_standings(season=None):
    season = season or get_season()
    conn = get_connection()
    try:
        rows = conn.execute(
            """
            SELECT cs.position, cs.points, cs.wins,
                   t.slug, t.name, t.color
            FROM constructor_standings cs
            JOIN teams t ON cs.team_id = t.id
            WHERE cs.season = ?
            ORDER BY cs.position ASC NULLS LAST
            """,
            (season,),
        ).fetchall()
        return [dict(row) for row in rows]
    finally:
        conn.close()


def get_schedule(season=None):
    season = season or get_season()
    conn = get_connection()
    try:
        rows = conn.execute(
            """
            SELECT * FROM schedule
            WHERE season = ?
            ORDER BY round ASC
            """,
            (season,),
        ).fetchall()
        return [dict(row) for row in rows]
    finally:
        conn.close()


def get_all_drivers(season=None):
    season = season or get_season()
    conn = get_connection()
    try:
        rows = conn.execute(
            """
            SELECT d.id, d.slug, d.name, d.first_name, d.last_name,
                   d.code, d.nationality, d.number,
                   """ + PHOTO_COLUMNS + """,
                   t.name as team_name, t.slug as team_slug, t.color
            FROM drivers d
            JOIN driver_team_seasons dts ON d.id = dts.driver_id
              AND dts.season = ?
              AND dts.round_to IS NULL
            JOIN teams t ON dts.team_id = t.id
                        JOIN constructor_standings cs ON dts.team_id = cs.team_id
                            AND cs.season = ?
                        ORDER BY cs.position ASC NULLS LAST, d.last_name ASC
            """,
                        (season, season),
        ).fetchall()
        regular = _regular_driver_ids(conn, season)
        drivers = []
        for row in rows:
            driver = dict(row)
            driver["regular"] = driver.pop("id") in regular
            drivers.append(driver)
        return drivers
    finally:
        conn.close()


def get_all_teams(season=None):
    season = season or get_season()
    conn = get_connection()
    try:
        rows = conn.execute(
            """
                        SELECT t.*, cs.position as standing_position
                        FROM teams t
                        LEFT JOIN constructor_standings cs ON t.id = cs.team_id
                            AND cs.season = ?
                        ORDER BY cs.position ASC NULLS LAST
                        """,
                        (season,),
        ).fetchall()
        return [dict(row) for row in rows]
    finally:
        conn.close()


def get_driver_by_slug(slug, season=None):
    season = season or get_season()
    conn = get_connection()
    try:
        row = conn.execute(
            """
            SELECT d.slug, d.name, d.first_name, d.last_name,
                                     d.code, d.nationality, d.number,
                                     ds.points, ds.wins, ds.position,
                   """ + PHOTO_COLUMNS + """,
                   t.name as team_name, t.slug as team_slug, t.color
            FROM drivers d
            JOIN driver_team_seasons dts ON d.id = dts.driver_id
              AND dts.season = ?
              AND dts.round_to IS NULL
            JOIN teams t ON dts.team_id = t.id
                        LEFT JOIN driver_standings ds ON d.id = ds.driver_id
                            AND ds.season = ?
            WHERE d.slug = ?
            """,
                        (season, season, slug),
        ).fetchone()
        return dict(row) if row else None
    finally:
        conn.close()


def get_team_by_slug(slug, season=None):
    season = season or get_season()
    conn = get_connection()
    try:
        team_row = conn.execute(
            """
            SELECT t.*, cs.points, cs.wins, cs.position as standing_position
            FROM teams t
            LEFT JOIN constructor_standings cs ON t.id = cs.team_id
              AND cs.season = ?
            WHERE t.slug = ?
            """,
            (season, slug),
        ).fetchone()
        if team_row is None:
            return None

        driver_rows = conn.execute(
            """
            SELECT d.id, d.slug, d.name, d.first_name, d.last_name,
                   d.code, d.nationality, d.number
            FROM drivers d
            JOIN driver_team_seasons dts ON d.id = dts.driver_id
              AND dts.season = ?
              AND dts.round_to IS NULL
            JOIN teams t ON dts.team_id = t.id
            WHERE t.slug = ?
            ORDER BY d.last_name ASC
            """,
            (season, slug),
        ).fetchall()

        team = dict(team_row)
        regular = _regular_driver_ids(conn, season)
        team["drivers"] = []
        for row in driver_rows:
            driver = dict(row)
            driver["regular"] = driver.pop("id") in regular
            team["drivers"].append(driver)
        return team
    finally:
        conn.close()


def get_last_race_results(season=None):
    season = season or get_season()
    conn = get_connection()
    try:
        latest_race = conn.execute(
            """
            SELECT r.id as race_id,
                   r.season,
                   r.round,
                   r.fastest_lap_driver_id,
                   s.race_name
            FROM races r
            LEFT JOIN schedule s ON s.season = r.season
              AND s.round = r.round
            WHERE r.season = ?
            ORDER BY r.round DESC
            LIMIT 1
            """,
            (season,),
        ).fetchone()

        if latest_race is None:
            return None

        podium_rows = conn.execute(
            """
            SELECT rr.position,
                   d.name as driver_name,
                   t.name as team_name,
                   t.color as team_color,
                   rr.points,
                   rr.finish_time
            FROM race_results rr
            JOIN drivers d ON rr.driver_id = d.id
            JOIN teams t ON rr.team_id = t.id
            WHERE rr.race_id = ?
              AND rr.position IN (1, 2, 3)
            ORDER BY rr.position ASC
            """,
            (latest_race["race_id"],),
        ).fetchall()

        fastest_lap = None
        if latest_race["fastest_lap_driver_id"] is not None:
            fastest_lap_row = conn.execute(
                """
                SELECT d.name as driver_name,
                       t.name as team_name,
                       t.color as team_color,
                       rr.fastest_lap as lap_time
                FROM drivers d
                JOIN race_results rr ON rr.driver_id = d.id
                  AND rr.race_id = ?
                JOIN driver_team_seasons dts ON d.id = dts.driver_id
                  AND dts.season = ?
                  AND dts.round_from <= ?
                  AND (dts.round_to IS NULL OR dts.round_to >= ?)
                JOIN teams t ON dts.team_id = t.id
                WHERE d.id = ?
                LIMIT 1
                """,
                (
                    latest_race["race_id"],
                    latest_race["season"],
                    latest_race["round"],
                    latest_race["round"],
                    latest_race["fastest_lap_driver_id"],
                ),
            ).fetchone()
            fastest_lap = dict(fastest_lap_row) if fastest_lap_row else None

        return {
            "race_name": latest_race["race_name"],
            "round": latest_race["round"],
            "season": latest_race["season"],
            "podium": [dict(row) for row in podium_rows],
            "fastest_lap": fastest_lap,
        }
    finally:
        conn.close()


def get_driver_race_results(slug, season=None):
    season = season or get_season()
    conn = get_connection()
    try:
        driver_row = conn.execute(
            """
            SELECT id FROM drivers WHERE slug = ?
            """,
            (slug,),
        ).fetchone()

        if driver_row is None:
            return []

        driver_id = driver_row["id"]

        rows = conn.execute(
            """
            SELECT r.round,
                   s.race_name,
                   rr.grid,
                   rr.position_display,
                   rr.points
            FROM race_results rr
            JOIN races r ON rr.race_id = r.id
            JOIN schedule s ON s.season = r.season
              AND s.round = r.round
            WHERE rr.driver_id = ?
              AND r.season = ?
            ORDER BY r.round ASC
            """,
            (driver_id, season),
        ).fetchall()

        return [dict(row) for row in rows]
    finally:
        conn.close()


def get_team_race_results(slug, season=None):
    season = season or get_season()
    conn = get_connection()
    try:
        team_row = conn.execute(
            """
            SELECT id FROM teams WHERE slug = ?
            """,
            (slug,),
        ).fetchone()

        if team_row is None:
            return []

        team_id = team_row["id"]

        rows = conn.execute(
            """
            SELECT r.round,
                   s.race_name,
                   d.name as driver_name,
                   rr.grid,
                   rr.position_display,
                   rr.points
            FROM race_results rr
            JOIN races r ON rr.race_id = r.id
            JOIN schedule s ON s.season = r.season
              AND s.round = r.round
            JOIN drivers d ON rr.driver_id = d.id
            WHERE rr.team_id = ?
              AND r.season = ?
            ORDER BY r.round ASC, d.last_name ASC
            """,
            (team_id, season),
        ).fetchall()

        return [dict(row) for row in rows]
    finally:
        conn.close()


if __name__ == "__main__":
    create_tables()
    print("Tables created successfully.")
