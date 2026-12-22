# CLAUDE.md

This file provides guidance to Claude Code when working with code in this repository.

## Project Overview

F1 Decoded is a public Formula 1 fan dashboard built in stages as a learning project. It is a split app: a **Flask JSON API** (repo root) backed by SQLite, and a **React + TypeScript SPA** (`client/`) built with Vite and Tailwind CSS v4. F1 data comes from the Jolpica API and news from RSS feeds, both refreshed on a schedule by APScheduler.

**Development stages:** Stages 1–10 complete; live on Vercel (frontend) and Render (API). Stage 11 (user accounts + personalisation) is backlogged as v2.

**Full project spec:** See `SPEC.md` — the single source of truth for architecture decisions, data shapes, schema, backlog and design rationale. `README.md` covers setup, deployment and the public overview.

---

## Commands

### Run both servers (local dev)

```bash
source .venv/bin/activate        # Python venv at repo root
pip install -r requirements.txt
cp .flaskenv.example .flaskenv   # set FLASK_DEBUG=1 locally
(cd client && npm install)
./start.sh                       # Flask on :5000 + Vite on :5173
```

### Frontend only (`client/`)

```bash
npm run dev       # Vite dev server
npm run build     # tsc -b && vite build
npm run lint      # ESLint
```

### Refresh data manually

```bash
curl http://localhost:5000/api/refresh   # triggers fetch_all()
python -m fetcher.jolpica                # run the Jolpica fetch as a script
```

### Production (Render)

```
gunicorn app:app --workers 1 --bind 0.0.0.0:$PORT
```

---

## Architecture

### Data flow

```
Jolpica API ──▶ fetcher/jolpica.py (fetch_all, backfill_missing_rounds) ──▶ SQLite f1.db
Wikimedia   ──▶ fetcher/photos.py (update_driver_photos, called by fetch_all) ──▶ drivers.photo_*
RSS feeds   ──▶ fetcher/news.py (fetch_news) ──▶ in-memory NEWS list
                                     │
APScheduler: runs both on startup, then every 60 min
                                     │
app.py /api/* routes ──▶ db.py queries / NEWS ──▶ jsonify()
                                     │
React (client/src/api/index.ts) ──▶ pages + components render the UI
```

- Flask is a **pure JSON API** — no templates, no HTML rendering.
- SQLite (`f1.db`, gitignored) is the source of truth for all F1 data. News is **not** stored — it lives in the module-level `NEWS` list and is rebuilt on each fetch.
- React Router handles all navigation client-side; `client/vercel.json` rewrites every path to `index.html`.

---

## Key Files

### `app.py`

Flask app, CORS and all `/api/*` routes. On import it:

1. Runs `bootstrap_if_needed()` — always calls `create_tables()` (which also adds any missing columns), then, if the `drivers` table is empty, `seed()`. It makes no outside calls, so the app imports in well under a second. This is what makes Render's ephemeral disk work.
2. Starts the scheduler via `init_scheduler()`, guarded by `WERKZEUG_RUN_MAIN in ("1", "true") or not app.debug` to avoid a double start under the debug reloader.
3. Calls `fetch_news()` once.

CORS origin comes from `CORS_ORIGINS` (defaults to `*`).

| Route | Returns |
| --- | --- |
| `/api/health` | `{ status: "ok" }`, or 503 `{ status: "starting" }` until the first fetch after startup has run |
| `/api/dashboard` | top 3 drivers/teams, next race, `next_season` (between seasons, after `COMING_SOON_DELAY_DAYS`), last race, news |
| `/api/standings` | driver and constructor standings |
| `/api/drivers`, `/api/drivers/<slug>` | driver list; driver + race results (404 if unknown) |
| `/api/teams`, `/api/teams/<slug>` | team list; team + drivers + race results (404 if unknown) |
| `/api/calendar` | schedule with derived `status` (previous/next/past/upcoming) and IANA `timezone` |
| `/api/ticker` | ticker items: last race podium, top news headline, next race |
| `/api/news` | top 4 news items |
| `/api/refresh` | runs `fetch_all()`; 200 or 500 |

### `config.py`

Season selection. `get_season()` returns the active season (latest with a finished race, or `F1_SEASON` if set); `refresh_season()` re-checks it. `LINEUP_SEASON` is the season `f1_data.py` describes. `COMING_SOON_DELAY_DAYS` (env `F1_COMING_SOON_DELAY_DAYS`, default 14) is how long after a season's final race the dashboard keeps showing the finished season before switching to the next season's opener or "Season Is Coming".

### `db.py`

SQLite connection (`get_connection()`, row factory) and all queries. `create_tables()` defines `drivers` (including `photo_*` columns), `teams`, `driver_team_seasons`, `driver_standings`, `constructor_standings`, `schedule`, `races`, `race_results`. Getter functions (`get_driver_standings`, `get_schedule`, `get_driver_by_slug`, `get_team_race_results`, …) take an optional `season`; when omitted they use `get_season()` from `config.py`.

### `seed.py` + `f1_data.py`

`seed()` inserts teams, drivers and `driver_team_seasons` rows for `LINEUP_SEASON` (2026) from the hardcoded `DRIVERS` / `TEAMS` in `f1_data.py`. `f1_data.py` is now **seed-only** — no route reads it.

### `fetcher/jolpica.py`

Jolpica client (`BASE_URL = "https://api.jolpi.ca/ergast/f1"`).

- `DRIVER_ID_MAP` / `CONSTRUCTOR_ID_MAP` normalise Jolpica IDs (`max_verstappen`, `rb`) to F1 Decoded slugs (`max-verstappen`, `racing-bulls`).
- `fetch_driver_standings`, `fetch_constructor_standings`, `fetch_schedule`, `fetch_last_race_results`, `fetch_race_results_by_round` — fetch + transform; return `None`/`[]` on failure.
- `write_to_db(...)` — upserts whatever data it is given into SQLite.
- `fetch_all(season=None)` — runs the four fetches and `write_to_db`, stores next season's calendar, then `update_driver_photos()` for drivers not yet checked. Returns `True`/`False`. Calls `refresh_season()` first, so a new season is picked up on the hourly run.
- `backfill_missing_rounds()` — fetches results for past rounds missing from `races`.

### `fetcher/photos.py`

Driver photos from Wikimedia Commons. `update_driver_photos()` takes each driver's Wikipedia article from Jolpica's `/{season}/drivers.json`, looks up the article's lead image on English Wikipedia, then reads that file's licence, author and a 400px thumbnail from Commons. It keeps the photo only when `is_free_license()` accepts the licence (CC BY, CC BY-SA, CC0, UK OGL, public domain) and, where the licence needs one, there is an author to credit. Files missing on Commons (non-free images uploaded only to English Wikipedia) are skipped. Results go in the `drivers.photo_*` columns; `photo_checked` stops a driver being looked up again until the next deploy rebuilds the database. Errors are logged and leave drivers unchecked, so the next hourly run retries.

### `fetcher/news.py`

`FEEDS` lists five RSS sources (Autosport, Motorsport.com, The Race, RaceFans, BBC Sport). `fetch_news()` merges entries, sorts newest first, and replaces `NEWS` with the top 4 (`headline`, `category`, `link`). Failing feeds are skipped silently.

### `fetcher/scheduler.py`

`init_scheduler()` starts a `BackgroundScheduler` and returns at once. Its first job, `startup_fetch()`, runs straight away in the background (`fetch_all()`, `backfill_missing_rounds()`, `fetch_news()`) and sets `startup_done` when it finishes, which `is_ready()` and `/api/health` read. `fetch_all` and `fetch_news` then run every 60 minutes.

### `fetcher/circuit_timezones.py`

`CIRCUIT_TIMEZONES` maps a race's `locality` to an IANA timezone string, used by `/api/calendar`.

### `client/src/`

- `api/index.ts` — `BASE_URL` (from `VITE_API_URL`, falls back to `http://127.0.0.1:5000`, plus `/api`), all TypeScript response interfaces, and one `fetch*` function per endpoint.
- `App.tsx` — React Router routes: `/`, `/drivers`, `/drivers/:driverId`, `/teams`, `/teams/:teamId`, `/standings`, `/calendar`.
- `components/` — `Layout`, `Nav` (active state via `useLocation().pathname.startsWith(to)`), `Footer`, `PageHeader`, `Ticker` (fetches `/ticker` itself; `requestAnimationFrame` scroll with drag-resume), `DriverPhoto` (photo or grey placeholder, also on load error) and `PhotoCredit` (author, licence and Commons link).
- `pages/` — `Dashboard`, `Drivers`, `DriverDetail`, `Teams`, `TeamDetail`, `Standings` (drivers/constructors tab), `Calendar` (track time / my time toggle).
- `utils/formatDate.ts` — shared `D Mon YYYY` formatter; parses as UTC to avoid date shifts.

---

## CSS Conventions

Tailwind CSS **v4** via `@tailwindcss/vite`. Design tokens live in the `@theme` block in `client/src/index.css` — there is no `tailwind.config.js`.

| Namespace | Purpose |
| --- | --- |
| `carbon` | Dark background surfaces |
| `silver` | Text and border shades |
| `accent` | UI accents (white, amber, bronze) |
| `team` | Per-team identity colours |

**Dynamic team colours use inline styles, not Tailwind classes** — Tailwind can't generate classes built at runtime. Use the hex from the API:

```tsx
<div style={{ borderLeft: `4px solid ${team.color}` }}>
```

`team-*` tokens are for static class references only.

---

## ID and Slug Conventions

Drivers and teams use hyphenated full-name slugs everywhere (DB, API, URLs): `max-verstappen`, `george-russell`, `red-bull`, `racing-bulls`. Jolpica's IDs (`max_verstappen`, `russell`, `red_bull`, `rb`) are normalised in `fetcher/jolpica.py` before anything is written. Frontend detail routes use the same slugs: `/drivers/max-verstappen`.

---

## Known Patterns and Gotchas

**Single Gunicorn worker** — keep `--workers 1`; more workers would each start their own APScheduler and double-run fetches.

**Ephemeral disk** — on Render, `f1.db` is wiped on every deploy and rebuilt by `bootstrap_if_needed()` on startup. Don't store anything there that can't be re-fetched.

**No outside calls at import time** — Gunicorn's worker can't serve until `app.py` has been imported. Keep Jolpica, Wikimedia and RSS calls in scheduler jobs, never at module level or in `bootstrap_if_needed()`, and give every outside request a timeout (`REQUEST_TIMEOUT` in `fetcher/jolpica.py`, `FEED_TIMEOUT` in `fetcher/news.py`). A fresh start makes about 45 such calls; done during import, one slow response stalled the PR #9 deploy on Render.

**Automatic season** — `config.get_season()` returns the latest season with at least one finished race (checked against Jolpica at startup and again before every hourly `fetch_all()`). Through the winter the site stays on the season just ended and moves to the new one after its first race, without a restart. Jolpica URLs always name the season — never `/current/`, which flips to the new year on 1 January. Set `F1_SEASON` to pin a season. If Jolpica can't be reached, the last known season is kept (on a fresh database: the latest season in `races`, else `LINEUP_SEASON`).

**New-season lineup comes from the feed** — `write_to_db()` adds any driver or team missing from the database, and each driver's `driver_team_seasons` row for the season, from the driver standings. `f1_data.py` only needs updating for display details: new teams arrive without a colour, car name or principal.

**Team lineups vs stand-ins** — `db._regular_driver_ids()` picks each team's lineup as its two drivers with the most race starts that season (all attached drivers before the first race). Others are stand-ins: `regular: false` in `/api/drivers` and team detail, still in standings and with their own pages. The Drivers page lists them under "Also raced"; team pages under "Also raced:".

**Slugs for unmapped drivers** — `fetcher/jolpica.driver_slug()` uses `DRIVER_ID_MAP`, else hyphenates the driver's name (Rafael Câmara → `rafael-camara`). Never fall back to Jolpica's raw `driverId`, which has underscores.

**Next-season lineup window** — from `COMING_SOON_DELAY_DAYS` after the finale until the new season's first race, `/api/drivers` and `/api/teams` return `next_season`. The Drivers and Teams pages then title themselves with that year and show a "to be confirmed" note above last season's lineup, because Jolpica publishes no drivers or teams for a season before its first race.

**Photo credits are required** — every photo shown must show its credit (author, licence, link to the Commons file) somewhere the user can reach. Driver cards show it on hover and link to the driver page, which shows it in full. Don't add a photo source without its licence and author, and don't show `photo_url` without `PhotoCredit` nearby.

**Schema additions need `_LATER_COLUMNS`** — `create_tables()` uses `CREATE TABLE IF NOT EXISTS`, which leaves an existing table alone. A new column also goes in `_LATER_COLUMNS` in `db.py`, so local databases get it via `ALTER TABLE`. `bootstrap_if_needed()` calls `create_tables()` on every start for this reason.

**`position` nullable in standings** — Jolpica omits `position` for non-classified drivers. `positionText` is used instead, with `"-"` mapped to `None`.

**`race.copy()` before mutating** — schedule rows are shared; copy before adding derived fields such as `status`.

**Calendar status** — derived per request by comparing ISO `YYYY-MM-DD` strings with `date.today().isoformat()`. Never stored.

**`VITE_API_URL` is build-time** — changing it on Vercel needs a rebuild, not just a restart.

---

## Updating This File

Update `CLAUDE.md` alongside `SPEC.md` whenever a stage closes or the architecture changes. Review:

- **Project Overview** — current stage and what's next
- **Commands** — new scripts or commands
- **Architecture / Data flow** — when data sources or flow change
- **Key Files** — new files, renamed functions, changed responsibilities
- **Known Patterns and Gotchas** — new pitfalls; remove ones that get fixed

`SPEC.md` remains the deep reference. Keep `CLAUDE.md` concise — implementation facts only, no design rationale. If in doubt: CLAUDE.md answers "what does this do", SPEC.md answers "why does it work this way".
