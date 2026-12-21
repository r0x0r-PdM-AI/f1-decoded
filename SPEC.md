# F1 Decoded — Project Spec

> Living developer reference. Updated as decisions are made.
> Architecture, decisions, and active work only.
> Implementation details live in README.md.

---

## Project Overview

**Name:** F1 Decoded
**Type:** Public Formula 1 fan dashboard
**Vision:** A public Formula 1 fan dashboard tracking championship standings, race results, upcoming race previews, and F1 news — with a distinct visual identity. No user accounts or personalization in current roadmap. User accounts backlogged as v2.

**Live URLs:**

- React frontend: https://f1-decoded.vercel.app
- Flask API: https://f1-decoded-api.onrender.com

---

## Stage Status

| Stage | Theme                            | Status      |
| ----- | -------------------------------- | ----------- |
| 1     | Visual Shell                     | ✅ Complete |
| 2     | Hardcoded Content                | ✅ Complete |
| 3     | JavaScript Interactivity         | ✅ Complete |
| 4     | Flask Templating                 | ✅ Complete |
| 5     | Real Data Layer                  | ✅ Complete |
| 6     | Database Integration             | ✅ Complete |
| 7     | Polish + Content Pass            | ✅ Complete |
| 8     | React Frontend                   | ✅ Complete |
| 9     | React UI Polish + Content Wiring | ✅ Complete |
| 10    | Deployment                       | ✅ Complete |
| 11    | User Accounts + Personalization  | 📋 Backlog  |

---

## Tech Stack

| Layer       | Technology                                       |
| ----------- | ------------------------------------------------ |
| Backend     | Python 3, Flask, SQLite, APScheduler, feedparser |
| Frontend    | React, Vite, TypeScript, Tailwind v4             |
| Deployment  | Render (Flask), Vercel (React)                   |
| Data source | Jolpica API (Ergast successor)                   |
| Dev tools   | VS Code, GitHub Copilot, start.sh                |

---

## Architecture

### Overview

- Flask is a **pure JSON API** — no Jinja2 templates, no HTML rendering
- React SPA handles all UI rendering via React Router
- SQLite is the **single source of truth** — seeded on startup via `bootstrap_if_needed()`
- APScheduler runs on a **single Gunicorn worker** to avoid double-scheduling
- Co-located repo: Python backend at root, React frontend in `client/`

### Request/Response Flow

```
Browser → React Router (client-side navigation)
  → useEffect fires → fetch("/api/...")
  → Flask route → db.py query → jsonify()
  → JSON response → React renders UI
```

### Flask API Routes

| Route                      | Returns                                                        |
| -------------------------- | -------------------------------------------------------------- |
| `/api/dashboard`           | `top3_drivers`, `top3_teams`, `next_race`, `last_race`, `news` |
| `/api/drivers`             | `{ drivers: Driver[] }`                                        |
| `/api/teams`               | `{ teams: Team[] }`                                            |
| `/api/standings`           | `{ driver_standings, constructor_standings }`                  |
| `/api/calendar`            | `{ races: Race[] }` — includes `status` and `timezone`         |
| `/api/news`                | `{ news: NewsItem[] }` — live RSS, top 4 most recent           |
| `/api/ticker`              | `{ items: { text: string }[] }`                                |
| `/api/drivers/<driver_id>` | `{ driver, race_results }`                                     |
| `/api/teams/<team_id>`     | `{ team, drivers, race_results }`                              |
| `/api/refresh`             | Triggers manual Jolpica fetch                                  |
| `/api/health`              | `{ status: "ok" }` — Render health checks + React wake-up      |

### Database Schema

**`drivers`**
| Column | Type | Notes |
|---------------|---------|---------------------------------|
| `id` | INTEGER | PRIMARY KEY AUTOINCREMENT |
| `slug` | TEXT | UNIQUE — e.g. `max_verstappen` |
| `first_name` | TEXT | |
| `last_name` | TEXT | |
| `code` | TEXT | e.g. `VER` |
| `number` | INTEGER | |
| `nationality` | TEXT | |

**`teams`**
| Column | Type | Notes |
|---------------|---------|---------------------------------|
| `id` | INTEGER | PRIMARY KEY AUTOINCREMENT |
| `slug` | TEXT | UNIQUE — e.g. `red-bull` |
| `name` | TEXT | |
| `color` | TEXT | Hex string |
| `nationality` | TEXT | |
| `car_name` | TEXT | |
| `principal` | TEXT | |

**`driver_team_seasons`** — junction table
| Column | Type | Notes |
|--------------|---------|--------------------------------------|
| `driver_id` | INTEGER | FK → `drivers.id` |
| `team_id` | INTEGER | FK → `teams.id` |
| `season` | INTEGER | |
| `round_from` | INTEGER | DEFAULT 1 |
| `round_to` | INTEGER | NULL = active through season end |

**`driver_standings`**
| Column | Type | Notes |
|-------------|---------|---------------------------|
| `id` | INTEGER | PRIMARY KEY AUTOINCREMENT |
| `season` | INTEGER | |
| `driver_id` | INTEGER | FK → `drivers.id` |
| `position` | INTEGER | Nullable |
| `points` | REAL | DEFAULT 0 |
| `wins` | INTEGER | DEFAULT 0 |
| UNIQUE | | `(season, driver_id)` |

**`constructor_standings`**
| Column | Type | Notes |
|------------|---------|---------------------------|
| `id` | INTEGER | PRIMARY KEY AUTOINCREMENT |
| `season` | INTEGER | |
| `team_id` | INTEGER | FK → `teams.id` |
| `position` | INTEGER | Nullable |
| `points` | REAL | DEFAULT 0 |
| `wins` | INTEGER | DEFAULT 0 |
| UNIQUE | | `(season, team_id)` |

**`schedule`**
| Column | Type | Notes |
|----------------|---------|---------------------------|
| `id` | INTEGER | PRIMARY KEY AUTOINCREMENT |
| `season` | INTEGER | |
| `round` | INTEGER | |
| `race_name` | TEXT | |
| `circuit_name` | TEXT | |
| `locality` | TEXT | |
| `country` | TEXT | |
| `date` | TEXT | ISO `YYYY-MM-DD` |
| `time_utc` | TEXT | e.g. `04:00:00Z` |
| UNIQUE | | `(season, round)` |

**`races`**
| Column | Type | Notes |
|-------------------------|---------|---------------------------|
| `id` | INTEGER | PRIMARY KEY AUTOINCREMENT |
| `season` | INTEGER | |
| `round` | INTEGER | |
| `fastest_lap_driver_id` | INTEGER | FK → `drivers.id` |
| UNIQUE | | `(season, round)` |

**`race_results`**
| Column | Type | Notes |
|--------------------|---------|----------------------------------------|
| `id` | INTEGER | PRIMARY KEY AUTOINCREMENT |
| `race_id` | INTEGER | FK → `races.id` |
| `driver_id` | INTEGER | FK → `drivers.id` |
| `team_id` | INTEGER | FK → `teams.id` — historical fact |
| `position` | INTEGER | Nullable for non-classified |
| `position_display` | TEXT | UI display — e.g. `"RET"`, `"DSQ"` |
| `grid` | INTEGER | |
| `laps` | INTEGER | |
| `status` | TEXT | e.g. `"Finished"`, `"DNF"` |
| `points` | REAL | |
| `finish_time` | TEXT | |
| `fastest_lap` | TEXT | |
| UNIQUE | | `(race_id, driver_id)` |

**Position Display Map**
| Jolpica value | Display | Meaning |
|---------------|--------------|----------------------|
| `"1"`–`"22"` | `"1"`–`"22"` | Classified finishers |
| `"R"` | `"RET"` | Retired |
| `"D"` | `"DSQ"` | Disqualified |
| `"W"` | `"WTD"` | Withdrawn |
| `"F"` | `"DNQ"` | Did not qualify |
| `"N"` | `"NC"` | Not classified |
| `"E"` | `"EXC"` | Excluded |

---

## TypeScript Interfaces

Defined in `client/src/api/index.ts`. All exported.

```ts
Driver           — slug, name, first_name, last_name, code, team_name, team_slug,
                   color, nationality, number, position, points, wins
TeamDriver       — slug, name, first_name, last_name, code, nationality, number
Team             — id, slug, name, color, nationality, car_name, principal,
                   standing_position, points, wins, drivers: TeamDriver[]
Race             — round, race_name, circuit_name, locality, country, date,
                   time_utc, timezone, status
NewsItem         — headline, category, link
PodiumEntry      — driver_name, finish_time, points, position, team_color, team_name
FastestLap       — driver_name, lap_time, team_color, team_name
LastRace         — race_name, round, season, podium: PodiumEntry[], fastest_lap: FastestLap
DriverRaceResult — round, race_name, grid, points, position_display
TeamRaceResult   — round, race_name, driver_name, grid, points, position_display

Response interfaces:
DashboardResponse    — top3_drivers, top3_teams, next_race, last_race, news
StandingsResponse    — driver_standings, constructor_standings
CalendarResponse     — races: Race[]
DriverDetailResponse — driver, race_results: DriverRaceResult[]
TeamDetailResponse   — team, drivers: TeamDriver[], race_results: TeamRaceResult[]
```

---

## Design Tokens

Defined in `client/src/index.css` inside `@theme {}` block (Tailwind v4).

```css
/* Carbon (backgrounds) */
--color-carbon-950: #0a0a0a;
--color-carbon-900: #111111;
--color-carbon-800: #1a1a1a;
--color-carbon-700: #242424;
--color-carbon-600: #2e2e2e;

/* Silver (text) */
--color-silver-100: #f5f5f5;
--color-silver-200: #e5e5e5;
--color-silver-400: #a1a1aa;
--color-silver-600: #52525b;

/* Accents */
--color-accent-white: #ffffff;
--color-accent-amber: #f97316;
--color-accent-bronze: #cd7f32;

/* Team colours */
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

/* Fonts */
--font-display: "Barlow Condensed", sans-serif;
--font-body: "Inter", sans-serif;
```

---

## Key Architectural Decisions

| Decision                  | Resolution                                                            |
| ------------------------- | --------------------------------------------------------------------- |
| Tailwind token location   | `@theme` block in `index.css` — not `tailwind.config.js` (v4)         |
| Active nav state          | `useLocation().pathname.startsWith(to)` in `Nav.tsx`                  |
| CORS origin               | Reads from `CORS_ORIGINS` env var — `*` locally, Vercel URL in Render |
| SQLite on ephemeral disk  | `bootstrap_if_needed()` in `app.py` — blocking seed on empty DB       |
| APScheduler multi-worker  | `--workers 1` Gunicorn flag — single worker prevents double-run       |
| `VITE_API_URL`            | Build-time env var baked into React bundle via Vercel dashboard       |
| `vercel.json` location    | Lives in `client/` — Vercel root directory, not repo root             |
| `section` param removed   | React derives nav state from URL — Flask has no involvement           |
| `time_local` → `timezone` | Renamed to clearly communicate IANA string content                    |
| JSON cache removed        | SQLite is sole source of truth — `data/*.json` deleted                |
| `BASE_URL`                | Exported from `api/index.ts` — single source imported by Ticker       |
| Podium colors             | `text-blue-400` for 1st, `accent-bronze` (#cd7f32) for 2nd/3rd        |

### Jolpica API Quirks

- Driver slug: uses `arvid_lindblad` not `lindblad`
- Team slug: uses `rb` not `racing_bulls` for Racing Bulls
- Non-classified drivers: `position` key omitted — use `positionText`, map `"-"` → None
- Hardcoded maps: `DRIVER_ID_MAP` and `CONSTRUCTOR_ID_MAP` in `fetcher/jolpica.py`

---

## File Structure

```
f1-decoded/
├── app.py                        ← Flask app — routes, CORS, bootstrap guard
├── db.py                         ← All DB queries
├── seed.py                       ← One-time data bootstrap
├── f1_data.py                    ← Seed-only data source
├── fetcher/
│   ├── __init__.py
│   ├── jolpica.py                ← Jolpica API client
│   ├── scheduler.py              ← APScheduler setup
│   ├── news.py                   ← RSS aggregation
│   └── circuit_timezones.py      ← IANA timezone map
├── data/                         ← JSON debug fallback (gitignored)
│   └── .gitkeep
├── static/                       ← Reserved for future static assets
├── client/                       ← React frontend (Vite + TypeScript)
│   ├── index.html
│   ├── vite.config.ts
│   ├── tsconfig.json
│   ├── package.json
│   ├── vercel.json               ← SPA rewrite rule
│   └── src/
│       ├── main.tsx
│       ├── App.tsx
│       ├── index.css             ← Tailwind v4 @import + @theme tokens
│       ├── api/
│       │   └── index.ts          ← Interfaces + fetch functions + BASE_URL
│       ├── utils/
│       │   └── formatDate.ts
│       └── components/
│           ├── Nav.tsx
│           ├── Footer.tsx
│           ├── Layout.tsx
│           ├── PageHeader.tsx
│           ├── Ticker.tsx
│           └── pages/
│               ├── Dashboard.tsx
│               ├── Drivers.tsx
│               ├── Teams.tsx
│               ├── Standings.tsx
│               ├── Calendar.tsx
│               ├── DriverDetail.tsx
│               └── TeamDetail.tsx
├── f1.db                         ← SQLite DB (gitignored)
├── requirements.txt
├── README.md
├── SPEC.md                       ← This file
├── .flaskenv                     ← Local only (gitignored)
├── .flaskenv.example             ← Committed — documents required env vars
├── start.sh                      ← Dev startup — Flask + Vite in parallel
└── .venv/                        ← gitignored
```

---

## Backlog

Planned features and enhancements, in priority order.

| #   | Item                                   | Notes                                                             |
| --- | -------------------------------------- | ----------------------------------------------------------------- |
| 1   | News carousel                          | Replace static 4-card row with interactive carousel               |
| 2   | News tag parsing                       | Parse and display category tags from RSS feeds                    |
| 3   | News relevance ranking + deduplication | Smarter feed aggregation — score by recency + source weight       |
| 4   | ~~Driver photo on driver cards~~       | Done: Wikimedia Commons, free licences only, credited (`fetcher/photos.py`) |
| 5   | Car photo on team cards                | Source and display car images                                     |
| 6   | Ticker qualifying/practice results     | Add when Jolpica exposes practice/quali endpoints                 |
| 7   | Ticker "breaking news" logic           | Smarter selection than `NEWS[0]`                                  |
| 8   | `schedule.timezone` DB column          | Replace `CIRCUIT_TIMEZONES` dict with proper DB column            |
| 9   | Algorithmic slug derivation            | Replace hardcoded ID maps with DB-backed change detection         |
| 10  | Seed data automation                   | Replace `f1_data.py` + `seed.py` with programmatic bootstrap      |
| 11  | Pre-season ordering                    | Order by previous season standings before current results exist   |
| 12  | Smart race-aware scheduler             | Replace hourly interval with race-calendar-aware scheduling       |
| 13  | Sprint race results                    | Schema additions + separate Jolpica endpoints for 6 sprint rounds |
| 14  | Mid-season change admin tooling        | Script or admin route to update `driver_team_seasons`             |
| 15  | Celery + Redis                         | Replace APScheduler for proper multi-worker task queue            |
| 16  | Admin console                          | Protect `/api/refresh`, add scheduler visibility                  |
| 17  | User accounts + personalization        | Stage 11 — register/login, favourites, personalised dashboard     |

---

## Issue Tracker

Known bugs, broken behaviour, and technical debt.

| #   | Issue                                                           | Severity | Notes                                                                        |
| --- | --------------------------------------------------------------- | -------- | ---------------------------------------------------------------------------- |
| 1   | `Status` type in `Calendar.tsx` not constraining lookup objects | Low      | Currently `Record<string, string>` — should be `Record<Status, string>`      |
| 2   | `TeamDriver` / `Driver` interface duplication                   | Low      | `TeamDriver` is a subset of `Driver` — could use interface extension         |
| 3   | `TeamRaceResult` / `DriverRaceResult` interface duplication     | Low      | `TeamRaceResult` is `DriverRaceResult` + `driver_name` — could use `extends` |

---

_Last updated: Stage 10 complete — March 2026_
