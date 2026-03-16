# F1 Decoded — Project Spec

> Living developer reference. Updated as decisions are made.
> Not a task list — that lives in the Phase tracker.
> This is the _what_ and _why_ behind every design decision.

---

## Project Overview

**Name:** F1 Decoded
**Type:** Personalised Formula 1 fan dashboard
**Vision:** A full-stack web app where users follow favourite drivers and teams, tracking championship standings, race results, upcoming race previews, and F1 news — with a distinct visual identity built from the ground up.

---

## Stage Progress

| Stage | Theme                    | Status      |
| ----- | ------------------------ | ----------- |
| 1     | Visual Shell             | ✅ Complete |
| 2     | Hardcoded Content        | ✅ Complete |
| 3     | JavaScript Interactivity | ✅ Complete |
| 4     | Flask Templating         | ✅ Complete |
| 5     | Real Data Layer          | ✅ Complete |
| 6     | Database Integration     | To Do       |
| 7     | User Accounts            | To Do       |
| 8     | Personalization          | To Do       |
| 9     | React Frontend           | To Do       |
| 10    | Deployment + Polish      | To Do       |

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
- No My Dashboard / user account nav item yet (added in Stage 7)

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

**Drag-to-scroll** (desktop and touch) deferred to Stage 9. The CSS animation + JS transform interaction requires stateful component architecture to implement cleanly. React is the right layer for this.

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
- Ticker drag-from-position deferred to Stage 9 React rebuild
- Sticky nav flagged for Stage 10 polish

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

| Route                  | Function        | Template             | Data passed                                       |
| ---------------------- | --------------- | -------------------- | ------------------------------------------------- |
| `/`                    | `index`         | `index.html`         | `next_race`, `top3_drivers`, `top3_teams`, `news` |
| `/drivers`             | `drivers_list`  | `drivers.html`       | `drivers` (all 22, enriched)                      |
| `/teams`               | `teams_list`    | `teams.html`         | `teams` (all 11)                                  |
| `/standings`           | `standings`     | `standings.html`     | `driver_standings`, `team_standings`              |
| `/calendar`            | `calendar`      | `calendar.html`      | `races` (with status)                             |
| `/drivers/<driver_id>` | `driver_detail` | `driver_detail.html` | `driver` (enriched)                               |
| `/teams/<team_id>`     | `team_detail`   | `team_detail.html`   | `team`, `drivers`                                 |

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

**Driver dict shape:**

```python
{
    "id": "charles-leclerc",      # URL slug
    "name": "Charles Leclerc",
    "team": "Ferrari",
    "team_id": "ferrari",         # matches team slug
    "nationality": "Monégasque",
    "number": 16,
    "points": 87,
    "wins": 0,
}
```

**Team dict shape:**

```python
{
    "id": "ferrari",
    "name": "Ferrari",
    "nationality": "Italian",
    "car_name": "SF-26",
    "principal": "Fred Vasseur",
    "color": "#E8002D",           # hex — used for inline styles
    "driver_ids": ["charles-leclerc", "lewis-hamilton"],
    "points": 148,
    "wins": 0,
}
```

**Race dict shape:**

```python
{
    "round": 1,
    "name": "Australian Grand Prix",
    "circuit": "Albert Park Circuit",
    "city": "Melbourne",          # added in Stage 4 — countries with multiple races
    "country": "Australia",
    "date": date(2026, 3, 8),
    # "status" not stored — derived at runtime in calendar route
}
```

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

`base.html` uses `request.endpoint` to apply active styling to the current nav link. Detail pages (`driver_detail`, `team_detail`) have no matching nav item — all links render inactive. Correct behaviour.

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

### Cache Data Shapes

**`driver_standings.json` — list of:**

```json
{
  "position": 1,
  "driver_id": "george-russell",
  "code": "RUS",
  "first_name": "George",
  "last_name": "Russell",
  "nationality": "British",
  "team_id": "mercedes",
  "points": 33.0,
  "wins": 1
}
```

_Note: `position` is `null` for non-classified drivers (positionText = "-")._

**`constructor_standings.json` — list of:**

```json
{
  "position": 1,
  "team_id": "mercedes",
  "name": "Mercedes",
  "nationality": "German",
  "points": 55.0,
  "wins": 1
}
```

**`schedule.json` — list of:**

```json
{
  "round": 1,
  "race_name": "Australian Grand Prix",
  "circuit_name": "Albert Park Grand Prix Circuit",
  "locality": "Melbourne",
  "country": "Australia",
  "date": "2026-03-08",
  "time_utc": "04:00:00Z"
}
```

**`last_race_results.json`:**

```json
{
  "round": 1,
  "race_name": "Australian Grand Prix",
  "date": "2026-03-08",
  "results": [
    {
      "position": 1,
      "driver_id": "george-russell",
      "code": "RUS",
      "first_name": "George",
      "last_name": "Russell",
      "team_id": "mercedes",
      "grid": 1,
      "laps": 58,
      "status": "Finished",
      "points": 25.0,
      "race_time": "1:23:06.801",
      "fastest_lap": "1:22.670"
    }
  ]
}
```

### ID Normalization

Jolpica driver and constructor IDs differ from F1 Decoded slugs. Normalized at fetch time via mapping dicts in `fetcher/jolpica.py`. Cache files always use F1 Decoded slugs. Flask never sees Jolpica's ID format.

**Key mapping differences discovered against live API:**

- Jolpica uses `arvid_lindblad` (not `lindblad`) — multi-word name gets full `firstname_lastname` treatment
- Jolpica uses `rb` (not `racing_bulls`) for Racing Bulls constructor ID
- Non-classified drivers have no `position` key — `positionText` used instead, `"-"` mapped to `null`

**Stage 6 plan:** Replace hardcoded maps with DB-backed change detection on ingestion. Fetcher detects new driver/constructor IDs, derives slug algorithmically, writes to mapping table. Hardcoded maps deprecated.

### Hybrid Data Architecture (Stage 5 only)

Stage 5 uses a hybrid approach — live data from cache, static master data from `f1_data.py`:

| Data                                     | Source                             |
| ---------------------------------------- | ---------------------------------- |
| Driver/constructor standings             | Jolpica cache                      |
| Race schedule                            | Jolpica cache                      |
| Last race results                        | Jolpica cache                      |
| Driver master data (cards, detail pages) | `f1_data.py`                       |
| Team master data (cards, detail pages)   | `f1_data.py`                       |
| Team color lookup for cache drivers      | `f1_data.py` via `enrich_driver()` |

`enrich_driver()` bridges the two sources — cache driver dicts have `team_id` but no `color` or `team` display name. The function looks up the full team from `f1_data.py` and injects both fields. This is a **temporary bridge pattern** — deprecated in Stage 6 when database joins replace it.

**Stage 6 deprecation path:**

```
Stage 5  → f1_data.py + Jolpica cache (hybrid)
Stage 6  → SQLite replaces f1_data.py entirely
Stage 6  → enrich_driver() removed — DB query returns complete data
Stage 6  → f1_data.py deleted
```

Team color migrated to `teams` table in SQLite during Stage 6 migration, seeded once manually.

### Scheduler

APScheduler runs `fetch_all()` as a background job:

- Fires immediately on startup via `next_run_time=datetime.now()`
- Repeats every 60 minutes
- `WERKZEUG_RUN_MAIN in ("1", "true")` check prevents double-start in Werkzeug debug mode — newer Werkzeug versions return `"true"`, older return `"1"`

### Routes Updated in Stage 5

| Route        | Change                                                                             |
| ------------ | ---------------------------------------------------------------------------------- |
| `/`          | Standings + schedule from cache; color/name via `enrich_driver()` and `get_team()` |
| `/standings` | Full standings from cache; `enrich_driver()` for color + team name                 |
| `/calendar`  | Schedule from cache; date comparison uses ISO string comparison                    |
| `/refresh`   | New — manually triggers `fetch_all()`, returns 200 or 500                          |

### Jinja2 Date Filter

Registered in `app.py` as `format_date`. Converts `"YYYY-MM-DD"` strings to `"D Mon YYYY"` format (e.g. `8 Mar 2026`). Used in `calendar.html` and `index.html`. Handles `None` and malformed strings gracefully.

```python
@app.template_filter('format_date')
def format_date_filter(date_str):
    from datetime import datetime
    try:
        return datetime.strptime(date_str, "%Y-%m-%d").strftime("%-d %b %Y")
    except (ValueError, TypeError):
        return date_str or ""
```

_Note: `%-d` (strip leading zero) is Mac/Linux only — revisit for Stage 10 deployment._

### Stage 5 — Completion Notes

**New concepts introduced in Stage 5:**

- `requests` library — HTTP calls, `raise_for_status()` pattern
- JSON file I/O — `json.dump()` with `ensure_ascii=False`, `json.load()`
- `os.path` — portable path construction with `__file__` and `os.path.abspath()`
- APScheduler — background thread scheduling alongside Flask
- `if __name__ == "__main__"` pattern
- `.flaskenv` vs `.env` distinction — `.flaskenv` committed, `.env` gitignored
- Werkzeug dual-process model in debug mode and the `WERKZEUG_RUN_MAIN` guard
- UTC as storage format — display timezone conversion is a separate, deferred concern
- Cache-aside pattern — fetch once, serve many, refresh on schedule
- `raise_for_status()` — explicit HTTP error detection before parsing response

**Key decisions made during Stage 5:**

- Jolpica chosen over Ergast (shut down end of 2024) — drop-in compatible successor
- `positionText` used instead of `position` — `position` key absent for non-classified drivers
- `data/` gitignored with `!data/.gitkeep` negation — tracks folder without committing generated files
- `ensure_ascii=False` on all `json.dump()` calls — preserves Unicode characters (Hülkenberg, Pérez)
- `DATA_DIR` uses `os.path.abspath()` — resolves `..` for clean path output in terminal
- Skip logic in `fetch_all()` — never overwrites existing cache with empty/failed fetch result
- `enrich_driver_with_color()` renamed to `enrich_driver()` — now injects both `color` and `team` display name
- Sort helpers skipped — Jolpica returns standings pre-sorted by position; sort logic became redundant
- UTC stored in cache, timezone conversion deferred to Stage 10 (browser `Intl.DateTimeFormat`)
- `.flaskenv` committed to repo for consistent dev environment across contributors
- `flask --debug run` / `.flaskenv` with `FLASK_DEBUG=1` — auto-restart on file changes

**Flask comfort at Stage 5 close:** 3.5 / 5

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

_Rationale: Keeps the motorsport energy in structural elements while respecting the identity of named entities._

### Colour Tokens

Two separate colour namespaces — site UI accent and team identity colours — to prevent visual collision.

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

**Why not red as accent:** Ferrari's brand colour is `#e10600`. Using red as the site accent would visually collide with Ferrari team cards when team colours are introduced in Stage 2. Accent colour is deliberately neutral to let team identity colours stand out.

#### Team Identity Tokens

Token names use hyphenated slugs to match `f1_data.py` team IDs (and Jolpica normalized slugs). Defined in `tailwind.config.js` under `team.*` namespace. Used only for static Tailwind classes — dynamic team colors on cards use inline styles.

---

## Tailwind Setup

### Approach

- **Installation:** npm (not CDN)
- **Rationale:** CDN cannot access `tailwind.config.js` — custom tokens require a proper npm install and build step.

### tailwind.config.js (current — Stage 4, unchanged in Stage 5)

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

## Folder Structure (current — Stage 5)

```
f1-decoded/
├── app.py                        ← Flask application — all routes, scheduler init, date filter
├── f1_data.py                    ← Master data — DRIVERS, TEAMS, RACES, NEWS + helpers (deprecated Stage 6)
├── f1_cache.py                   ← Cache reader — reads JSON files from data/
├── fetcher/
│   ├── __init__.py               ← Package marker
│   ├── jolpica.py                ← Jolpica API client — fetch functions, ID maps, fetch_all()
│   └── scheduler.py              ← APScheduler setup — background fetch job
├── data/                         ← Generated JSON cache (gitignored except .gitkeep)
│   ├── .gitkeep
│   ├── driver_standings.json
│   ├── constructor_standings.json
│   ├── schedule.json
│   ├── last_race_results.json
│   └── last_updated.json
├── templates/
│   ├── base.html
│   ├── index.html
│   ├── drivers.html
│   ├── teams.html
│   ├── standings.html
│   ├── calendar.html
│   ├── driver_detail.html
│   └── team_detail.html
├── static/
│   ├── css/
│   │   └── ticker.css
│   ├── js/
│   │   ├── nav.js
│   │   ├── ticker.js
│   │   ├── standings.js
│   │   └── calendar.js
│   └── dist/
│       └── output.css            ← Compiled Tailwind output
├── src/
│   └── input.css                 ← Tailwind source directives
├── tailwind.config.js
├── package.json
├── requirements.txt
├── .flaskenv                     ← FLASK_DEBUG=1 — committed to repo
└── .venv/                        ← gitignored
```

---

## Open Decisions

| Decision                                  | Status               | Notes                                                                                                             |
| ----------------------------------------- | -------------------- | ----------------------------------------------------------------------------------------------------------------- |
| Team colour palette                       | Resolved in Stage 2  | Team palette locked under `team.*` tokens                                                                         |
| News card image treatment                 | Resolved in Stage 2  | No images on news cards — headline + category tag only                                                            |
| Mobile nav behaviour                      | Resolved in Stage 3  | `nav-open` class pattern, shared `js/nav.js`                                                                      |
| Team → driver detail navigation           | Resolved in Stage 4  | Implemented via Flask routes `/drivers/<driver_id>` and `/teams/<team_id>`                                        |
| Calendar status derived dynamically       | Resolved in Stage 4  | Python derives status at runtime from `date.today()` — no hardcoding                                              |
| Date formatting on rendered pages         | Resolved in Stage 5  | `format_date` Jinja2 filter registered in `app.py` — converts `YYYY-MM-DD` strings to `D Mon YYYY`                |
| Sorting helper functions                  | Resolved in Stage 5  | Jolpica returns standings pre-sorted — sort helpers made redundant, skipped                                       |
| Hardcoded ID mapping dicts                | Resolved in Stage 5  | `DRIVER_ID_MAP` and `CONSTRUCTOR_ID_MAP` in `fetcher/jolpica.py` — replaced by DB change detection in Stage 6     |
| Driver/team master data source            | Resolved in Stage 5  | Stays in `f1_data.py` for Stage 5 — migrated to SQLite in Stage 6, `f1_data.py` deleted at Stage 6 close          |
| `enrich_driver()` bridge pattern          | Resolved in Stage 5  | Temporary — deprecated in Stage 6 when DB joins return complete driver + team data in one query                   |
| Team color in database                    | Deferred to Stage 6  | Seed `color` column in `teams` table during Stage 6 migration — one-time manual step                              |
| Algorithmic slug derivation               | Deferred to Stage 6  | Replace hardcoded maps with DB-backed change detection — fetcher derives slug on new driver/constructor ingestion |
| My Dashboard nav item                     | Deferred to Stage 7  | Added when user accounts are introduced                                                                           |
| Active nav on detail pages                | Deferred to Stage 10 | `driver_detail` and `team_detail` endpoints have no nav match — polish item                                       |
| Nav inline style block in base.html       | Deferred to Stage 10 | Move to `static/css/shared.css` during polish pass                                                                |
| Ticker drag-from-position resume          | Deferred to Stage 9  | CSS animation + JS transform conflict — cleaner in React stateful component                                       |
| Sticky nav                                | Deferred to Stage 10 | Polish item — `position: sticky` + z-index management with mobile menu                                            |
| Timezone-aware race time display          | Deferred to Stage 10 | Store UTC in cache, convert in browser using `Intl.DateTimeFormat` — no server-side conversion needed             |
| `%-d` date format flag                    | Deferred to Stage 10 | Mac/Linux only — revisit for production deployment environment                                                    |
| Nav inline `<style>` block in `base.html` | Deferred to Stage 10 | Move to `static/css/shared.css` during polish pass                                                                |

---

_Last updated: Stage 5 complete — March 2026_
