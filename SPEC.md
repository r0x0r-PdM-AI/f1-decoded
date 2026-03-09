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

Add the following tokens to the existing `tailwind.config.js` token definitions section, under a new `team: {}` namespace:

```js
team: {
  redbull: "#3671C6",
  ferrari: "#E8002D",
  mercedes: "#27F4D2",
  mclaren: "#FF8000",
  aston: "#229971",
  alpine: "#FF87BC",
  williams: "#64C4FF",
  racingbulls: "#F5F5F5", // needs border handling on dark cards
  haas: "#B6BABD",
  audi: "#8C8C8C",
  cadillac: "#2A2A3E", // Slate Charcoal
}
```

### New Tailwind Patterns

- Team accent stripe: `border-l-4 border-[team-color]` on cards
- Status badges: `accent.amber` for upcoming races, `silver.600` for past
- Table row alternation: `even:bg-carbon-900`
- Driver grid density: `grid-cols-2 lg:grid-cols-4`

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
        team: {
          redbull: "#3671C6",
          ferrari: "#E8002D",
          mercedes: "#27F4D2",
          mclaren: "#FF8000",
          aston: "#229971",
          alpine: "#FF87BC",
          williams: "#64C4FF",
          racingbulls: "#F5F5F5",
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

## Open Decisions

| Decision                  | Status              | Notes                                                  |
| ------------------------- | ------------------- | ------------------------------------------------------ |
| Team colour palette       | Resolved in Stage 2 | Team palette locked under `team.*` tokens              |
| News card image treatment | Resolved in Stage 2 | No images on news cards — headline + category tag only |
| Mobile nav behaviour      | Deferred to Stage 3 | Hamburger toggle requires JavaScript                   |
| My Dashboard nav item     | Deferred to Stage 7 | Added when user accounts are introduced                |

---

_Last updated: Stage 2 complete — March 2026_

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
