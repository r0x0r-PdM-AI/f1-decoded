# CLAUDE.md

This file provides guidance to Claude Code when working with code in this repository.

## Project Overview

F1 Decoded is a personalised Formula 1 fan dashboard built in stages as a learning project. It currently (Stage 5) consists of a Flask backend serving Jinja2 templates with real F1 data fetched from the Jolpica API, cached as local JSON files, and refreshed on a background schedule via APScheduler.

**Development stages:** Stage 1–5 complete. Upcoming: Stage 6 (SQLite database), Stage 7 (user accounts), Stage 8 (personalisation), Stage 9 (React frontend), Stage 10 (deployment).

**Full project spec:** See `SPEC.md` — the single source of truth for all architecture decisions, data shapes, and design rationale.

---

## Commands

### Run the app

```bash
# Activate virtual environment first
source .venv/bin/activate

# Install Python dependencies
pip install -r requirements.txt

# Run Flask dev server (debug mode enabled via .flaskenv)
flask run
```

### Build CSS

```bash
npm install
npx tailwindcss -i src/input.css -o static/dist/output.css --watch
```

### Refresh data cache manually

```bash
# Via browser or curl — triggers full Jolpica API fetch
curl http://localhost:5000/refresh
```

---

## Architecture

### Data flow

```
APScheduler (startup + every 60 min)
    ↓
fetcher/jolpica.py — calls Jolpica API, normalizes IDs, writes JSON
    ↓
data/*.json — local JSON cache (gitignored)
    ↓
f1_cache.py — cache reader (returns None gracefully if files missing)
    ↓
app.py routes — reads cache + f1_data.py, enriches, passes to templates
    ↓
templates/*.html — Jinja2 renders HTML
    ↓
Browser
```

### Data sources — hybrid architecture (Stage 5)

Two data sources in use simultaneously:

| Data                                     | Source                                        | Notes                           |
| ---------------------------------------- | --------------------------------------------- | ------------------------------- |
| Driver/constructor standings             | `f1_cache.py` → `data/driver_standings.json`  | Live from Jolpica               |
| Race schedule                            | `f1_cache.py` → `data/schedule.json`          | Live from Jolpica               |
| Last race results                        | `f1_cache.py` → `data/last_race_results.json` | Live from Jolpica               |
| Driver master data (cards, detail pages) | `f1_data.py`                                  | Hardcoded — replaced in Stage 6 |
| Team master data (cards, detail pages)   | `f1_data.py`                                  | Hardcoded — replaced in Stage 6 |

`f1_data.py` is a **temporary Stage 5 bridge** — fully replaced by SQLite in Stage 6 and deleted at Stage 6 close.

---

## Key Files

### `app.py`

All Flask routes and application setup. Key responsibilities:

- Reads live data from `f1_cache.py`, static data from `f1_data.py`
- Calls `enrich_driver()` to inject `color` and `team` display name into cache driver dicts before passing to templates
- Registers `format_date` Jinja2 filter — converts `"YYYY-MM-DD"` strings to `"D Mon YYYY"`
- Initialises APScheduler via `init_scheduler()` on startup (guarded by `WERKZEUG_RUN_MAIN` check to prevent double-start in debug mode)
- `/refresh` route manually triggers `fetch_all()`

**Routes:**

| Route                  | Function        | Data source                                       |
| ---------------------- | --------------- | ------------------------------------------------- |
| `/`                    | `index`         | Cache (standings, schedule) + `f1_data.py` (news) |
| `/drivers`             | `drivers_list`  | `f1_data.py`                                      |
| `/teams`               | `teams_list`    | `f1_data.py`                                      |
| `/standings`           | `standings`     | Cache                                             |
| `/calendar`            | `calendar`      | Cache                                             |
| `/drivers/<driver_id>` | `driver_detail` | `f1_data.py`                                      |
| `/teams/<team_id>`     | `team_detail`   | `f1_data.py`                                      |
| `/refresh`             | `refresh`       | Triggers `fetch_all()`                            |

### `f1_data.py`

Hardcoded master data for the 2026 season. Contains:

- `DRIVERS` — 22 driver dicts with `id`, `name`, `team`, `team_id`, `nationality`, `number`, `points`, `wins`
- `TEAMS` — 11 team dicts with `id`, `name`, `nationality`, `car_name`, `principal`, `color`, `driver_ids`, `points`, `wins`
- `RACES` — 24 race dicts with `round`, `name`, `circuit`, `city`, `country`, `date`
- `NEWS` — 4 hardcoded news items
- `get_driver(driver_id)` — returns single driver dict by slug, or None
- `get_team(team_id)` — returns single team dict by slug, or None
- `enrich_driver(driver)` — returns copy of driver dict with `color` (hex) and `team` (display name) injected from the team record

### `f1_cache.py`

Reads JSON files from `data/`. Returns `None` silently if files are missing or malformed — never raises exceptions. Functions:

- `get_driver_standings()` — returns list from `driver_standings.json`
- `get_constructor_standings()` — returns list from `constructor_standings.json`
- `get_schedule()` — returns list from `schedule.json`
- `get_last_race_results()` — returns dict from `last_race_results.json`
- `get_last_updated()` — returns timestamp string from `last_updated.json`

All routes use `get_*() or []` pattern — empty list fallback if cache returns None.

### `fetcher/jolpica.py`

Jolpica API client. Key responsibilities:

- `BASE_URL = "https://api.jolpi.ca/ergast/f1"` — `/ergast/f1` is a legacy-compatible path maintained by Jolpica
- `DRIVER_ID_MAP` — maps Jolpica driver IDs (e.g. `russell`, `max_verstappen`) to F1 Decoded slugs (e.g. `george-russell`, `max-verstappen`)
- `CONSTRUCTOR_ID_MAP` — maps Jolpica constructor IDs (e.g. `red_bull`, `rb`) to F1 Decoded slugs (e.g. `red-bull`, `racing-bulls`)
- `fetch_driver_standings()`, `fetch_constructor_standings()`, `fetch_schedule()`, `fetch_last_race_results()` — individual fetch + transform functions
- `fetch_all()` — orchestrates all four fetches, writes JSON to `data/`, updates `last_updated.json`. Skips writing if a fetch returns empty/None to protect existing cache.

All fetch functions use `response.raise_for_status()` and wrap in try/except — return `[]` or `None` on failure.

Can be run directly as a script: `python -m fetcher.jolpica`

### `fetcher/scheduler.py`

APScheduler setup. `init_scheduler()`:

- Creates `BackgroundScheduler`
- Adds `fetch_all` as an interval job — fires immediately on startup (`next_run_time=datetime.now()`), then every 60 minutes
- Returns the scheduler instance

Called from `app.py` with Werkzeug double-start guard:

```python
if os.environ.get("WERKZEUG_RUN_MAIN") in ("1", "true") or not app.debug:
    scheduler = init_scheduler()
```

Note: Newer Werkzeug versions set `WERKZEUG_RUN_MAIN=true` (not `"1"`) — both values handled.

### `templates/base.html`

Shared layout extended by all pages. Contains nav, news ticker, footer, and shared script tags. Child templates define:

- `{% block title %}` — page title
- `{% block content %}` — page body
- `{% block scripts %}` — page-specific JS (optional)

Active nav state via `request.endpoint` comparison in Jinja2.

---

## CSS Conventions

Tailwind CSS with custom design tokens defined in `tailwind.config.js`:

| Namespace | Purpose                                |
| --------- | -------------------------------------- |
| `carbon`  | Dark background surfaces (950/900/800) |
| `silver`  | Text and border shades (100/400/600)   |
| `accent`  | Site UI accent — amber and white       |
| `team`    | Per-team identity colors               |

**Dynamic team colors use inline styles — not Tailwind classes.**
Tailwind scans templates at build time and cannot generate CSS for dynamically constructed class names like `border-team-{{ driver.team_id }}`. All dynamic team color application uses:

```html
style="border-left: 4px solid {{ driver.color }};"
```

`driver.color` is injected by `enrich_driver()` before the template receives the data.

`team.*` tokens in `tailwind.config.js` exist for static class references only.

---

## Data Directory

`data/` is gitignored except for `data/.gitkeep` (tracked to preserve the empty directory in Git).

Files are created at runtime by `fetcher/jolpica.py`. If files are missing:

- `f1_cache.py` returns `None` for the affected function
- Routes fall back to `or []` — pages render with empty sections, not errors
- `f1_data.py` is **not** a fallback for the cache — it serves different routes entirely

---

## ID and Slug Conventions

All driver and team IDs use hyphenated full-name slugs:

- Drivers: `george-russell`, `max-verstappen`, `charles-leclerc`
- Teams: `red-bull`, `aston-martin`, `racing-bulls`

Jolpica uses different conventions (`russell`, `max_verstappen`, `red_bull`, `rb`). Normalization happens in `fetcher/jolpica.py` via `DRIVER_ID_MAP` and `CONSTRUCTOR_ID_MAP` — cache files always use F1 Decoded slugs.

Flask detail page routes use these slugs: `/drivers/george-russell`, `/teams/red-bull`. Returns 404 via `abort(404)` if slug not found.

---

## Known Patterns and Gotchas

**`race.copy()` before mutating** — `RACES` in `f1_data.py` and schedule entries from cache are shared state. Always copy before adding derived fields like `status`.

**Calendar status derivation** — derived at runtime in `calendar()` route by comparing `race["date"]` strings (ISO format `YYYY-MM-DD`) against `date.today().isoformat()`. String comparison works correctly for ISO dates. Never stored in data.

**`position` nullable in standings** — Jolpica omits the `position` key for non-classified drivers. `positionText` is always present — `"-"` is mapped to `None`.

**`ensure_ascii=False` on all `json.dump()` calls** — required to preserve Unicode characters (Hülkenberg `ü`, Pérez `é`) as actual characters rather than escape sequences.

**`%-d` date format** — used in `format_date` Jinja2 filter. Mac/Linux only (strips leading zero from day). Revisit for Stage 10 deployment.

---

## Updating This File

Update `CLAUDE.md` at the close of each stage alongside `SPEC.md`. Sections to review at each stage close:

- **Project Overview** — update current stage number and upcoming stages
- **Architecture / Data flow** — update if data flow changes
- **Data sources table** — update when sources change (e.g. Stage 6 removes `f1_data.py`)
- **Key Files** — update function names, responsibilities, and notes for any modified files; add entries for new files
- **Known Patterns and Gotchas** — add new patterns discovered during the stage
- **Commands** — add new commands if introduced (e.g. database migration commands in Stage 6)

`SPEC.md` remains the deep reference. `CLAUDE.md` should stay concise — implementation facts only, no design rationale. If in doubt about what belongs here vs SPEC.md: CLAUDE.md answers "what does this do", SPEC.md answers "why does it work this way".
