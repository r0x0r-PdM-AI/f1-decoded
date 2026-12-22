# 🏎️ F1 Decoded

**A public Formula 1 fan dashboard: championship standings, race results, upcoming race previews and live F1 news, in one place with its own visual identity.**

🔗 **Live app:** [f1-decoded.vercel.app](https://f1-decoded.vercel.app)
🔌 **API:** [f1-decoded-api.onrender.com](https://f1-decoded-api.onrender.com) (health check at `/api/health`)

> ⏳ The API runs on Render and may take a few seconds to wake up on the first visit.

![F1 Decoded dashboard](docs/screenshots/dashboard.png)

| Driver detail | Standings | Calendar |
| --- | --- | --- |
| ![Driver detail page](docs/screenshots/driver-detail.png) | ![Championship standings](docs/screenshots/standings.png) | ![Race calendar](docs/screenshots/calendar.png) |

---

## Why I built it

Formula 1 has been close to my heart since childhood. When I thought about what to build with this new tool, AI, only one thing made it feel real to me: my love for extreme automotive and aerodynamic engineering, paired with the extreme digital engineering of AI.

F1 Decoded is the first project in my return to hands-on software development. I built it in **ten deliberate stages, adding one new technology per stage**, so each layer was understood before the next went on top: from a static Tailwind page, to a Flask app with a real data layer and SQLite, to a React + TypeScript single-page app with a split production deploy.

The result is a real, live product, and a record of how a modern full-stack web app comes together piece by piece.

---

## Features

- **Dashboard** with a countdown to the next race; between seasons it shows the champion, then two weeks after the finale looks ahead to next season's opener, the top three drivers and teams, the last race result and the latest news
- **Drivers' and Constructors' Championship standings**, with a tab to switch between the two
- **Driver and team profiles**, each with season race results and podium highlights (P1 / P2 / P3). Lineups show each team's two regular drivers, with stand-ins listed as "also raced"; two weeks after the finale the Drivers and Teams pages move to next season, marked "to be confirmed" until its first race
- **Driver photos** from Wikimedia Commons, freely licensed only and credited on each driver's page
- **Race calendar** with past / next / upcoming status, and session times shown in your local time zone
- **Live F1 news** aggregated from RSS feeds (Autosport, Motorsport.com, The Race, RaceFans, BBC Sport F1)
- **Live ticker** (last race podium, breaking news, next race) built on `requestAnimationFrame`, with drag-to-scrub that resumes from where you let go
- Responsive layout with a sticky nav that works on mobile

---

## Tech stack

| Layer | Technology |
| --- | --- |
| Frontend | React 19, TypeScript, Vite, React Router |
| Styling | Tailwind CSS v4 (design tokens in an `@theme` block in `client/src/index.css`) |
| Backend API | Python, Flask (pure JSON API), flask-cors, served with Gunicorn |
| Database | SQLite |
| Data ingestion | Jolpica F1 API via `requests`, refreshed every 60 minutes with APScheduler |
| News | RSS aggregation with `feedparser` |
| Hosting | Vercel (frontend), Render (API) |

### Architecture

```
┌──────────────────────┐      HTTP / JSON       ┌───────────────────────────┐
│  React + TS (Vite)   │ ─────────────────────▶ │  Flask API (Gunicorn)     │
│  Vercel              │                        │  Render                   │
└──────────────────────┘                        │   ├─ SQLite               │
                                                │   ├─ APScheduler refresh ─┼──▶ Jolpica F1 API
                                                │   └─ feedparser ──────────┼──▶ F1 news RSS feeds
                                                └───────────────────────────┘
```

**Key decisions**

- The API never calls Jolpica on a user request. A scheduled job pulls fresh data into SQLite every 60 minutes, and every page reads from there.
- Render's disk is ephemeral, so `bootstrap_if_needed()` in `app.py` **seeds the database on every fresh deploy**, and the first data fetch runs in the background so the server starts in under a second. `/api/health` reports `starting` until that fetch has run.
- Gunicorn runs with `--workers 1` so APScheduler never runs twice.
- `VITE_API_URL` is baked into the React build at compile time.
- CORS is restricted to the Vercel frontend in production via `CORS_ORIGINS`.
- Vercel uses an SPA rewrite rule (`client/vercel.json`) so direct links to any page work.

### API endpoints

| Method | Endpoint | Description |
| --- | --- | --- |
| GET | `/api/health` | Health check |
| GET | `/api/dashboard` | Top 3 drivers, top 3 teams, next race, last race, news |
| GET | `/api/standings` | Full driver and constructor standings |
| GET | `/api/drivers` | All drivers for the current season |
| GET | `/api/drivers/<driver_id>` | Driver detail and race results |
| GET | `/api/teams` | All teams for the current season |
| GET | `/api/teams/<team_id>` | Team detail, drivers and race results |
| GET | `/api/calendar` | Full race schedule with status and time zone |
| GET | `/api/ticker` | Ticker items: last race, news, next race |
| GET | `/api/news` | Latest news headlines |
| GET | `/api/refresh` | Manually trigger a data refresh from Jolpica |

---

## Running it locally

### Prerequisites

- Python 3.11+
- Node.js 20.19+ (required by Vite 8) and npm
- Git

### 1. Clone

```bash
git clone https://github.com/r0x0r-PdM-AI/f1-decoded.git
cd f1-decoded
```

### 2. Backend (Flask API, repo root)

```bash
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt
cp .flaskenv.example .flaskenv   # then set FLASK_DEBUG=1 for local development
```

### 3. Frontend (React, in `client/`)

```bash
cd client
npm install
cd ..
```

### 4. Run both

```bash
./start.sh
```

This starts Flask on port 5000 and the Vite dev server on port 5173. Open `http://localhost:5173`.

On first run the database is created and seeded automatically, so expect a short delay while data is fetched from the Jolpica API.

### Environment variables

| Variable | Where | Purpose |
| --- | --- | --- |
| `FLASK_DEBUG` | Backend (`.flaskenv`) | `1` for local development, `0` in production |
| `CORS_ORIGINS` | Backend | Allowed frontend origin (`*` locally, the Vercel URL on Render) |
| `VITE_API_URL` | Frontend | Base URL of the Flask API, baked into the build |
| `F1_SEASON` | Backend (optional) | Pins the season to show. Leave unset to use the latest season with a finished race |
| `F1_COMING_SOON_DELAY_DAYS` | Backend (optional) | Days after the final race before the dashboard looks ahead to next season; defaults to `14` |

---

## Deployment

| Service | Platform | Branch | Start / build |
| --- | --- | --- | --- |
| React frontend | Vercel (root directory `client/`) | `main` | `npm run build` |
| Flask API | Render | `main` | `gunicorn app:app --workers 1 --bind 0.0.0.0:$PORT` |

Both services deploy automatically on push to `main`.

---

## Project structure

```
f1-decoded/
├── app.py                  ← Flask JSON API: all /api/* routes, CORS, bootstrap guard
├── db.py                   ← SQLite connection and query functions
├── seed.py                 ← Master data seed (drivers, teams)
├── f1_data.py              ← Seed-only data source
├── fetcher/
│   ├── jolpica.py          ← Jolpica API client
│   ├── photos.py           ← Driver photos and credits from Wikimedia Commons
│   ├── scheduler.py        ← APScheduler setup
│   ├── news.py             ← RSS news aggregation
│   └── circuit_timezones.py
├── client/                 ← React frontend (Vite + TypeScript)
│   ├── src/
│   │   ├── api/index.ts    ← TypeScript interfaces and fetch functions
│   │   ├── components/     ← Nav, Footer, Layout, PageHeader, Ticker, DriverPhoto
│   │   ├── pages/          ← Dashboard, Drivers, Teams, Standings, Calendar, detail pages
│   │   └── utils/          ← Shared date formatting
│   └── vercel.json         ← SPA rewrite rule
├── start.sh                ← Runs Flask and Vite together for local dev
├── requirements.txt
├── SPEC.md                 ← Living developer reference: architecture, decisions, backlog
└── .flaskenv.example       ← Copy to .flaskenv for local dev
```

---

## Data sources

- **[Jolpica F1 API](https://jolpica.com)**, the successor to the Ergast Motor Racing API, for standings, drivers, teams, race results and the calendar
- **RSS feeds** from Autosport, Motorsport.com, The Race, RaceFans and BBC Sport F1 for news headlines
- **[Wikimedia Commons](https://commons.wikimedia.org)** for driver photos. Only freely licensed images (CC BY, CC BY-SA, CC0, UK Open Government Licence, public domain) are used, and each one is credited with its author and licence on the driver's page

F1 Decoded is an unofficial fan project and is not affiliated with Formula 1 or the FIA. News headlines link back to their original publishers.

---

## How it was built: the ten stages

| Stage | Focus | New technology |
| --- | --- | --- |
| 1 | Visual shell | HTML, CSS, Tailwind |
| 2 | Hardcoded content, multi-page site | (depth on the same stack) |
| 3 | Interactivity: filter, search, toggle | Vanilla JavaScript |
| 4 | Server-side templating | Python, Flask, Jinja2 |
| 5 | Real data layer with scheduled refresh | Jolpica API, `requests`, APScheduler |
| 6 | Database integration | SQLite, SQL |
| 7 | Polish and content pass | (depth and polish) |
| 8 | Frontend migrated to a single-page app | React, Vite, TypeScript |
| 9 | UI fidelity, live news, ticker | `feedparser`, `requestAnimationFrame` |
| 10 | Split production deploy | Vercel, Render, Gunicorn, env config |

---

## Status and roadmap

**Status:** ✅ v1 complete and live. All ten stages shipped.

**Next up** (full prioritised list in [`SPEC.md`](SPEC.md#backlog)):
- Smarter news: carousel, category tags, relevance ranking and de-duplication
- Car images on team cards
- Sprint race results and practice / qualifying results in the ticker
- Race-calendar-aware refresh scheduling in place of the hourly job
- **v2:** user accounts, favourite drivers and teams, and a personalised dashboard

---

## License

Released under the [MIT License](LICENSE).

## Author

**Rak** · [GitHub](https://github.com/r0x0r-PdM-AI) · [LinkedIn](https://www.linkedin.com/in/rakshith-babu-9a595517)
