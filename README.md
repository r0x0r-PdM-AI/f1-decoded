# F1 Decoded

A public Formula 1 fan dashboard tracking championship standings, race results, upcoming race previews, and F1 news — built with a React frontend and a Flask JSON API backend.

**Live:** [f1-decoded.vercel.app](https://f1-decoded.vercel.app) · **API:** [f1-decoded-api.onrender.com](https://f1-decoded-api.onrender.com)

---

## Features

- Championship standings — drivers and constructors
- Race calendar with status indicators (past, next, upcoming)
- Driver and team detail pages with race result history
- Latest F1 news aggregated from RSS feeds
- Live ticker — last race podium, breaking news, next race snapshot

---

## Tech Stack

### Frontend

| Tool                  | Purpose                   |
| --------------------- | ------------------------- |
| React 18 + TypeScript | UI framework              |
| Vite                  | Build tool and dev server |
| Tailwind CSS v4       | Utility-first styling     |
| React Router v6       | Client-side routing       |

### Backend

| Tool        | Purpose                                   |
| ----------- | ----------------------------------------- |
| Flask       | Python JSON API                           |
| SQLite      | Database                                  |
| APScheduler | Scheduled data refresh (every 60 minutes) |
| Gunicorn    | Production WSGI server                    |
| feedparser  | RSS news aggregation                      |

### Data

| Source                             | Purpose                             |
| ---------------------------------- | ----------------------------------- |
| [Jolpica API](https://jolpica.com) | F1 standings, results, and schedule |
| RSS feeds                          | F1 news headlines                   |

---

## Architecture

Split deploy — Flask API and React frontend are hosted independently and communicate over HTTP.

```
Browser
  ├── https://f1-decoded.vercel.app       → Vercel (React/Vite static build)
  └── https://f1-decoded-api.onrender.com → Render (Flask + Gunicorn)
                                                  │
                                            SQLite (ephemeral disk)
                                            APScheduler (1 worker)
                                            Jolpica API (outbound)
```

**Key decisions:**

- Flask runs with `--workers 1` to prevent duplicate APScheduler instances
- SQLite is seeded automatically on fresh deploys via a startup bootstrap guard
- `VITE_API_URL` is baked into the React build at compile time via Vite's env var convention
- CORS is restricted to the Vercel frontend URL in production

---

## API Endpoints

| Method | Endpoint             | Description                                            |
| ------ | -------------------- | ------------------------------------------------------ |
| GET    | `/api/health`        | Health check                                           |
| GET    | `/api/dashboard`     | Top 3 drivers, top 3 teams, next race, last race, news |
| GET    | `/api/standings`     | Full driver and constructor standings                  |
| GET    | `/api/drivers`       | All drivers for current season                         |
| GET    | `/api/drivers/:slug` | Driver detail + race results                           |
| GET    | `/api/teams`         | All teams for current season                           |
| GET    | `/api/teams/:slug`   | Team detail + drivers + race results                   |
| GET    | `/api/calendar`      | Full race schedule with status                         |
| GET    | `/api/ticker`        | Ticker items — last race, news, next race              |
| GET    | `/api/news`          | Latest news headlines                                  |
| GET    | `/api/refresh`       | Manually trigger a data refresh from Jolpica           |

---

## Local Development

### Prerequisites

- Python 3.11+
- Node.js 18+
- Git

### Setup

**1. Clone the repo**

```bash
git clone https://github.com/r0x0r-PdM-AI/f1-decoded.git
cd f1-decoded
```

**2. Backend setup**

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

**3. Create your local environment file**

```bash
cp .flaskenv.example .flaskenv
```

Edit `.flaskenv` and set:

```
FLASK_DEBUG=1
```

**4. Frontend setup**

```bash
cd client
npm install
```

**5. Run the app**

From the project root:

```bash
./start.sh
```

This starts both Flask (port 5000) and the Vite dev server (port 5173) in parallel.

The React app is available at `http://localhost:5173`. The Flask API is available at `http://localhost:5000`.

> On first run, the database will be created and seeded automatically. Expect a short delay while data is fetched from the Jolpica API.

---

## Deployment

| Service        | Platform | Branch |
| -------------- | -------- | ------ |
| React frontend | Vercel   | `main` |
| Flask API      | Render   | `main` |

Both services auto-deploy on push to `main`.

### Environment Variables

**Render (Flask)**
| Variable | Value |
|---|---|
| `FLASK_DEBUG` | `0` |
| `CORS_ORIGINS` | `https://f1-decoded.vercel.app` |

**Vercel (React)**
| Variable | Value |
|---|---|
| `VITE_API_URL` | `https://f1-decoded-api.onrender.com` |

### Render Start Command

```
gunicorn app:app --workers 1 --bind 0.0.0.0:$PORT
```

---

## Project Structure

```
f1-decoded/
├── app.py                  ← Flask JSON API — all /api/* routes
├── db.py                   ← SQLite connection and all query functions
├── seed.py                 ← Static master data seed (drivers, teams)
├── f1_data.py              ← Seed-only data source
├── fetcher/
│   ├── jolpica.py          ← Jolpica API client
│   ├── scheduler.py        ← APScheduler setup
│   ├── news.py             ← RSS news aggregation
│   └── circuit_timezones.py
├── client/                 ← React frontend (Vite + TypeScript)
│   ├── src/
│   │   ├── api/index.ts    ← TypeScript interfaces + fetch functions
│   │   ├── components/     ← Nav, Footer, Layout, Ticker
│   │   └── pages/          ← Dashboard, Drivers, Teams, Standings, Calendar
│   └── vercel.json         ← SPA rewrite rule
├── requirements.txt
└── .flaskenv.example       ← Copy to .flaskenv for local dev
```

---

## Data Attribution

F1 data sourced from the [Jolpica API](https://jolpica.com), the successor to the Ergast Motor Racing API.
