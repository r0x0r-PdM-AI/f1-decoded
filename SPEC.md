# F1 Decoded — Project Spec

> Living developer reference. Updated as decisions are made.
> Not a task list — that lives in the Phase tracker.
> This is the _what_ and _why_ behind every design decision.

---

## Project Overview

**Name:** F1 Decoded
**Type:** Personalised Formula 1 fan dashboard
**Vision:** A public Formula 1 fan dashboard tracking championship standings, race results, upcoming race previews, and F1 news — with a distinct visual identity built from the ground up. No user accounts or personalization. User accounts and personalization are backlogged as a potential v2.

---

## Stage Progress

| Stage | Theme                           | Status      | Notes                                               |
| ----- | ------------------------------- | ----------- | --------------------------------------------------- |
| 1     | Visual Shell                    | ✅ Complete |                                                     |
| 2     | Hardcoded Content               | ✅ Complete |                                                     |
| 3     | JavaScript Interactivity        | ✅ Complete |                                                     |
| 4     | Flask Templating                | ✅ Complete |                                                     |
| 5     | Real Data Layer                 | ✅ Complete |                                                     |
| 6     | Database Integration            | ✅ Complete |                                                     |
| 7     | Polish + Content Pass           | ✅ Complete |                                                     |
| 8     | React Frontend                  | To Do       |                                                     |
| 9     | Deployment                      | To Do       |                                                     |
| 10    | User Accounts + Personalization | Backlog     | Deferred — public-only site for now. Revisit as v2. |

---

## Stage 1 — Visual Shell

### Pages

| Page      | File             | Purpose                                                              |
| --------- | ---------------- | -------------------------------------------------------------------- |
| Dashboard | `index.html`     | Hero, championship snapshot, next race preview, news teasers, footer |
| Drivers   | `drivers.html`   | Grid of driver cards                                                 |
| Teams     | `teams.html`     | Grid of constructor cards                                            |
| Calendar  | `calendar.html`  | Season race schedule                                                 |
| Standings | `standings.html` | Championship table                                                   |

### Homepage Sections (Stage 1 — static only)

1. **Hero** — Full-width banner. Race name, location, date. Strong typographic statement.
2. **Championship Snapshot** — Top 3 drivers + top 3 constructors. Card layout.
3. **Next Race Preview** — Circuit, date, one key stat line. Teaser block.
4. **Latest News** — 4 headline cards. Placeholder text.
5. **Footer** — Logo, nav links, data attribution line.

### Navigation

```
F1 Decoded [logo] | Dashboard · Drivers · Teams · Calendar · Standings
```

- Horizontal nav on desktop
- Collapses to hamburger on mobile
- Stage 1: structure and links only, no JavaScript behaviour

**Finalized nav decisions:**

- Container: `max-w-7xl mx-auto px-6 lg:px-8` — standard editorial padding
- Background: `carbon-800`
- Wordmark: `font-display text-2xl uppercase tracking-wide text-accent-white` — source text in title case, uppercase handled by Tailwind
- Inactive links: `text-silver-400 hover:text-silver-100 transition-colors`
- Active link: `text-accent-white border-b-2 border-accent-amber pb-1`
- Link style: `font-body text-sm uppercase tracking-widest`

### Intentional Exclusions (Stage 1)

- No JavaScript behaviour
- No backend or API
- No data — all content is placeholder
- No My Dashboard / user account nav item — public-only site, no user accounts planned in current roadmap

---

## Stage 1 — Completion Notes

**Pages delivered:**

- `index.html` — Full homepage: nav, hero, championship snapshot, next race preview, news cards, footer
- `drivers.html`, `teams.html`, `calendar.html`, `standings.html` — Nav + page header shell + footer

**Tailwind fluency built:**

- Custom token usage across all pages — carbon, silver, accent namespaces
- Responsive prefixes (`lg:`) and their viewport behaviour
- Arbitrary values (`grid-cols-[180px_1fr]`)
- Compile step understanding — watch process, browser cache behaviour
- Background alternation pattern for visual depth — carbon-950 / carbon-900 / carbon-800

**Key decisions made during Stage 1:**

- Accent color shifted away from Ferrari red to avoid team color collision in Stage 2
- Typography: all caps for labels and UI, title case for proper names
- Nav padding locked at `px-6 lg:px-8` — standard editorial
- Leader card: explicit four-side borders to avoid Tailwind class conflict
- Copy/adapt pattern used for inner pages — not Copilot generation

**Dev environment confirmed:**

- Tailwind watch + Live Server running in parallel
- Edit → compile → reload loop under 1 second

**Tailwind comfort at Stage 1 close:** 3.5 / 5

---

## Stage 2 — Hardcoded Content

### Homepage Restructure

- Hero absorbs the Next Race Preview section. Hero now shows: race name, circuit, country, date, one key stat line.
- Next Race Preview section removed as a standalone section.
- Latest News section redesigned: compact 4-card row, headline + category tag only, reduced padding. No excerpts, no large images.
- Four sections total: Hero, Championship Snapshot, Latest News, Footer.

### Deferred Enhancements

- Auto-scrolling news ticker — deferred to Stage 3 (requires JavaScript)
- Mobile hamburger nav — deferred to Stage 3 (already logged)

### Pages & Content

- `index.html` — real placeholder data: next race, top 3 drivers + constructors with points, 4 news headlines with category tags
- `drivers.html` — 22 driver cards. Fields: name, team, nationality, car number. Team accent stripe.
- `teams.html` — 11 constructor cards. Fields: team name, nationality, car name, principal name. Team accent stripe.
- `standings.html` — full drivers + constructors championship tables. Fields: rank, name, team, points, wins. Alternating row pattern.
- `calendar.html` — full 2026 race calendar. Fields: round, race name, circuit, country, date. Past rounds visually distinct from upcoming.

### 2026 Teams & Drivers

| Team         | Driver 1        | Driver 2          |
| ------------ | --------------- | ----------------- |
| Red Bull     | Max Verstappen  | Isack Hadjar      |
| Ferrari      | Charles Leclerc | Lewis Hamilton    |
| Mercedes     | George Russell  | Kimi Antonelli    |
| McLaren      | Lando Norris    | Oscar Piastri     |
| Aston Martin | Fernando Alonso | Lance Stroll      |
| Alpine       | Pierre Gasly    | Franco Colapinto  |
| Williams     | Alexander Albon | Carlos Sainz      |
| Racing Bulls | Liam Lawson     | Arvid Lindblad    |
| Haas         | Esteban Ocon    | Oliver Bearman    |
| Audi         | Nico Hulkenberg | Gabriel Bortoleto |
| Cadillac     | Valtteri Bottas | Sergio Pérez      |

### Team Colour Tokens

Team colours updated in Stage 4 to use hyphenated slugs matching `f1_data.py` team IDs:

```js
team: {
  "red-bull": "#3671C6",
  "ferrari": "#E8002D",
  "mercedes": "#27F4D2",
  "mclaren": "#FF8000",
  "aston-martin": "#229971",
  "alpine": "#FF87BC",
  "williams": "#64C4FF",
  "racing-bulls": "#F5F5F5",
  "haas": "#B6BABD",
  "audi": "#8C8C8C",
  "cadillac": "#2A2A3E",
}
```

### New Tailwind Patterns

- Team accent stripe: `border-l-4 border-l-[team-token]`
- Status badges: `accent.amber` for upcoming races, `silver.600` for past
- Table row alternation: `even:bg-carbon-900`
- Driver grid density: `grid-cols-2 lg:grid-cols-4`

---

## Stage 2 — Completion Notes

**Pages delivered:**

- `index.html` — Hero restructured, next race absorbed into hero, championship snapshot updated to 2026 placeholder data, news section compressed to compact 4-card row
- `drivers.html` — Full 22-driver grid, 2-column layout, team accent stripes, photo placeholder structure
- `teams.html` — Full 11-constructor grid, engine supplier + car name fields, team accent stripes
- `standings.html` — Full drivers + constructors tables, tab shell structure, Drivers visible by default, Constructors hidden pending Stage 3 JavaScript
- `calendar.html` — Full 24-round calendar, three row types (past/next race/upcoming), next race callout with amber stripe and larger treatment

**New Tailwind patterns introduced:**

- Team accent stripe: `border-l-4 border-l-[team-token]`
- Status badges: bordered label with `text-accent-amber` or `text-silver-600`
- Table row alternation: manual odd/even bg classes
- Tab shell: `hidden` class on inactive panel
- Calendar row sizing variation: `py-6` vs `py-4` for next race prominence

**Key decisions made during Stage 2:**

- Cadillac token adjusted from `#1A1A2E` to `#2A2A3E` — original was too close to carbon-800 background
- Driver grid set to 2 columns — teammate pairing by data order, photo placeholder space built in
- Team names use official F1 classification names, not commercial sponsor names
- Nationality field replaced by engine supplier on team cards — more meaningful data in 2026 regulation context
- Tab JavaScript deferred to Stage 3 as planned
- Auto-scroll news ticker deferred to Stage 3 as planned
- Homepage hero data reflects placeholder state — will be corrected when real data sourced in Stage 5

**Tailwind comfort at Stage 2 close:** 4 / 5

---

## Stage 3 — JavaScript Interactivity

### Interactions Built

| #   | Interaction          | File(s)                                                    | Pattern                                       |
| --- | -------------------- | ---------------------------------------------------------- | --------------------------------------------- |
| 1   | Standings tab toggle | `standings.html`, `js/standings.js`                        | `data-active` state attribute, class toggling |
| 2   | Mobile hamburger nav | All pages, `js/nav.js`                                     | `nav-open` class, shared JS file              |
| 3   | Driver filter        | Removed — see Navigation Architecture below                | —                                             |
| 4   | Calendar auto-scroll | `calendar.html`, `js/calendar.js`                          | `data-status` attribute, `scrollIntoView`     |
| 5   | News ticker          | `index.html` + all pages, `js/ticker.js`, `css/ticker.css` | CSS keyframe animation, JS pause/resume       |

### JavaScript Files

| File              | Scope            | Purpose                                            |
| ----------------- | ---------------- | -------------------------------------------------- |
| `js/nav.js`       | All pages        | Hamburger toggle, mobile menu open/close           |
| `js/standings.js` | `standings.html` | Tab toggle between Drivers and Constructors panels |
| `js/calendar.js`  | `calendar.html`  | Auto-scroll to previous race on page load          |
| `js/ticker.js`    | All pages        | Ticker duplication, animation pause/resume         |

### Shared CSS

- `css/ticker.css` — extracted from `index.html` and linked across all pages. First shared stylesheet in the project. Previews the modularisation that Flask templates will complete in Stage 4.

### Navigation Architecture Decision

Driver filter by team was removed. Rationale: 22 drivers is a small, scannable grid — a filter UI adds more friction than it solves.

Replaced with a navigation-by-relationship architecture:

- `teams.html` — each team card is clickable → navigates to **team detail page**
- Team detail page — shows team info + current drivers, each driver card clickable → navigates to **driver detail page**
- `drivers.html` — each driver card is clickable → navigates to same **driver detail page** (same destination, different entry point)

Two entry points, one destination. Driver detail page is the canonical page for a driver. Implementation deferred to Stage 4+.

### Calendar Status Model

Four `data-status` values defined on calendar row elements:

| Value      | Meaning                                                           |
| ---------- | ----------------------------------------------------------------- |
| `past`     | Race has happened, no special significance                        |
| `previous` | Most recent completed race — scroll anchor and future data target |
| `next`     | Next upcoming race — highlighted treatment                        |
| `upcoming` | Future races, standard treatment                                  |

**Stage 3:** Status values hardcoded in HTML.
**Stage 5:** Flask derives status dynamically at render time by comparing race dates against `date.today()`. No batch jobs. No stale flags. The `data-status` attribute and JS scroll logic require no changes — only the data source changes.

### Ticker Design Decisions

**Placement:** Global position on all pages, immediately below nav and above page content. Rationale: ticker contains time-sensitive status-level information (breaking news, live session, next race) — this is global site context, not page content.

**Three content slots (in priority order):**

1. **Breaking news** — most important headline at the time
2. **Live or most recent session status** — e.g. `Last Session: AUS Race — 1. Norris · 2. Piastri · 3. Leclerc`
3. **Next race countdown facts** — e.g. `Next Race: Chinese GP · Shanghai · 15 Mar 2026 · Last Winner: Verstappen`

When a session is live, session status floats to position 1.

**Ticker is not clickable.** Pauses on hover (desktop) and touch/hold (mobile). Resumes after a 2.5 second grace period on release — giving the user time to read before auto-scroll resumes.

**Drag-to-scroll** (desktop and touch) deferred to Stage 8. The CSS animation + JS transform interaction requires stateful component architecture to implement cleanly. React is the right layer for this.

**`prefers-reduced-motion`** respected — animation disabled for users with motion sensitivity OS setting.

### Ticker vs News Cards — Distinct Purposes

Both surfaces are intentional and serve different purposes:

- **Ticker** — ambient, continuous, data-oriented. Championship deltas, session status, race countdowns. User absorbs without stopping.
- **News cards** — curated, editorial, click-to-read. Featured race reports, driver news, technical analysis. User stops and engages.

Content in each surface will be distinct when real data is introduced in Stage 5.

### Stage 3 — Completion Notes

**New JS patterns introduced:**

- `addEventListener` for click, mouseenter, mouseleave, touchstart, touchend, resize
- `classList.add`, `classList.remove`, `classList.toggle` for state-driven appearance
- State via `data-*` attributes — decouples JS state from CSS appearance
- Null check wrappers — defensive practice for shared scripts
- Guard clauses via `dataset` attribute checks
- `scrollIntoView` with `behavior: smooth` and `block: start`
- CSS `@keyframes` animation controlled by JS class toggling
- `DOMMatrix` for reading computed transform values
- `cloneNode(true)` for DOM duplication
- Shared JS files across multiple pages (`nav.js`, `ticker.js`)
- Shared CSS file (`ticker.css`) — first modular asset

**Key decisions made during Stage 3:**

- `nav-open` class pattern chosen over `hidden` toggle to avoid conflict with Tailwind's `lg:flex` responsive utility
- Ticker CSS extracted to shared file to avoid maintaining identical `<style>` blocks across five pages — previews Flask template modularity
- Driver filter removed in favour of navigation-by-relationship architecture
- Calendar filter removed — smart scroll default solves the UX problem without UI mechanics
- Ticker drag-from-position deferred to Stage 8 React rebuild
- Sticky nav flagged for Stage 7 polish

**JS comfort at Stage 3 close:** 4.5 / 5

---

## Stage 4 — Flask Templating

### Architecture

Flask serves all pages via routes defined in `app.py`. Templates live in `templates/`. Static assets (CSS, JS) live in `static/`. Data lives in `f1_data.py`. These layers are intentionally separate — each has one job.

**Request/response flow:**

```
Browser → GET /drivers
            ↓
          app.py — drivers_list() route
            ↓
          f1_data.py — DRIVERS list fetched + enriched
            ↓
          templates/drivers.html — Jinja2 renders with data
            ↓
Browser ← Complete HTML response
```

### Routes

| Route                  | Function        | Template             | Data passed                                                    |
| ---------------------- | --------------- | -------------------- | -------------------------------------------------------------- |
| `/`                    | `index`         | `index.html`         | `next_race`, `top3_drivers`, `top3_teams`, `news`, `last_race` |
| `/drivers`             | `drivers_list`  | `drivers.html`       | `drivers` (all 22, enriched)                                   |
| `/teams`               | `teams_list`    | `teams.html`         | `teams` (all 11)                                               |
| `/standings`           | `standings`     | `standings.html`     | `driver_standings`, `team_standings`                           |
| `/calendar`            | `calendar`      | `calendar.html`      | `races` (with status, time_local)                              |
| `/drivers/<driver_id>` | `driver_detail` | `driver_detail.html` | `driver`, `race_results`, `section="drivers"`                  |
| `/teams/<team_id>`     | `team_detail`   | `team_detail.html`   | `team`, `drivers`, `race_results`, `section="teams"`           |

### Data Module — `f1_data.py`

Contains four data lists and three helper functions. No Flask code — pure Python.

**Lists:** `DRIVERS`, `TEAMS`, `RACES`, `NEWS`

**Helper functions:**

| Function                | Purpose                                                          |
| ----------------------- | ---------------------------------------------------------------- |
| `get_driver(driver_id)` | Return single driver dict by slug, or None                       |
| `get_team(team_id)`     | Return single team dict by slug, or None                         |
| `enrich_driver(driver)` | Return copy of driver dict with `color` and `team` name injected |

_Note: renamed from `enrich_driver_with_color()` in Stage 5 — now injects both color and team display name._

### Calendar Status Logic

Status is derived dynamically in `app.py` on every `/calendar` request. Never stored in data.

```python
today = date.today()
past_races = [r for r in RACES if r["date"] < today]
future_races = [r for r in RACES if r["date"] >= today]
previous = max(past_races, key=lambda r: r["date"]) if past_races else None
next_race = min(future_races, key=lambda r: r["date"]) if future_races else None
```

Each race dict is copied (`race.copy()`) before adding `status` — original `RACES` list is never mutated.

### Team Color on Cards — Inline Style Pattern

Tailwind cannot process dynamic class names like `border-team-{{ driver.team_id }}`. Solution: inline styles for dynamic team colors.

```html
style="border-left: 4px solid {{ driver.color }};"
```

`driver.color` is injected via `enrich_driver()` in the route before passing to the template.

**VS Code CSS validator** flags Jinja2 expressions inside `style=""` as invalid — false positive. Suppressed via `.vscode/settings.json` with `css.validate: false`. `.vscode/` is gitignored.

### Template Inheritance

All pages extend `base.html`. Child templates define three blocks:

- `{% block title %}` — page title
- `{% block content %}` — page-specific HTML
- `{% block scripts %}` — page-specific JS (optional)

### Active Nav State

`base.html` uses a combined pattern to highlight the current nav item:

```jinja2
{% set active_section = section if section is defined else request.endpoint %}
```

- Standard pages: `request.endpoint` matches the route function name directly
- Detail pages (`driver_detail`, `team_detail`): route passes `section="drivers"` or `section="teams"` explicitly — `active_section` then highlights the correct parent nav item

### Stage 4 — Completion Notes

**New concepts introduced in Stage 4:**

- Flask application structure — `app.py`, `templates/`, `static/`, `f1_data.py`
- Route functions and the `@app.route` decorator
- `render_template()` and variable passing to Jinja2
- Jinja2 template inheritance — `extends`, `block`, `super`
- `url_for()` for asset paths and route links with parameters
- `request.endpoint` for context-aware rendering
- Python virtual environments — `.venv`, `pip`, `requirements.txt`
- Shared in-memory state mutation risk — `race.copy()` pattern
- Tailwind dynamic class limitation — inline style workaround

**Key decisions made during Stage 4:**

- Team colour token names updated to hyphenated slugs (`red-bull`, `aston-martin`, `racing-bulls`) to match `f1_data.py` team IDs
- `city` field added to race data — Spain hosts two races (Barcelona Round 9, Madrid Round 16)
- `status` never stored in race data — always derived at runtime from `date.today()`
- Detail pages (`/drivers/<driver_id>`, `/teams/<team_id>`) built in Stage 4 — slug-based URLs, `abort(404)` on missing records
- Driver slug pattern: full hyphenated name (`charles-leclerc`) — stable across seasons, unambiguous, URL-readable
- `.vscode/settings.json` added with `css.validate: false` — suppresses false positive on Jinja2 inline style expressions

**Flask comfort at Stage 4 close:** 3 / 5

---

## Stage 5 — Real Data Layer

### Architecture

Stage 5 introduces a data pipeline layer. A background fetcher calls the Jolpica API on a schedule, writes clean JSON to `data/`, and Flask reads from those files. Flask never calls the API directly.

**Data flow:**

```
APScheduler (every 60 min)
    ↓
fetcher/jolpica.py — calls Jolpica API
    ↓
data/*.json — local JSON cache
    ↓
f1_cache.py — cache reader
    ↓
app.py routes — read from cache, pass to templates
    ↓
Browser ← HTML response
```

### API Source

- **Jolpica** (`https://api.jolpi.ca/ergast/f1`) — Ergast successor, backwards-compatible endpoints, no authentication required
- Rate limit: 200 requests/hour — cache layer ensures one fetch per hour maximum regardless of page load volume
- `/ergast/f1` is a legacy-compatible path maintained by Jolpica — the only available public interface as of Stage 5

### New Files

| File                   | Purpose                                                      |
| ---------------------- | ------------------------------------------------------------ |
| `fetcher/__init__.py`  | Makes `fetcher` a Python package                             |
| `fetcher/jolpica.py`   | Jolpica API client — fetch functions, ID maps, `fetch_all()` |
| `fetcher/scheduler.py` | APScheduler setup — runs `fetch_all()` on startup + hourly   |
| `f1_cache.py`          | Cache reader — Flask routes call these to read JSON files    |
| `.flaskenv`            | Dev environment config — `FLASK_DEBUG=1`                     |
| `data/.gitkeep`        | Tracks empty `data/` directory in Git                        |

### Cache Files (generated, gitignored)

| File                         | Contents                                |
| ---------------------------- | --------------------------------------- |
| `driver_standings.json`      | Full driver championship standings      |
| `constructor_standings.json` | Full constructor championship standings |
| `schedule.json`              | Full 2026 race calendar                 |
| `last_race_results.json`     | Most recent race results + metadata     |
| `last_updated.json`          | UTC timestamp of last successful fetch  |

### ID Normalization

Jolpica driver and constructor IDs differ from F1 Decoded slugs. Normalized at fetch time via mapping dicts in `fetcher/jolpica.py`. Cache files always use F1 Decoded slugs. Flask never sees Jolpica's ID format.

**Key mapping differences discovered against live API:**

- Jolpica uses `arvid_lindblad` (not `lindblad`) — multi-word name gets full `firstname_lastname` treatment
- Jolpica uses `rb` (not `racing_bulls`) for Racing Bulls constructor ID
- Non-classified drivers have no `position` key — `positionText` used instead, `"-"` mapped to `null`

### Stage 5 — Completion Notes

**New concepts introduced in Stage 5:**

- `requests` library — HTTP calls, `raise_for_status()` pattern
- JSON file I/O — `json.dump()` with `ensure_ascii=False`, `json.load()`
- `os.path` — portable path construction with `__file__` and `os.path.abspath()`
- APScheduler — background thread scheduling alongside Flask
- `.flaskenv` vs `.env` distinction — `.flaskenv` committed, `.env` gitignored
- Werkzeug dual-process model in debug mode and the `WERKZEUG_RUN_MAIN` guard
- UTC as storage format — display timezone conversion deferred to Stage 7
- Cache-aside pattern — fetch once, serve many, refresh on schedule

**Key decisions made during Stage 5:**

- Jolpica chosen over Ergast (shut down end of 2024) — drop-in compatible successor
- `positionText` used instead of `position` — `position` key absent for non-classified drivers
- `data/` gitignored with `!data/.gitkeep` negation — tracks folder without committing generated files
- `ensure_ascii=False` on all `json.dump()` calls — preserves Unicode characters (Hülkenberg, Pérez)
- UTC stored in cache, timezone conversion implemented in Stage 7

**Flask comfort at Stage 5 close:** 3.5 / 5

---

## Stage 6 — Database Integration

### Architecture

Stage 6 replaces the hybrid data architecture (Jolpica cache + `f1_data.py`) with a single source of truth: SQLite. All data — master records, standings, schedule, and race results — lives in `f1.db`. Flask routes query the DB exclusively via `db.py`. The JSON cache is retained as a debug fallback but is no longer load-bearing.

**Data flow:**

```
App startup
    ↓
db.py — create_tables() — idempotent, runs every startup
    ↓
seed.py (one-time) — inserts drivers, teams, driver_team_seasons from f1_data.py
    ↓
fetcher/scheduler.py — init_scheduler()
    ↓
fetch_all() — calls Jolpica, writes to DB + JSON fallback
    ↓
backfill_missing_rounds() — fills any past rounds not yet in races table
    ↓
APScheduler — fetch_all() every 60 minutes
    ↓
app.py routes — query DB via db.py, pass dicts to templates
    ↓
Browser ← HTML response
```

### Schema

**`drivers`** — master data, seeded from `f1_data.py`

| Column        | Type    | Notes                             |
| ------------- | ------- | --------------------------------- |
| `id`          | INTEGER | PRIMARY KEY AUTOINCREMENT         |
| `slug`        | TEXT    | UNIQUE NOT NULL — URL routing key |
| `name`        | TEXT    | Full display name                 |
| `first_name`  | TEXT    |                                   |
| `last_name`   | TEXT    |                                   |
| `code`        | TEXT    | Three-letter code e.g. `LEC`      |
| `nationality` | TEXT    |                                   |
| `number`      | INTEGER | Car number                        |

**`teams`** — master data, seeded from `f1_data.py`

| Column        | Type    | Notes                             |
| ------------- | ------- | --------------------------------- |
| `id`          | INTEGER | PRIMARY KEY AUTOINCREMENT         |
| `slug`        | TEXT    | UNIQUE NOT NULL — URL routing key |
| `name`        | TEXT    |                                   |
| `nationality` | TEXT    |                                   |
| `car_name`    | TEXT    |                                   |
| `principal`   | TEXT    |                                   |
| `color`       | TEXT    | Hex string e.g. `#E8002D`         |

**`driver_team_seasons`** — driver-team assignment per season, handles mid-season changes

| Column       | Type    | Notes                               |
| ------------ | ------- | ----------------------------------- |
| `id`         | INTEGER | PRIMARY KEY AUTOINCREMENT           |
| `driver_id`  | INTEGER | FK → `drivers.id`                   |
| `team_id`    | INTEGER | FK → `teams.id`                     |
| `season`     | INTEGER | e.g. `2026`                         |
| `round_from` | INTEGER | DEFAULT 1                           |
| `round_to`   | INTEGER | NULL = active through end of season |

_Mid-season change pattern: set `round_to` on outgoing driver row, insert new row for replacement with `round_from = N`._

**`driver_standings`** — updated by fetcher on each run

| Column      | Type    | Notes                     |
| ----------- | ------- | ------------------------- |
| `id`        | INTEGER | PRIMARY KEY AUTOINCREMENT |
| `season`    | INTEGER |                           |
| `driver_id` | INTEGER | FK → `drivers.id`         |
| `position`  | INTEGER | Nullable                  |
| `points`    | REAL    | DEFAULT 0                 |
| `wins`      | INTEGER | DEFAULT 0                 |
| UNIQUE      |         | `(season, driver_id)`     |

**`constructor_standings`** — updated by fetcher on each run

| Column     | Type    | Notes                     |
| ---------- | ------- | ------------------------- |
| `id`       | INTEGER | PRIMARY KEY AUTOINCREMENT |
| `season`   | INTEGER |                           |
| `team_id`  | INTEGER | FK → `teams.id`           |
| `position` | INTEGER | Nullable                  |
| `points`   | REAL    | DEFAULT 0                 |
| `wins`     | INTEGER | DEFAULT 0                 |
| UNIQUE     |         | `(season, team_id)`       |

**`schedule`** — full season calendar, updated by fetcher

| Column         | Type    | Notes                     |
| -------------- | ------- | ------------------------- |
| `id`           | INTEGER | PRIMARY KEY AUTOINCREMENT |
| `season`       | INTEGER |                           |
| `round`        | INTEGER |                           |
| `race_name`    | TEXT    |                           |
| `circuit_name` | TEXT    |                           |
| `locality`     | TEXT    |                           |
| `country`      | TEXT    |                           |
| `date`         | TEXT    | ISO string `YYYY-MM-DD`   |
| `time_utc`     | TEXT    | e.g. `04:00:00Z`          |
| UNIQUE         |         | `(season, round)`         |

**`races`** — one row per completed race, FK anchor for results

| Column                  | Type    | Notes                                                                     |
| ----------------------- | ------- | ------------------------------------------------------------------------- |
| `id`                    | INTEGER | PRIMARY KEY AUTOINCREMENT                                                 |
| `season`                | INTEGER |                                                                           |
| `round`                 | INTEGER |                                                                           |
| `fastest_lap_driver_id` | INTEGER | FK → `drivers.id`, derived from `FastestLap.rank == 1` in Jolpica results |
| UNIQUE                  |         | `(season, round)`                                                         |

**`race_results`** — one row per driver per race

| Column             | Type    | Notes                                             |
| ------------------ | ------- | ------------------------------------------------- |
| `id`               | INTEGER | PRIMARY KEY AUTOINCREMENT                         |
| `race_id`          | INTEGER | FK → `races.id`                                   |
| `driver_id`        | INTEGER | FK → `drivers.id`                                 |
| `team_id`          | INTEGER | FK → `teams.id` — historical fact, self-contained |
| `position`         | INTEGER | Nullable for non-classified drivers               |
| `position_display` | TEXT    | UI display value — see Position Display Map below |
| `grid`             | INTEGER |                                                   |
| `laps`             | INTEGER |                                                   |
| `status`           | TEXT    | e.g. `"Finished"`, `"DNF"`                        |
| `points`           | REAL    |                                                   |
| `finish_time`      | TEXT    | Driver's finish time or gap                       |
| `fastest_lap`      | TEXT    | Driver's personal best lap this race              |
| UNIQUE             |         | `(race_id, driver_id)`                            |

### Position Display Map

Jolpica `positionText` values mapped to UI display strings:

| Jolpica value | Display      | Meaning              |
| ------------- | ------------ | -------------------- |
| `"1"`–`"22"`  | `"1"`–`"22"` | Classified finishers |
| `"R"`         | `"RET"`      | Retired              |
| `"D"`         | `"DSQ"`      | Disqualified         |
| `"W"`         | `"WTD"`      | Withdrawn            |
| `"F"`         | `"DNQ"`      | Did not qualify      |
| `"N"`         | `"NC"`       | Not classified       |
| `"E"`         | `"EXC"`      | Excluded             |

### Indexes

```sql
idx_dts_driver_season   ON driver_team_seasons(driver_id, season)
idx_dts_team_season     ON driver_team_seasons(team_id, season)
idx_results_race        ON race_results(race_id)
idx_standings_driver    ON driver_standings(season, driver_id)
idx_standings_team      ON constructor_standings(season, team_id)
```

### New Files

| File      | Purpose                                                              |
| --------- | -------------------------------------------------------------------- |
| `db.py`   | DB connection, `create_tables()`, all read/write query functions     |
| `seed.py` | One-time bootstrap — seeds `drivers`, `teams`, `driver_team_seasons` |

### Query Functions in `db.py`

| Function                                | Returns                                                                                       |
| --------------------------------------- | --------------------------------------------------------------------------------------------- |
| `get_driver_standings(season)`          | List — position, points, wins, driver slug/name/code, team name/slug/color                    |
| `get_constructor_standings(season)`     | List — position, points, wins, team slug/name/color                                           |
| `get_schedule(season)`                  | List — all schedule columns                                                                   |
| `get_all_drivers(season)`               | List — driver fields + team name/slug/color, ordered by constructor standing then last name   |
| `get_all_teams(season)`                 | List — all team fields + `standing_position`, ordered by constructor standing                 |
| `get_driver_by_slug(slug, season)`      | Single dict — driver + team data + standings, or None                                         |
| `get_team_by_slug(slug, season)`        | Single dict — team data + standings + `drivers` list, or None                                 |
| `get_last_race_results()`               | Dict — `race_name`, `round`, `season`, `podium` (list of 3), `fastest_lap` (dict or None)     |
| `get_driver_race_results(slug, season)` | List — `round`, `race_name`, `grid`, `position_display`, `points` for one driver              |
| `get_team_race_results(slug, season)`   | List — `round`, `race_name`, `driver_name`, `grid`, `position_display`, `points` for one team |

### Key Design Decisions

**Integer PKs with slug as unique index** — `id INTEGER PRIMARY KEY AUTOINCREMENT` on `drivers` and `teams`. Slug is a unique indexed column used for URL routing (`WHERE slug = ?`), not a foreign key. Protects against rename cascades when team or driver names change.

**`driver_team_seasons` junction table** — driver-team relationship stored with `season`, `round_from`, `round_to`. Handles multi-season history and mid-season driver changes without schema changes. Active assignment queried with `round_to IS NULL`.

**`race_results.team_id` is not redundant** — stores the team a driver raced for in that specific race as a historical fact. Independent of `driver_team_seasons`. If team assignments change retroactively, result records remain accurate.

**`races` and `schedule` are separate tables** — `schedule` is populated at season start from the Jolpica calendar endpoint. `races` rows are created when results are written. Joined on `(season, round)` when both are needed.

**`fastest_lap_driver_id` derived at write time** — Jolpica does not explicitly surface the fastest lap holder. The fetcher finds the result entry where `FastestLap.rank == 1` and resolves that driver's integer ID before writing the `races` row.

**Single tables with `season` column** — no archive tables. All historical data lives in the same tables, filtered by `season`.

**`INSERT OR REPLACE` for upsert** — standings and schedule use `INSERT OR REPLACE` against `UNIQUE(season, ...)` constraints. Safe to run on every fetch cycle.

**`row_factory = sqlite3.Row`** — all connections use column-name access. Query results converted to plain dicts via `dict(row)` before returning from `db.py` functions. Templates receive standard Python dicts.

**Backfill on startup** — `backfill_missing_rounds()` queries `schedule` for past rounds not yet in `races`, fetches and writes only the gaps. Self-limiting — becomes a no-op after the first complete run.

**`f1_data.py` retained as seed-only** — not deleted at Stage 6 close. Required by `seed.py` for bootstrapping master data. Marked with module docstring. Not imported anywhere in the running application.

**JSON cache retained as debug fallback** — `fetch_all()` still writes JSON files to `data/`. Not read by any route. Retained for debugging visibility into raw Jolpica responses. Removed at Stage 7 polish.

### Stage 6 — Completion Notes

**New concepts introduced in Stage 6:**

- SQLite — file-based relational database, no server required
- `sqlite3` — Python stdlib DB module, no install needed
- Schema design — tables, columns, primary keys, foreign keys, unique constraints
- `CREATE TABLE IF NOT EXISTS` — idempotent schema creation
- `PRAGMA foreign_keys = ON` — SQLite FK enforcement is opt-in per connection
- `sqlite3.Row` + `row_factory` — column-name access on query results
- Raw SQL — `SELECT`, `INSERT OR REPLACE`, `INSERT OR IGNORE`, `UPDATE`, `JOIN`, `LEFT JOIN`, `WHERE`, `ORDER BY`, `NULLS LAST`
- Junction table pattern — many-to-many relationship with additional attributes
- Upsert pattern — `INSERT OR REPLACE` with `UNIQUE` constraint as conflict target
- Integer autoincrement PK vs natural key — slug as routing key, integer as FK reference
- Seeding script — one-time data bootstrap separate from application runtime
- Cold-start backfill pattern — detect and fill gaps on startup rather than assuming complete data

**Flask comfort at Stage 6 close:** 4 / 5

---

## Stage 7 — Polish + Content Pass

### Overview

Stage 7 is a depth and polish pass on the existing Flask/Jinja2 app before the React migration in Stage 8. No new technology introduced. Goal: a fully content-complete, production-feeling Flask app that serves as the clean reference implementation for Stage 8.

### What Was Built

| Item                           | Files Changed                           | Notes                                                                                                                                                                 |
| ------------------------------ | --------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Sticky nav + scroll fade       | `base.html`, `shared.css`, `nav.js`     | Nav sticks to top, background fades to `rgba(26,26,26,0.8)` on scroll via `.scrolled` class                                                                           |
| Active nav on detail pages     | `app.py`, `base.html`                   | `section="drivers"/"teams"` passed from detail routes; `active_section` Jinja2 variable resolves nav highlight                                                        |
| Nav inline styles → shared.css | `base.html`, `static/css/shared.css`    | `shared.css` created; nav mobile open state and scroll fade styles extracted from inline blocks                                                                       |
| Last race results on homepage  | `db.py`, `app.py`, `index.html`         | Podium (P1/P2/P3) + fastest lap card; sits above Championship Snapshot; `get_last_race_results()` added to `db.py`                                                    |
| Driver detail race results     | `db.py`, `app.py`, `driver_detail.html` | Per-season results table; completed races only; `get_driver_race_results(slug)` added to `db.py`                                                                      |
| Team detail race results       | `db.py`, `app.py`, `team_detail.html`   | Combined table — all drivers, all rounds, ordered by round then driver last name; `get_team_race_results(slug)` added to `db.py`                                      |
| Timezone toggle on calendar    | `app.py`, `calendar.html`               | Track Time / My Time pill toggle; My Time default; both formatted via `Intl.DateTimeFormat(undefined, { timeZoneName: "shortOffset" })` for locale-consistent display |
| JSON cache removal             | `data/`                                 | `data/*.json` files deleted; `.gitkeep` retained; SQLite confirmed as single source of truth                                                                          |

### Sticky Nav Scroll Fade Pattern

Nav element has `id="main-nav"`. A scroll listener in `nav.js` toggles a `.scrolled` class when `window.scrollY > 10`. CSS in `shared.css` transitions `background-color` to a semi-transparent value — opacity is not used (would dim nav links along with background).

```css
#main-nav {
  transition:
    background-color 0.3s ease,
    backdrop-filter 0.3s ease;
}
#main-nav.scrolled {
  background-color: rgba(26, 26, 26, 0.8);
  backdrop-filter: blur(8px);
}
```

### Active Nav on Detail Pages

```jinja2
{% set active_section = section if section is defined else request.endpoint %}
```

Routes that pass `section`:

- `driver_detail` → `section="drivers"`
- `team_detail` → `section="teams"`

All other routes rely on `request.endpoint` matching the route function name.

### Last Race Results — Data Shape

`get_last_race_results()` returns:

```python
{
    "race_name": "Australian Grand Prix",
    "round": 1,
    "season": 2026,
    "podium": [
        {"position": 1, "driver_name": "...", "team_name": "...", "team_color": "#FF8000", "points": 25, "finish_time": "..."},
        {"position": 2, ...},
        {"position": 3, ...},
    ],
    "fastest_lap": {
        "driver_name": "...",
        "team_name": "...",
        "team_color": "...",
        "lap_time": "1:23.456"
    }
}
```

Returns `None` if no completed races exist. Template guards with `{% if last_race %}`.

### Fastest Lap Query Pattern

The fastest lap query joins `race_results` on both `driver_id` and `race_id` to retrieve `fastest_lap` (lap time). Uses round-ranged `driver_team_seasons` join (`round_from <= ? AND (round_to IS NULL OR round_to >= ?)`) to resolve the team the driver was racing for at that specific round — correct for mid-season change scenarios.

### Race Results Tables — Template Pattern

Both `driver_detail.html` and `team_detail.html` use:

- `loop.index0 % 2` for row alternation (more reliable than Tailwind `even:` inside `<tbody>`)
- `result.position_display[0:1].isdigit()` to distinguish classified finishes from DNF/DSQ/etc — classified gets `text-accent-amber`, others get `text-silver-400`

### Calendar Timezone Toggle

**Track Time** — circuit local time, derived server-side in `app.py` using Python `zoneinfo`.
**My Time** — user's browser local time, computed client-side via `Intl.DateTimeFormat`.

Both formatted with `Intl.DateTimeFormat(undefined, { hour: "2-digit", minute: "2-digit", timeZoneName: "shortOffset" })` for locale-consistent format (respects user's 12h/24h system preference) and consistent timezone notation (`UTC+9` rather than mixed named/offset abbreviations).

**`CIRCUIT_TIMEZONES` dict** in `app.py` maps `schedule.locality` → IANA timezone string. `app.py` enriches each race dict with `time_local = tz_string` (the IANA string, not a formatted time). The browser uses this as the `timeZone` option in `Intl.DateTimeFormat`.

**`time_utc` format note** — Jolpica stores `time_utc` with a trailing `Z` (e.g. `04:00:00Z`). Strip with `.rstrip("Z")` or `/Z$/` regex before constructing ISO datetime strings.

**Toggle UI** — pill toggle with two buttons (`Track Time` / `My Time`). Active state: `bg-accent-amber text-carbon-950`. Inactive: `text-silver-400`. `applyToggleState(showLocal)` function handles both time display update and button state update. Default: My Time (`showLocalTime = true` on page load).

**Post-Stage 9 enhancement:** Add `timezone` column to `schedule` table to replace `CIRCUIT_TIMEZONES` lookup dict. Eliminates the hardcoded locality-to-IANA mapping.

### New Query Functions Added in Stage 7

| Function                                | Returns                                                    |
| --------------------------------------- | ---------------------------------------------------------- |
| `get_last_race_results()`               | Dict — podium + fastest lap for most recent completed race |
| `get_driver_race_results(slug, season)` | List — per-round results for one driver                    |
| `get_team_race_results(slug, season)`   | List — per-round results for both team drivers combined    |

### Stage 7 — Completion Notes

**Key decisions made during Stage 7:**

- Scroll fade uses `background-color` transition, not `opacity` — opacity dims nav links along with background
- Fastest lap card is a fourth, visually subordinate card in the podium row — smaller padding, no team color stripe
- Homepage section order: Hero → Last Race Results → Championship Snapshot → News → Footer
- Team detail race results: combined table (all drivers, all rounds) rather than split by driver — mirrors constructor points structure
- `Intl.DateTimeFormat(undefined, ...)` with `undefined` locale respects user's system locale automatically — no hardcoded `"en-US"`
- `timeZoneName: "shortOffset"` chosen over `"short"` — produces consistent `UTC+N` format across all timezones; `"short"` produces mixed named/offset output depending on CLDR coverage
- Track time IANA string passed from server to browser as `data-track` attribute — browser formats both Track Time and My Time, ensuring locale-consistent hour format (12h vs 24h)
- JSON cache files deleted at Stage 7 — SQLite confirmed as single source of truth; `fetch_all()` still writes JSON as debug fallback if `/refresh` is hit

**Flask comfort at Stage 7 close:** 4.5 / 5

---

## Visual Identity

### Design Direction

- **Colour scheme:** Dark / carbon
- **Feel:** Editorial / magazine — typographically driven hero, data-dense below
- **Character:** High contrast, structured, distinctly F1 but not a copy of the official site

### Typography

| Role               | Font             | Source       |
| ------------------ | ---------------- | ------------ |
| Display / Headings | Barlow Condensed | Google Fonts |
| Body / UI          | Inter            | Google Fonts |

**Typography style decision:** All caps for labels and UI elements. Title case for proper names (driver names, team names, race names).

### Colour Tokens

#### Site UI Tokens

| Token          | Hex       | Usage                                                   |
| -------------- | --------- | ------------------------------------------------------- |
| `carbon.950`   | `#0a0a0a` | Page background                                         |
| `carbon.900`   | `#111111` | Card / surface background                               |
| `carbon.800`   | `#1a1a1a` | Elevated surface, nav background                        |
| `silver.100`   | `#f4f4f5` | Primary text                                            |
| `silver.400`   | `#a1a1aa` | Secondary / muted text                                  |
| `silver.600`   | `#52525b` | Borders, dividers                                       |
| `accent.white` | `#ffffff` | Active states, emphasis, selected nav items             |
| `accent.amber` | `#f97316` | CTAs, badges, featured content markers, live indicators |

#### Team Identity Tokens

Token names use hyphenated slugs matching `teams.slug` in the database. Defined in `tailwind.config.js` under `team.*` namespace. Used only for static Tailwind classes — dynamic team colors on cards use inline styles sourced from `teams.color`.

---

## Tailwind Setup

### Approach

- **Installation:** npm (not CDN)
- **Rationale:** CDN cannot access `tailwind.config.js` — custom tokens require a proper npm install and build step.

**Important:** Always run the Tailwind watch process alongside `flask run` — Tailwind classes added to templates will not compile without it.

```bash
# Terminal 1
flask run

# Terminal 2
npx tailwindcss -i ./src/input.css -o ./static/dist/output.css --watch
```

### tailwind.config.js (current — Stage 4, unchanged through Stage 7)

```js
module.exports = {
  content: ["./templates/**/*.html"],
  theme: {
    extend: {
      colors: {
        carbon: {
          800: "#1a1a1a",
          900: "#111111",
          950: "#0a0a0a",
        },
        silver: {
          100: "#f4f4f5",
          400: "#a1a1aa",
          600: "#52525b",
        },
        accent: {
          white: "#ffffff",
          amber: "#f97316",
        },
        team: {
          "red-bull": "#3671C6",
          ferrari: "#E8002D",
          mercedes: "#27F4D2",
          mclaren: "#FF8000",
          "aston-martin": "#229971",
          alpine: "#FF87BC",
          williams: "#64C4FF",
          "racing-bulls": "#F5F5F5",
          haas: "#B6BABD",
          audi: "#8C8C8C",
          cadillac: "#2A2A3E",
        },
      },
      fontFamily: {
        display: ["Barlow Condensed", "sans-serif"],
        body: ["Inter", "sans-serif"],
      },
    },
  },
  plugins: [],
};
```

---

## Folder Structure (current — Stage 7)

```
f1-decoded/
├── app.py                        ← Flask application — all routes, scheduler init, date filter, NEWS list, CIRCUIT_TIMEZONES
├── db.py                         ← DB connection, create_tables(), all query functions
├── seed.py                       ← One-time bootstrap — seeds drivers, teams, driver_team_seasons
├── f1_data.py                    ← Seed-only data source — used by seed.py only, not runtime app
├── fetcher/
│   ├── __init__.py               ← Package marker
│   ├── jolpica.py                ← Jolpica API client — fetch, parse, write_to_db, backfill
│   └── scheduler.py              ← APScheduler setup — fetch_all → backfill → scheduler.start
├── data/                         ← JSON debug fallback (gitignored except .gitkeep)
│   └── .gitkeep
├── templates/
│   ├── base.html                 ← Shared layout — sticky nav, ticker, footer, shared.css link
│   ├── index.html                ← Dashboard — hero, last race results, championship snapshot, news
│   ├── drivers.html
│   ├── teams.html
│   ├── standings.html
│   ├── calendar.html             ← Track Time / My Time toggle
│   ├── driver_detail.html        ← Driver info + 2026 results table
│   └── team_detail.html          ← Team info + combined 2026 results table
├── static/
│   ├── css/
│   │   ├── shared.css            ← Nav mobile open state, scroll fade styles
│   │   └── ticker.css
│   ├── js/
│   │   ├── nav.js                ← Hamburger toggle + scroll fade listener
│   │   ├── ticker.js
│   │   ├── standings.js
│   │   └── calendar.js
│   └── dist/
│       └── output.css            ← Compiled Tailwind output
├── src/
│   └── input.css                 ← Tailwind source directives
├── f1.db                         ← SQLite database (gitignored)
├── tailwind.config.js
├── package.json
├── requirements.txt
├── .flaskenv                     ← FLASK_DEBUG=1 — committed to repo
└── .venv/                        ← gitignored
```

---

## Open Decisions

| Decision                                  | Status                | Notes                                                                                                                                                                 |
| ----------------------------------------- | --------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Team colour palette                       | Resolved in Stage 2   | Team palette locked under `team.*` tokens                                                                                                                             |
| News card image treatment                 | Resolved in Stage 2   | No images on news cards — headline + category tag only                                                                                                                |
| Mobile nav behaviour                      | Resolved in Stage 3   | `nav-open` class pattern, shared `js/nav.js`                                                                                                                          |
| Team → driver detail navigation           | Resolved in Stage 4   | Implemented via Flask routes `/drivers/<driver_id>` and `/teams/<team_id>`                                                                                            |
| Calendar status derived dynamically       | Resolved in Stage 4   | Python derives status at runtime from `date.today()` — no hardcoding                                                                                                  |
| Date formatting on rendered pages         | Resolved in Stage 5   | `format_date` Jinja2 filter registered in `app.py` — converts `YYYY-MM-DD` strings to `D Mon YYYY`                                                                    |
| Hardcoded ID mapping dicts                | Resolved in Stage 5   | `DRIVER_ID_MAP` and `CONSTRUCTOR_ID_MAP` in `fetcher/jolpica.py`                                                                                                      |
| Driver/team master data source            | Resolved in Stage 6   | Migrated to SQLite — `f1_data.py` retained as seed-only                                                                                                               |
| `enrich_driver()` bridge pattern          | Resolved in Stage 6   | Removed — DB joins return complete driver + team data in one query                                                                                                    |
| Team color in database                    | Resolved in Stage 6   | `color` column seeded in `teams` table via `seed.py`                                                                                                                  |
| Driver ordering on /drivers               | Resolved in Stage 6   | Grouped by team, teams ordered by constructor standing                                                                                                                |
| Team ordering on /teams                   | Resolved in Stage 6   | Ordered by constructor standing position                                                                                                                              |
| Active nav on detail pages                | Resolved in Stage 7   | `driver_detail` and `team_detail` pass `section="drivers"/"teams"` — `active_section` Jinja2 variable resolves highlight                                              |
| Nav inline style block in base.html       | Resolved in Stage 7   | Extracted to `static/css/shared.css`                                                                                                                                  |
| Sticky nav                                | Resolved in Stage 7   | `position: sticky` + scroll fade via `.scrolled` class — `background-color` transition, not `opacity`                                                                 |
| Timezone-aware race time display          | Resolved in Stage 7   | `CIRCUIT_TIMEZONES` in `app.py` maps locality → IANA string; browser formats both Track Time and My Time via `Intl.DateTimeFormat` with `timeZoneName: "shortOffset"` |
| Last race results on homepage             | Resolved in Stage 7   | Podium + fastest lap card; `get_last_race_results()` in `db.py`                                                                                                       |
| Race results on detail pages              | Resolved in Stage 7   | Driver detail and team detail pages show 2026 results tables — `get_driver_race_results()` and `get_team_race_results()` in `db.py`                                   |
| JSON cache removal                        | Resolved in Stage 7   | `data/*.json` files deleted — SQLite is single source of truth                                                                                                        |
| Ticker drag-from-position resume          | Deferred to Stage 8   | CSS animation + JS transform conflict — cleaner in React stateful component                                                                                           |
| Ticker content wiring                     | Deferred to Stage 8   | Ticker content currently hardcoded — wire up with real data in React                                                                                                  |
| `%-d` date format flag                    | Deferred to Stage 9   | Mac/Linux only — revisit for production deployment environment                                                                                                        |
| `schedule.timezone` column                | Deferred post-Stage 9 | Add IANA timezone string as a DB column to replace `CIRCUIT_TIMEZONES` lookup dict in `app.py`                                                                        |
| Algorithmic slug derivation               | Deferred post-Stage 9 | Replace hardcoded `DRIVER_ID_MAP` / `CONSTRUCTOR_ID_MAP` with DB-backed change detection on ingestion                                                                 |
| Seed data automation                      | Deferred post-Stage 9 | Replace `f1_data.py` + `seed.py` with programmatic bootstrap                                                                                                          |
| Pre-season ordering by previous standings | Deferred post-Stage 9 | Before any current-season results exist, order by previous season's final standings                                                                                   |
| Smart race-aware scheduler                | Deferred post-Stage 9 | Replace hourly APScheduler interval with race-calendar-aware scheduler                                                                                                |
| Sprint race results                       | Deferred post-Stage 9 | Six rounds per season have sprint races — requires schema additions and separate Jolpica endpoints                                                                    |
| Mid-season change admin tooling           | Deferred post-Stage 9 | Simple admin route or script to update `driver_team_seasons` when real mid-season changes occur                                                                       |
| My Dashboard / user accounts nav item     | Backlog               | Public-only site — no user accounts in current roadmap. Revisit as v2 in Stage 10 backlog.                                                                            |
| User accounts + personalization           | Backlog — Stage 10    | Deferred from original Stage 7/8 plan. If pursued: register/login/logout, hashed passwords, session management, favourite drivers/teams, personalised dashboard.      |

---

_Last updated: Stage 7 complete — March 2026_
