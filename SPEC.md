# F1 Decoded — Project Spec

> Living developer reference. Updated as decisions are made.
> Not a task list — that lives in the Phase tracker.
> This is the _what_ and _why_ behind every design decision.

---

## Project Overview

**Name:** F1 Decoded
**Type:** Public Formula 1 fan dashboard
**Vision:** A public Formula 1 fan dashboard tracking championship standings, race results, upcoming race previews, and F1 news — with a distinct visual identity built from the ground up. No user accounts or personalization. User accounts and personalization are backlogged as a potential v2.

---

## Stage Progress

| Stage | Theme                            | Status      | Notes                                                     |
| ----- | -------------------------------- | ----------- | --------------------------------------------------------- |
| 1     | Visual Shell                     | ✅ Complete |                                                           |
| 2     | Hardcoded Content                | ✅ Complete |                                                           |
| 3     | JavaScript Interactivity         | ✅ Complete |                                                           |
| 4     | Flask Templating                 | ✅ Complete |                                                           |
| 5     | Real Data Layer                  | ✅ Complete |                                                           |
| 6     | Database Integration             | ✅ Complete |                                                           |
| 7     | Polish + Content Pass            | ✅ Complete |                                                           |
| 8     | React Frontend                   | ✅ Complete |                                                           |
| 9     | React UI Polish + Content Wiring | ✅ Complete | UI fidelity restore, Ticker, news wiring, date formatting |
| 10    | Deployment                       | ✅ Complete | Flask on Render, React on Vercel — both live              |
| 11    | User Accounts + Personalization  | Backlog     | Deferred — public-only site for now. Revisit as v2.       |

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

- `css/ticker.css` — extracted from `index.html` and linked across all pages. First shared stylesheet in the project.

### Navigation Architecture Decision

Driver filter by team was removed. Rationale: 22 drivers is a small, scannable grid — a filter UI adds more friction than it solves.

Replaced with a navigation-by-relationship architecture:

- `teams.html` — each team card is clickable → navigates to **team detail page**
- Team detail page — shows team info + current drivers, each driver card clickable → navigates to **driver detail page**
- `drivers.html` — each driver card is clickable → navigates to same **driver detail page** (same destination, different entry point)

Two entry points, one destination. Driver detail page is the canonical page for a driver.

### Calendar Status Model

Four `data-status` values defined on calendar row elements:

| Value      | Meaning                                                           |
| ---------- | ----------------------------------------------------------------- |
| `past`     | Race has happened, no special significance                        |
| `previous` | Most recent completed race — scroll anchor and future data target |
| `next`     | Next upcoming race — highlighted treatment                        |
| `upcoming` | Future races, standard treatment                                  |

### Ticker Design Decisions

**Placement:** Global position on all pages, immediately below nav and above page content.

**Three content slots (in priority order):**

1. **Breaking news** — most important headline at the time
2. **Live or most recent session status**
3. **Next race countdown facts**

**Ticker is not clickable.** Pauses on hover (desktop) and touch/hold (mobile). Resumes after a 2.5 second grace period on release.

**Drag-to-scroll** deferred to Stage 8/9. The CSS animation + JS transform interaction requires stateful component architecture to implement cleanly. React is the right layer for this.

**`prefers-reduced-motion`** respected — animation disabled for users with motion sensitivity OS setting.

### Stage 3 — Completion Notes

**Key decisions made during Stage 3:**

- `nav-open` class pattern chosen over `hidden` toggle to avoid conflict with Tailwind's `lg:flex` responsive utility
- Ticker CSS extracted to shared file
- Driver filter removed in favour of navigation-by-relationship architecture
- Calendar filter removed — smart scroll default solves the UX problem without UI mechanics
- Ticker drag-from-position deferred to Stage 8 React rebuild
- Sticky nav flagged for Stage 7 polish

**JS comfort at Stage 3 close:** 4.5 / 5

---

## Stage 4 — Flask Templating

### Architecture

Flask serves all pages via routes defined in `app.py`. Templates live in `templates/`. Static assets (CSS, JS) live in `static/`. Data lives in `f1_data.py`.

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
- Rate limit: 200 requests/hour — cache layer ensures one fetch per hour maximum

### Stage 5 — Completion Notes

**New concepts introduced in Stage 5:**

- `requests` library — HTTP calls, `raise_for_status()` pattern
- JSON file I/O — `json.dump()` with `ensure_ascii=False`, `json.load()`
- APScheduler — background thread scheduling alongside Flask
- `.flaskenv` vs `.env` distinction — `.flaskenv` committed, `.env` gitignored
- Werkzeug dual-process model in debug mode and the `WERKZEUG_RUN_MAIN` guard
- Cache-aside pattern — fetch once, serve many, refresh on schedule

**Flask comfort at Stage 5 close:** 3.5 / 5

---

## Stage 6 — Database Integration

### Architecture

Stage 6 replaces the hybrid data architecture (Jolpica cache + `f1_data.py`) with a single source of truth: SQLite. All data lives in `f1.db`. Flask routes query the DB exclusively via `db.py`.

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
fetch_all() — calls Jolpica, writes to DB
    ↓
backfill_missing_rounds() — fills any past rounds not yet in races table
    ↓
APScheduler — fetch_all() every 60 minutes
    ↓
app.py routes — query DB via db.py, return JSON
    ↓
Browser ← JSON response (Stage 8+)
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

**`driver_team_seasons`** — driver-team assignment per season

| Column       | Type    | Notes                               |
| ------------ | ------- | ----------------------------------- |
| `id`         | INTEGER | PRIMARY KEY AUTOINCREMENT           |
| `driver_id`  | INTEGER | FK → `drivers.id`                   |
| `team_id`    | INTEGER | FK → `teams.id`                     |
| `season`     | INTEGER | e.g. `2026`                         |
| `round_from` | INTEGER | DEFAULT 1                           |
| `round_to`   | INTEGER | NULL = active through end of season |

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

**`schedule`** — full season calendar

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

**`races`** — one row per completed race

| Column                  | Type    | Notes                     |
| ----------------------- | ------- | ------------------------- |
| `id`                    | INTEGER | PRIMARY KEY AUTOINCREMENT |
| `season`                | INTEGER |                           |
| `round`                 | INTEGER |                           |
| `fastest_lap_driver_id` | INTEGER | FK → `drivers.id`         |
| UNIQUE                  |         | `(season, round)`         |

**`race_results`** — one row per driver per race

| Column             | Type    | Notes                                             |
| ------------------ | ------- | ------------------------------------------------- |
| `id`               | INTEGER | PRIMARY KEY AUTOINCREMENT                         |
| `race_id`          | INTEGER | FK → `races.id`                                   |
| `driver_id`        | INTEGER | FK → `drivers.id`                                 |
| `team_id`          | INTEGER | FK → `teams.id` — historical fact, self-contained |
| `position`         | INTEGER | Nullable for non-classified drivers               |
| `position_display` | TEXT    | UI display value                                  |
| `grid`             | INTEGER |                                                   |
| `laps`             | INTEGER |                                                   |
| `status`           | TEXT    | e.g. `"Finished"`, `"DNF"`                        |
| `points`           | REAL    |                                                   |
| `finish_time`      | TEXT    |                                                   |
| `fastest_lap`      | TEXT    |                                                   |
| UNIQUE             |         | `(race_id, driver_id)`                            |

### Position Display Map

| Jolpica value | Display      | Meaning              |
| ------------- | ------------ | -------------------- |
| `"1"`–`"22"`  | `"1"`–`"22"` | Classified finishers |
| `"R"`         | `"RET"`      | Retired              |
| `"D"`         | `"DSQ"`      | Disqualified         |
| `"W"`         | `"WTD"`      | Withdrawn            |
| `"F"`         | `"DNQ"`      | Did not qualify      |
| `"N"`         | `"NC"`       | Not classified       |
| `"E"`         | `"EXC"`      | Excluded             |

### Stage 6 — Completion Notes

**New concepts introduced in Stage 6:**

- SQLite — file-based relational database, no server required
- Schema design — tables, columns, primary keys, foreign keys, unique constraints
- `sqlite3.Row` + `row_factory` — column-name access on query results
- Raw SQL — `SELECT`, `INSERT OR REPLACE`, `JOIN`, `LEFT JOIN`, `WHERE`, `ORDER BY`
- Junction table pattern — many-to-many relationship with additional attributes
- Upsert pattern — `INSERT OR REPLACE` with `UNIQUE` constraint
- Seeding script — one-time data bootstrap separate from application runtime
- Cold-start backfill pattern — detect and fill gaps on startup

**Flask comfort at Stage 6 close:** 4 / 5

---

## Stage 7 — Polish + Content Pass

### What Was Built

| Item                           | Files Changed                           | Notes                                                                                                                  |
| ------------------------------ | --------------------------------------- | ---------------------------------------------------------------------------------------------------------------------- |
| Sticky nav + scroll fade       | `base.html`, `shared.css`, `nav.js`     | Nav sticks to top, background fades to `rgba(26,26,26,0.8)` on scroll via `.scrolled` class                            |
| Active nav on detail pages     | `app.py`, `base.html`                   | `section="drivers"/"teams"` passed from detail routes                                                                  |
| Nav inline styles → shared.css | `base.html`, `static/css/shared.css`    | Nav mobile open state and scroll fade styles extracted from inline blocks                                              |
| Last race results on homepage  | `db.py`, `app.py`, `index.html`         | Podium (P1/P2/P3) + fastest lap card; `get_last_race_results()` added to `db.py`                                       |
| Driver detail race results     | `db.py`, `app.py`, `driver_detail.html` | Per-season results table; `get_driver_race_results(slug)` added to `db.py`                                             |
| Team detail race results       | `db.py`, `app.py`, `team_detail.html`   | Combined table — all drivers, all rounds; `get_team_race_results(slug)` added to `db.py`                               |
| Timezone toggle on calendar    | `app.py`, `calendar.html`               | Track Time / My Time pill toggle; both formatted via `Intl.DateTimeFormat(undefined, { timeZoneName: "shortOffset" })` |
| JSON cache removal             | `data/`                                 | `data/*.json` files deleted — SQLite confirmed as single source of truth                                               |

### Key Decisions Made During Stage 7

- Scroll fade uses `background-color` transition, not `opacity` — opacity dims nav links along with background
- `Intl.DateTimeFormat(undefined, ...)` with `undefined` locale respects user's system locale automatically
- `timeZoneName: "shortOffset"` chosen over `"short"` — produces consistent `UTC+N` format
- Track time IANA string passed from server to browser as `data-track` attribute
- JSON cache files deleted — SQLite confirmed as single source of truth

**Flask comfort at Stage 7 close:** 4.5 / 5

---

## Stage 8 — React Frontend

### Architecture

Stage 8 migrates the frontend to React. Flask becomes a pure JSON API. React (Vite + TypeScript) handles all UI rendering. The two projects are co-located in one repo with a clean boundary — Python backend at the root, React frontend in `client/`.

**Request/response flow (Stage 8+):**

```
Browser → navigates to /drivers (client-side, React Router)
            ↓
          React component mounts
            ↓
          useEffect fires → fetch("http://127.0.0.1:5000/api/drivers")
            ↓
          Flask api_drivers() route → db.py query → jsonify()
            ↓
          JSON response
            ↓
          React renders driver cards
            ↓
Browser ← UI update (no page reload)
```

### Flask API Routes

All routes converted from `render_template()` to `jsonify()`. Prefixed with `/api/`.

| Route                      | Function        | Returns                                                               |
| -------------------------- | --------------- | --------------------------------------------------------------------- |
| `/api/dashboard`           | `api_dashboard` | `top3_drivers`, `top3_teams`, `next_race`, `last_race`, `news`        |
| `/api/drivers`             | `drivers_list`  | `{ drivers: Driver[] }`                                               |
| `/api/teams`               | `teams_list`    | `{ teams: Team[] }`                                                   |
| `/api/standings`           | `standings`     | `{ driver_standings, constructor_standings }`                         |
| `/api/calendar`            | `calendar`      | `{ races: Race[] }` — each race includes `status` and `timezone`      |
| `/api/news`                | `api_news`      | `{ news: NewsItem[] }` — live RSS feed, top 4 most recent             |
| `/api/ticker`              | `api_ticker`    | `{ items: { text: string }[] }` — last race, breaking news, next race |
| `/api/drivers/<driver_id>` | `driver_detail` | `{ driver, race_results }`                                            |
| `/api/teams/<team_id>`     | `team_detail`   | `{ team, drivers, race_results }`                                     |
| `/api/refresh`             | `refresh`       | Triggers manual Jolpica fetch                                         |
| `/api/health`              | `health`        | `{ status: "ok" }` — used by Render health checks and React wake-up   |

**CORS:** `flask-cors` configured to read from `CORS_ORIGINS` env var. Defaults to `"*"` in development. Set to Vercel production URL in Render dashboard.

**`section` parameter removed:** Previously passed to Jinja2 for nav highlighting. React derives active nav state from `useLocation()` — Flask has no involvement.

**`time_local` renamed to `timezone`:** Field now clearly communicates it contains an IANA timezone string (e.g. `"Europe/London"`), not a pre-formatted local time. Browser uses it as the `timeZone` option in `Intl.DateTimeFormat`.

**Duplicate `Jeddah` key removed** from `CIRCUIT_TIMEZONES` dict.

### React Project Structure

```
client/
├── index.html
├── vite.config.ts
├── tsconfig.json
├── package.json
├── vercel.json           ← SPA rewrite rule — must live in client/ (Vercel root)
└── src/
    ├── main.tsx              ← React entry point — imports index.css, mounts App
    ├── App.tsx               ← BrowserRouter + Layout + all Routes
    ├── index.css             ← Tailwind v4 @import + @theme token definitions
    ├── api/
    │   └── index.ts          ← All fetch functions + TypeScript interfaces + BASE_URL
    ├── utils/
    │   └── formatDate.ts     ← Shared date formatting utility
    ├── components/
    │   ├── Nav.tsx           ← Sticky nav, active state via useLocation, hamburger toggle
    │   ├── Footer.tsx        ← Site footer with nav links and attribution
    │   ├── Layout.tsx        ← Wraps all pages — Nav + Ticker + main{children} + Footer
    │   ├── PageHeader.tsx    ← Reusable page title + subtitle component
    │   └── Ticker.tsx        ← News ticker with RAF animation and drag-resume
    └── pages/
        ├── Dashboard.tsx
        ├── Drivers.tsx
        ├── Teams.tsx
        ├── Standings.tsx
        ├── Calendar.tsx
        ├── DriverDetail.tsx
        └── TeamDetail.tsx
```

### TypeScript Interfaces

Defined in `client/src/api/index.ts`. All interfaces exported.

```ts
Driver         — slug, name, first_name, last_name, code, team_name, team_slug,
                 color, nationality, number, position, points, wins
TeamDriver     — slug, name, first_name, last_name, code, nationality, number
Team           — id, slug, name, color, nationality, car_name, principal,
                 standing_position, points, wins, drivers: TeamDriver[]
Race           — round, race_name, circuit_name, locality, country, date, time_utc,
                 timezone, status
NewsItem       — headline, category, link
PodiumEntry    — driver_name, finish_time, points, position, team_color, team_name
FastestLap     — driver_name, lap_time, team_color, team_name
LastRace       — race_name, round, season, podium: PodiumEntry[], fastest_lap: FastestLap
DriverRaceResult — round, race_name, grid, points, position_display
TeamRaceResult   — round, race_name, driver_name, grid, points, position_display

Response interfaces:
DashboardResponse  — top3_drivers, top3_teams, next_race, last_race, news
StandingsResponse  — driver_standings, constructor_standings
CalendarResponse   — races: Race[]
DriverDetailResponse — driver, race_results: DriverRaceResult[]
TeamDetailResponse   — team, drivers: TeamDriver[], race_results: TeamRaceResult[]
```

### Core React Patterns Established

**Data fetching pattern — used in every page component:**

```tsx
const [data, setData] = useState<T | null>(null);
const [loading, setLoading] = useState(true);
const [error, setError] = useState(false);

useEffect(() => {
  fetchX()
    .then(setData)
    .catch(() => setError(true))
    .finally(() => setLoading(false));
}, []);

if (loading) return <div>Loading...</div>;
if (error || !data) return <div>Failed to load.</div>;
// data is guaranteed non-null from here
```

**`useParams` for detail pages:**

```tsx
const { driverId } = useParams<{ driverId: string }>()

useEffect(() => {
  if (!driverId) return
  fetchDriver(driverId).then(setData)...
}, [driverId])
```

Dependency array contains `driverId` — not empty. Effect re-runs if URL param changes.

**Active nav state via `useLocation`:**

```tsx
const { pathname } = useLocation();
const isActive = to === "/" ? pathname === "/" : pathname.startsWith(to);
```

Replaces Flask's `request.endpoint` + `section` parameter pattern. Detail pages (`/drivers/charles-leclerc`) correctly highlight the parent nav item via `startsWith`.

**Tab toggle — `useState` replaces `data-active` attribute:**

```tsx
const [activeTab, setActiveTab] = useState<"drivers" | "constructors">(
  "drivers",
);
{
  activeTab === "drivers" && <DriversTable />;
}
```

**Inline styles for dynamic team colors — same pattern as Flask:**

```tsx
style={{ borderLeft: `4px solid ${driver.color}` }}
```

**Layout via `children` prop — replaces Jinja2 `{% block content %}`:**

```tsx
// Layout.tsx
export default function Layout({ children }: { children: ReactNode }) {
  return (
    <div className="min-h-screen flex flex-col bg-carbon-950">
      <Nav />
      <Ticker />
      <main className="flex-1">
        <div className="mx-auto max-w-7xl px-6 lg:px-8">{children}</div>
      </main>
      <Footer />
    </div>
  );
}
```

### Tailwind v4 Migration

Tailwind v4 handles custom tokens differently from v3. Tokens are defined in `index.css` using `@theme`, not in `tailwind.config.js`.

**`client/src/index.css`:**

```css
@import "tailwindcss";

@theme {
  --color-carbon-950: #0a0a0a;
  --color-carbon-900: #111111;
  --color-carbon-800: #1a1a1a;
  --color-carbon-700: #242424;
  --color-carbon-600: #2e2e2e;
  --color-silver-100: #f5f5f5;
  --color-silver-200: #e5e5e5;
  --color-silver-400: #a1a1aa;
  --color-silver-600: #52525b;
  --color-accent-white: #ffffff;
  --color-accent-amber: #f97316;
  --color-accent-bronze: #cd7f32;
  --color-team-red-bull: #3671c6;
  --color-team-ferrari: #e8002d;
  --color-team-mercedes: #27f4d2;
  --color-team-mclaren: #ff8000;
  --color-team-aston-martin: #229971;
  --color-team-alpine: #ff87bc;
  --color-team-williams: #64c4ff;
  --color-team-racing-bulls: #f5f5f5;
  --color-team-haas: #b6babd;
  --color-team-audi: #8c8c8c;
  --color-team-cadillac: #2a2a3e;
  --font-display: "Barlow Condensed", sans-serif;
  --font-body: "Inter", sans-serif;
}
```

**Vite plugin:** `@tailwindcss/vite` used instead of PostCSS plugin. Configured in `vite.config.ts`.

**`tailwind.config.js` deleted** — unused in v4. Tokens live in `index.css` exclusively.

### Dev Environment (Stage 8+)

```bash
# start.sh — run from project root
(cd client && npm run dev) &   # Vite on :5173
flask run                       # Flask API on :5000
```

Vite runs in a subshell so `cd client` does not affect the parent shell's working directory. Flask always runs from the project root where `app.py` lives.

Open `http://localhost:5173` in browser. React fetches from `http://127.0.0.1:5000/api/...`.

**Note:** `localhost` may resolve via IPv6 on some systems and be blocked. Use `127.0.0.1` for Flask API calls.

### Stage 8 — Completion Notes

**New concepts introduced in Stage 8:**

- Vite — build tool and dev server for React
- React components — TypeScript functions that return JSX
- Props — data passed from parent to child component
- `useState` — local mutable state
- `useEffect` — side effects after render; empty `[]` = run once on mount
- `useParams` — reads URL parameters from React Router
- `useLocation` — reads current pathname for active nav state
- `BrowserRouter`, `Routes`, `Route` — client-side routing
- `Link` — client-side navigation without page reload (replaces `url_for()`)
- TypeScript interfaces — typed contracts for API response shapes
- `children` prop — React's equivalent of Jinja2 `{% block content %}`
- Loading/error state pattern — three-guard structure on every page
- Code splitting concept — understood; not yet implemented (Stage 10 concern)
- SPA architecture — one HTML file, all routing in browser, server serves only JSON

**Key decisions made during Stage 8:**

- `client/` as sibling to Flask root — clean separation, two projects in one repo
- All fetch functions centralized in `api/index.ts` — base URL defined once
- `Record<string, unknown>` replaced with proper typed interfaces for all API responses
- `loading` state separate from data state — distinguishes "not yet fetched" from "fetched but empty"
- `error` state added — catches fetch failures and renders graceful error message
- Outer `<main>` tag removed from page components — `Layout.tsx` owns the `<main>` wrapper to avoid nested `<main>` (invalid HTML)
- `navLinks` array and `isActivePath` function defined outside `Nav` component — constants, not recreated on every render
- Mobile hamburger menu closes automatically on link click — `onClick={() => setIsMobileMenuOpen(false)}` on each mobile link
- Ticker deferred to Stage 9 polish — CSS animation + stateful drag-resume is a focused task; app is fully functional without it
- Root `package.json`, `tailwind.config.js`, `src/input.css` deleted — replaced by `client/` equivalents
- `templates/`, `static/js/`, `static/css/`, `static/dist/` deleted — Flask no longer serves HTML

**Polish backlog items identified during Stage 8:**

- `Status` type in `Calendar.tsx` not used to constrain lookup objects — currently `Record<string, string>`
- `TeamDriver` extends `Driver` pattern — `Driver` is essentially `TeamDriver` plus standings fields; could use interface extension
- `DriverRaceResult` / `TeamRaceResult` — could use `extends` pattern since `TeamRaceResult` is `DriverRaceResult` + `driver_name`

**React comfort at Stage 8 close:** 2.5 / 5

---

## Stage 9 — React UI Polish + Content Wiring

### Theme

Restore full visual fidelity from the Jinja version in React, wire up real news content, and build the Ticker component. No new backend architecture — depth and polish pass before deployment.

### Global Fixes

- Consistent page title pattern: large white all-caps heading + silver subheading on all pages
- Heading hierarchy: clear size separation between h1, h2, h3, and body text
- Nav wordmark: increase size (~2pt above nav link size)

### Page-by-Page Fixes

| Page          | Fix                                                                                                                                                                                                                            |
| ------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| Dashboard     | Restore full Hero (race name, round, city, country, circuit); add countdown timer; fix Last Race horizontal layout; fix Championship Snapshot points alignment + #1 left border; restore ⚡ on Fastest Lap; restructure Footer |
| Drivers       | Fix grid to 2-column grouped by team ordered by constructor standings; fix card layout (number left, name+team+nationality center, photo placeholder right); add subheading                                                    |
| Driver Detail | Restore banner (number + nationality); restore 4 info boxes (Points · Wins · Code · Nationality) + constructor bar; white larger driver name; revert "Position" → "Finish"; add podium highlight                               |
| Teams         | Heading white + larger; add subheading; increase card name font; remove points from cards                                                                                                                                      |
| Team Detail   | 4 info boxes (Points · Wins · Nationality · Principal) + 2 driver boxes spanning below; white driver numbers; podium highlight                                                                                                 |
| Standings     | Heading white + larger; add subheading; column headers larger than data; Position column grey; #1 left border accent only; remove nationality from constructors table                                                          |
| Calendar      | Near-complete rebuild: styled row layout, status badges, date + time formatting, GMT offset display, Track Time / My Time toggle, Next Race left border accent                                                                 |

### Podium Highlight Pattern

Applied on Finish column in Driver Detail and Team Detail race results tables.

- 1st → `text-blue-400`
- 2nd / 3rd → `text-accent-bronze` (`#cd7f32`)
- 4th+ → no highlight

### Ticker Component

- File: `client/src/components/Ticker.tsx`
- `requestAnimationFrame` animation loop — not CSS keyframes
- Drag-to-reposition with stateful resume from drag position (not restart)
- Wired into `Layout.tsx` — visible on all pages
- Content sourced from `/api/ticker`

### News Wiring

- Library: `feedparser` (added to `requirements.txt`)
- Sources: Autosport, Motorsport.com, The Race, RaceFans, BBC Sport F1 RSS feeds
- Logic: merge feeds, sort by published date, return top 4 most recent
- Storage: in-memory Python list (`NEWS`) owned by `fetcher/news.py`, refreshed on APScheduler interval
- Endpoints: `/api/news` (dashboard news section), `/api/ticker` (ticker content)
- News articles link to source — clickable in Dashboard news section, opens in new tab

### Date Formatting

- Shared utility: `client/src/utils/formatDate.ts`
- Format: "8 Mar 2026" (no leading zero on day)
- Applied on: Calendar, Driver Detail race results, Team Detail race results, Dashboard Hero

### New Tech

- `feedparser` — Python RSS feed parsing

### Intentionally Excluded

- No new backend architecture
- No database schema changes
- No deployment config (Stage 10)

### Stage 9 — Completion Notes

**What was built:**

| Item                                                                  | Files                                               |
| --------------------------------------------------------------------- | --------------------------------------------------- |
| Live news via RSS aggregation                                         | `fetcher/news.py`, `app.py`, `fetcher/scheduler.py` |
| `/api/news` and `/api/ticker` endpoints                               | `app.py`                                            |
| `formatDate` utility                                                  | `client/src/utils/formatDate.ts`                    |
| `PageHeader` component                                                | `client/src/components/PageHeader.tsx`              |
| Ticker component with drag-resume                                     | `client/src/components/Ticker.tsx`                  |
| Global layout container                                               | `client/src/components/Layout.tsx`                  |
| Dashboard — hero, countdown, last race, snapshot, news                | `client/src/pages/Dashboard.tsx`                    |
| Drivers — 2-col grid, 3-col card, photo placeholder                   | `client/src/pages/Drivers.tsx`                      |
| Driver Detail — banner, info boxes, constructor bar, podium highlight | `client/src/pages/DriverDetail.tsx`                 |
| Teams — card restructure                                              | `client/src/pages/Teams.tsx`                        |
| Team Detail — info boxes, driver boxes, podium highlight              | `client/src/pages/TeamDetail.tsx`                   |
| Standings — headers, position column, P1 accent                       | `client/src/pages/Standings.tsx`                    |
| Calendar — full row rebuild, time toggle, status badges               | `client/src/pages/Calendar.tsx`                     |
| Footer restructure                                                    | `client/src/components/Footer.tsx`                  |
| Circuit timezones extracted                                           | `fetcher/circuit_timezones.py`                      |

**Key decisions made during Stage 9:**

- RSS aggregation via `feedparser` — per-source label as category, in-memory store, no DB
- Ticker uses `requestAnimationFrame` not CSS `@keyframes` — enables drag-resume from position
- `NEWS` list owned by `fetcher/news.py` — updated in place via `clear()` + `extend()` to avoid circular imports
- `/api/ticker` assembles content server-side from existing in-memory data — zero additional API calls
- Podium highlight: 1st → `text-blue-400`, 2nd/3rd → `text-accent-bronze` (`#cd7f32`)
- Season year derived from `new Date().getFullYear()` in frontend — no hardcoded year
- `CIRCUIT_TIMEZONES` extracted to `fetcher/circuit_timezones.py`
- `BASE_URL` exported from `api/index.ts` — single source, imported by Ticker
- SSL certificate fix applied globally to macOS Python installation — not needed on Linux/Render
- Race interface field names corrected: `race_name` and `circuit_name` (not `name` and `circuit`)
- `accent-bronze` token added to `index.css` for podium 2nd/3rd highlight

**New tech introduced:**

- `feedparser` — Python RSS feed parsing

**React comfort at Stage 9 close:** 3 / 5

---

## Stage 10 — Deployment

### Architecture

Split deploy — Flask API and React frontend hosted independently, communicating over HTTP.

```
Browser
  ├── https://f1-decoded.vercel.app        → Vercel (React/Vite static build)
  └── https://f1-decoded-api.onrender.com  → Render (Flask + Gunicorn)
                                                   │
                                             SQLite (ephemeral disk)
                                             APScheduler (--workers 1)
                                             Jolpica API (outbound)
```

### Key Changes Made

**Flask (backend)**

| Change                            | File                | Why                                                               |
| --------------------------------- | ------------------- | ----------------------------------------------------------------- |
| `gunicorn` added                  | `requirements.txt`  | Render won't use Flask's dev server                               |
| Dynamic `PORT` binding            | `app.py`            | Render injects `PORT` — hardcoding 5000 breaks deployment         |
| `FLASK_DEBUG` env-driven          | `app.py`            | Debug mode must never reach production                            |
| `.flaskenv` untracked             | `.gitignore`        | Local-only config — not for production                            |
| `.flaskenv.example` committed     | `.flaskenv.example` | Documents required local env vars for new developers              |
| CORS reads `CORS_ORIGINS` env var | `app.py`            | Tighten from `*` to Vercel URL in production without code change  |
| `bootstrap_if_needed()`           | `app.py`            | Render's ephemeral disk — DB must be seeded on every fresh deploy |
| `/api/health` endpoint            | `app.py`            | Render health checks + React wake-up ping on cold start           |

**React (frontend)**

| Change                    | File                      | Why                                                                                 |
| ------------------------- | ------------------------- | ----------------------------------------------------------------------------------- |
| `VITE_API_URL` env var    | `client/src/api/index.ts` | `BASE_URL` baked at build time — must point to Render in production                 |
| `vercel.json` SPA rewrite | `client/vercel.json`      | Direct URL navigation returns 404 without it — must live in `client/` not repo root |

### Bootstrap Guard Logic

On every startup, `bootstrap_if_needed()` runs before the scheduler:

```
Check drivers table row count
  └── Count > 0 → DB already seeded → skip
  └── Count = 0 (or table missing) → create_tables() → seed() → fetch_all()
```

Blocking startup chosen over background thread — ensures every request gets real data, not empty responses.

### Gunicorn Start Command

```
gunicorn app:app --workers 1 --bind 0.0.0.0:$PORT
```

`--workers 1` is non-negotiable — multiple workers spawn multiple APScheduler instances, causing duplicate Jolpica fetches and concurrent SQLite writes.

### Environment Variables

**Render**

| Variable       | Value                           |
| -------------- | ------------------------------- |
| `FLASK_DEBUG`  | `0`                             |
| `CORS_ORIGINS` | `https://f1-decoded.vercel.app` |

**Vercel**

| Variable       | Value                                 |
| -------------- | ------------------------------------- |
| `VITE_API_URL` | `https://f1-decoded-api.onrender.com` |

### Render Cold Start Behaviour

Render free tier spins down after ~15 minutes of inactivity. First request after spin-down takes 30–60 seconds. The DB persists between cold starts on the same deployment — bootstrap guard only triggers on fresh deploys, not cold starts.

### Git Branching Strategy

- `main` — production branch, watched by Render and Vercel, auto-deploys on push
- `dev` — active development branch, all new work starts here
- Hotfixes blocking production may be applied directly to `main` and synced back to `dev`

### Stage 10 — Completion Notes

**New concepts introduced in Stage 10:**

- Gunicorn — production WSGI server; `gunicorn app:app` syntax; `--workers` flag
- WSGI — standard interface between Python web apps and HTTP servers
- `PORT` env var — cloud hosts inject port dynamically; apps must bind to it
- CORS in production — tighten from `*` to specific origin once frontend URL is known
- APScheduler + multi-worker risk — multiple workers = multiple schedulers; `--workers 1` is the guard
- Celery + Redis — the proper production solution for background jobs (understood, deferred)
- SQLite ephemeral disk — fresh deploy wipes the DB; startup bootstrap guard is the fix
- Blocking vs background seeding — blocking chosen for data consistency on first request
- `VITE_API_URL` — Vite env vars prefixed `VITE_` are baked into the JS bundle at build time, not runtime
- `vercel.json` SPA rewrite — required for direct URL navigation on Vercel; must live in Vercel root directory
- Split deploy architecture — two separate hosting services, one repo, communicate over HTTP
- `dev` / `main` branching strategy — `main` = production, `dev` = active work, merge when ready
- Render cold start — free tier spins down on inactivity; `/api/health` ping on React mount mitigates perceived latency
- Git author email — must match GitHub account for Vercel deployment verification

**Key decisions made during Stage 10:**

- Blocking startup seed guard chosen over background thread — data consistency on first request
- `--workers 1` constraint documented in README and SPEC — must not be changed without replacing APScheduler
- `.flaskenv` untracked — local config stays local; `.flaskenv.example` documents the pattern
- `vercel.json` placed in `client/` not repo root — Vercel root directory is `client/`, not repo root
- CORS tightened to Vercel URL after both services confirmed live

**React comfort at Stage 10 close:** 3 / 5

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

| Token           | Hex       | Usage                                                   |
| --------------- | --------- | ------------------------------------------------------- |
| `carbon.950`    | `#0a0a0a` | Page background                                         |
| `carbon.900`    | `#111111` | Card / surface background                               |
| `carbon.800`    | `#1a1a1a` | Elevated surface, nav background                        |
| `silver.100`    | `#f5f5f5` | Primary text                                            |
| `silver.400`    | `#a1a1aa` | Secondary / muted text                                  |
| `silver.600`    | `#52525b` | Borders, dividers                                       |
| `accent.white`  | `#ffffff` | Active states, emphasis, selected nav items             |
| `accent.amber`  | `#f97316` | CTAs, badges, featured content markers, live indicators |
| `accent.bronze` | `#cd7f32` | Podium 2nd/3rd place highlight in race results tables   |

#### Team Identity Tokens

Token names use hyphenated slugs matching `teams.slug` in the database. Defined in `client/src/index.css` under `@theme`. Used only for static Tailwind classes — dynamic team colors on cards use inline styles sourced from `teams.color`.

---

## Tailwind Setup (Stage 8+)

### Approach

- **Version:** Tailwind v4
- **Installation:** npm inside `client/`
- **Build:** Vite plugin (`@tailwindcss/vite`) — no separate watch process needed
- **Token definition:** `@theme` block in `client/src/index.css` — replaces `tailwind.config.js`

### Running

Tailwind compiles automatically as part of `npm run dev` via Vite. No separate terminal process needed.

---

## Folder Structure (current — Stage 10)

```
f1-decoded/
├── app.py                        ← Flask JSON API — all /api/* routes, scheduler init, bootstrap guard
├── db.py                         ← DB connection, create_tables(), all query functions
├── seed.py                       ← One-time bootstrap — seeds drivers, teams, driver_team_seasons
├── f1_data.py                    ← Seed-only data source — used by seed.py only, not runtime app
├── fetcher/
│   ├── __init__.py               ← Package marker
│   ├── jolpica.py                ← Jolpica API client — fetch, parse, write_to_db, backfill
│   ├── scheduler.py              ← APScheduler setup — fetch_all → backfill → fetch_news → scheduler.start
│   ├── news.py                   ← RSS aggregation — NEWS list + fetch_news()
│   └── circuit_timezones.py      ← IANA timezone map extracted from app.py
├── data/                         ← JSON debug fallback (gitignored except .gitkeep)
│   └── .gitkeep
├── static/                       ← Reserved for future static assets (favicon etc.)
├── client/                       ← React frontend (Vite + TypeScript)
│   ├── index.html
│   ├── vite.config.ts
│   ├── tsconfig.json
│   ├── package.json
│   ├── vercel.json               ← SPA rewrite rule — lives here because client/ is Vercel root
│   └── src/
│       ├── main.tsx
│       ├── App.tsx
│       ├── index.css             ← Tailwind v4 @import + @theme tokens
│       ├── api/
│       │   └── index.ts          ← TypeScript interfaces + all fetch functions + BASE_URL (VITE_API_URL)
│       ├── utils/
│       │   └── formatDate.ts     ← Shared date formatting utility
│       ├── components/
│       │   ├── Nav.tsx
│       │   ├── Footer.tsx
│       │   ├── Layout.tsx        ← Nav + Ticker + max-w-7xl container + Footer
│       │   ├── PageHeader.tsx    ← Reusable page title + subtitle
│       │   └── Ticker.tsx        ← RAF animation, drag-resume, /api/ticker content
│       └── pages/
│           ├── Dashboard.tsx
│           ├── Drivers.tsx
│           ├── Teams.tsx
│           ├── Standings.tsx
│           ├── Calendar.tsx
│           ├── DriverDetail.tsx
│           └── TeamDetail.tsx
├── f1.db                         ← SQLite database (gitignored)
├── requirements.txt
├── README.md                     ← Project documentation — added Stage 10
├── .flaskenv                     ← Local only — gitignored. Copy from .flaskenv.example
├── .flaskenv.example             ← Committed — documents required local env vars
├── start.sh                      ← Dev startup script — Flask + Vite in parallel
└── .venv/                        ← gitignored
```

---

## Open Decisions

| Decision                                  | Status                 | Notes                                                                                                                                                  |
| ----------------------------------------- | ---------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------ |
| Team colour palette                       | Resolved in Stage 2    | Team palette locked under `team.*` tokens                                                                                                              |
| News card image treatment                 | Resolved in Stage 2    | No images on news cards — headline + category tag only                                                                                                 |
| Mobile nav behaviour                      | Resolved in Stage 3    | `nav-open` class pattern (Flask era); `useState` toggle in React (Stage 8)                                                                             |
| Team → driver detail navigation           | Resolved in Stage 4    | Implemented via Flask routes, migrated to React Router in Stage 8                                                                                      |
| Calendar status derived dynamically       | Resolved in Stage 4    | Python derives status at runtime from `date.today()` — passed as `status` field in JSON                                                                |
| Date formatting on rendered pages         | Resolved in Stage 9    | `formatDate()` utility in `client/src/utils/formatDate.ts` — "8 Mar 2026" format, UTC-safe                                                             |
| Hardcoded ID mapping dicts                | Resolved in Stage 5    | `DRIVER_ID_MAP` and `CONSTRUCTOR_ID_MAP` in `fetcher/jolpica.py`                                                                                       |
| Driver/team master data source            | Resolved in Stage 6    | Migrated to SQLite — `f1_data.py` retained as seed-only                                                                                                |
| Team color in database                    | Resolved in Stage 6    | `color` column seeded in `teams` table via `seed.py`                                                                                                   |
| Active nav on detail pages                | Resolved in Stage 8    | `useLocation().pathname.startsWith(to)` in `Nav.tsx` — replaces Flask `section` parameter pattern                                                      |
| `section` parameter in API responses      | Resolved in Stage 8    | Removed — React derives nav state from URL, no Flask involvement needed                                                                                |
| `time_local` field naming                 | Resolved in Stage 8    | Renamed to `timezone` — clearly communicates IANA string content, not a formatted time value                                                           |
| Tailwind token definition location        | Resolved in Stage 8    | Migrated from `tailwind.config.js` to `@theme` block in `index.css` for Tailwind v4 compatibility                                                      |
| `%-d` date format flag                    | Resolved in Stage 9    | Replaced with Python `datetime` formatting — Linux-safe                                                                                                |
| Ticker drag-from-position resume          | Resolved in Stage 9    | `requestAnimationFrame` + `useRef` — drag resumes from position, no restart                                                                            |
| Ticker content wiring                     | Resolved in Stage 9    | `/api/ticker` endpoint — last race result, breaking news, next race snapshot                                                                           |
| CIRCUIT_TIMEZONES location                | Resolved in Stage 9    | Extracted from `app.py` to `fetcher/circuit_timezones.py`                                                                                              |
| CORS origin                               | Resolved in Stage 10   | Reads from `CORS_ORIGINS` env var — `*` locally, Vercel URL in Render dashboard                                                                        |
| PORT binding                              | Resolved in Stage 10   | `os.environ.get("PORT", 5000)` — dynamic in production, fallback to 5000 locally                                                                       |
| FLASK_DEBUG in production                 | Resolved in Stage 10   | `.flaskenv` untracked; `FLASK_DEBUG=0` set in Render dashboard                                                                                         |
| SQLite on ephemeral disk                  | Resolved in Stage 10   | `bootstrap_if_needed()` in `app.py` — blocking startup seed + fetch on empty DB                                                                        |
| APScheduler multi-worker risk             | Resolved in Stage 10   | `--workers 1` in Gunicorn start command — documented in README and SPEC                                                                                |
| `VITE_API_URL`                            | Resolved in Stage 10   | Baked into React build at Vite compile time — set in Vercel dashboard                                                                                  |
| `vercel.json` location                    | Resolved in Stage 10   | Must live in `client/` — that is the Vercel root directory, not the repo root                                                                          |
| `schedule.timezone` column                | Deferred post-Stage 10 | Add IANA timezone string as a DB column to replace `CIRCUIT_TIMEZONES` lookup dict                                                                     |
| Algorithmic slug derivation               | Deferred post-Stage 10 | Replace hardcoded `DRIVER_ID_MAP` / `CONSTRUCTOR_ID_MAP` with DB-backed change detection on ingestion                                                  |
| Seed data automation                      | Deferred post-Stage 10 | Replace `f1_data.py` + `seed.py` with programmatic bootstrap                                                                                           |
| Pre-season ordering by previous standings | Deferred post-Stage 10 | Before any current-season results exist, order by previous season's final standings                                                                    |
| Smart race-aware scheduler                | Deferred post-Stage 10 | Replace hourly APScheduler interval with race-calendar-aware scheduler                                                                                 |
| Sprint race results                       | Deferred post-Stage 10 | Six rounds per season have sprint races — requires schema additions and separate Jolpica endpoints                                                     |
| Mid-season change admin tooling           | Deferred post-Stage 10 | Simple admin route or script to update `driver_team_seasons` when real mid-season changes occur                                                        |
| Celery + Redis for background jobs        | Deferred post-Stage 10 | Replace APScheduler with Celery + Redis when scaling beyond single worker — proper separation of web server and task queue                             |
| Admin console                             | Deferred post-Stage 10 | Protect `/api/refresh` behind auth; add scheduler status visibility; consider Flask-Admin or custom Blueprint under `/admin/` prefix                   |
| Interface extension polish                | Backlog                | `TeamDriver extends Driver`, `TeamRaceResult extends DriverRaceResult` — cleaner but not blocking                                                      |
| `Status` type constraint in Calendar.tsx  | Backlog                | Lookup objects currently `Record<string, string>` — could be constrained to `Record<Status, string>`                                                   |
| My Dashboard / user accounts nav item     | Backlog                | Public-only site — no user accounts in current roadmap. Revisit as v2 in Stage 11 backlog.                                                             |
| User accounts + personalization           | Backlog — Stage 11     | Deferred from original plan. If pursued: register/login/logout, hashed passwords, session management, favourite drivers/teams, personalised dashboard. |

---

_Last updated: Stage 10 complete — 28 March 2026_
