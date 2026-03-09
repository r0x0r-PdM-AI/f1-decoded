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
| 2     | Hardcoded Content        | To Do       |
| 3     | JavaScript Interactivity | To Do       |
| 4     | Flask Templating         | To Do       |
| 5     | Real Data Layer          | To Do       |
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

#### Team Identity Tokens _(defined in Stage 2)_

Team colours will be defined as a separate `team.*` namespace in `tailwind.config.js` when driver and team cards are built. No team colours in Stage 1.

---

## Tailwind Setup

### Approach

- **Installation:** npm (not CDN)
- **Rationale:** CDN cannot access `tailwind.config.js` — custom tokens require a proper npm install and build step. This is the standard real-world setup.

### Folder Structure

```
f1-decoded/
├── index.html
├── drivers.html
├── teams.html
├── calendar.html
├── standings.html
├── src/
│   └── input.css        ← Tailwind directives (@tailwind base/components/utilities)
├── dist/
│   └── output.css       ← Compiled output — referenced by HTML files
├── tailwind.config.js   ← Custom tokens defined here
├── package.json
└── assets/
    └── images/          ← Placeholder images added in Stage 2
```

### tailwind.config.js Token Definitions

Custom tokens registered under `theme.extend` so Tailwind's defaults remain available.

```js
// tailwind.config.js
module.exports = {
  content: ["./*.html"],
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
        // team: {} — defined in Stage 2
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

## Open Decisions

| Decision                  | Status              | Notes                                    |
| ------------------------- | ------------------- | ---------------------------------------- |
| Team colour palette       | Deferred to Stage 2 | Defined when driver/team cards are built |
| News card image treatment | Deferred to Stage 2 | Placeholder colour blocks in Stage 1     |
| Mobile nav behaviour      | Deferred to Stage 3 | Hamburger toggle requires JavaScript     |
| My Dashboard nav item     | Deferred to Stage 7 | Added when user accounts are introduced  |

---

_Last updated: Stage 1 complete — March 2026_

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
