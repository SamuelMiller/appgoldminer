# AppGoldMiner — Scaffold & Slice Implementation Plan

## Context

**Problem:** Entrepreneurs need a fast way to discover validated market opportunities by identifying Android apps with proven demand (>100K installs) but dissatisfied users (<3.5 star ratings). The current codebase is a blank slate — no code, no dependencies, no commits.

**Goal:** Build a production-grade 3-screen Flask web application ("AppGoldMiner") using the "Scaffold & Slice" V10.0 methodology, translating the APP_SPEC and 3 Stitch mockups into a modular Python/Flask + Jinja2 + Tailwind CSS app.

**Target Stack:** Python Flask, Jinja2 templating, vanilla HTML/CSS/JS, Tailwind CSS (CDN), gplay-scraper, Z.ai GLM 4.7 (OpenAI-compatible SDK).

---

## 1. Site Map & Routes

| Route | Method | Renders | Purpose |
| --- | --- | --- | --- |
| `/` | GET | `home.html` | Screen 1: Search Dashboard |
| `/search` | GET | `search_results.html` | Screen 2: Results Grid (`?q=<keyword>`) |
| `/app/<app_id>` | GET | `app_detail.html` | Screen 3: App Detail (`?from_search=<keyword>`) |
| `/api/search` | GET | JSON | AJAX search (`?q=<kw>&sort=<field>&page=<n>`) |
| `/api/app/<app_id>/reviews` | GET | JSON | AJAX reviews (`?sort=<field>&page=<n>`) |
| `/api/app/<app_id>/summary` | GET | JSON | AI summary generation |
| `/api/export` | GET | CSV file | CSV export (`?q=<keyword>`) |

---

## 2. Data Persistence Plan

| Data | Storage | Mechanism |
| --- | --- | --- |
| Search keyword | URL query param | `?q=keyword` |
| App ID | URL path param | `/app/<app_id>` |
| Back-link context | URL query param | `?from_search=keyword` |
| Recent searches | Browser `localStorage` | JS array, max 5, key `agm_recent_searches` |
| Goldmine filter state | JS in-memory | Client-side toggle |
| Search/detail cache | Flask `session` | Server-side, TTL 30min |

---

## 3. Design System (Unified from 3 Stitch Mockups)

**Colors:** `primary: #f59f0a`, `primary-dark: #d97706`, `background: #FFFBEB / #f8f7f5`, `surface: #ffffff`, `danger: #ef4444`, `text-main: #332d25`, `text-muted: #6b655b`

**Font:** Plus Jakarta Sans (400–800) via Google Fonts CDN

**Icons:** Material Icons Round + Material Symbols Outlined via Google Fonts CDN

**CSS Patterns:** `.goldmine-card` gradient, `.shimmer` keyframe animation, `.pattern-grid` radial-gradient, `.custom-scrollbar` thin 6px

**Shadows:** `glow: 0 0 15px -3px rgba(245,159,10,0.3)`, `card: 0 4px 6px -1px rgba(0,0,0,0.05)`

---

## 4. Target File Tree

```text
androidAppReview/
├── .env                          # ZAI_API_KEY, FLASK_SECRET_KEY
├── .gitignore
├── requirements.txt              # flask, gplay-scraper, openai, python-dotenv, pytest
├── run.py                        # Entry point
│
├── src/
│   ├── core/                     # LEVEL 0: Generic utilities
│   │   ├── __init__.py
│   │   ├── ui/                   # Jinja2 macros (shared components)
│   │   │   ├── navbar.html       # 3 variants: home, search, detail
│   │   │   ├── star_rating.html  # render_stars(score)
│   │   │   ├── goldmine_badge.html
│   │   │   ├── metrics_grid.html
│   │   │   ├── empty_state.html
│   │   │   └── error_state.html
│   │   ├── network/
│   │   │   ├── __init__.py
│   │   │   ├── scraper_client.py # Wraps gplay-scraper
│   │   │   └── ai_client.py     # Wraps Z.ai OpenAI SDK
│   │   └── utils/
│   │       ├── __init__.py
│   │       ├── formatting.py    # format_installs(), format_rating(), format_date()
│   │       ├── goldmine.py      # is_goldmine(app) -> bool
│   │       └── cache.py         # Session-based cache helpers
│   │
│   ├── modules/                  # LEVEL 1: Bounded Contexts
│   │   ├── search/
│   │   │   ├── __init__.py      # PUBLIC API: search_apps, sort_results
│   │   │   ├── logic/
│   │   │   │   ├── search_service.py  # search_apps(keyword, count)
│   │   │   │   └── sort.py            # sort_results(apps, sort_key)
│   │   │   ├── data/
│   │   │   │   └── search_dto.py      # AppCardDTO dataclass
│   │   │   ├── ui/
│   │   │   │   ├── app_card.html      # Goldmine vs Standard card
│   │   │   │   └── skeleton_card.html # Shimmer loader
│   │   │   └── tests/
│   │   │
│   │   ├── analysis/
│   │   │   ├── __init__.py      # PUBLIC API: get_app_detail, get_negative_reviews, get_ai_summary
│   │   │   ├── logic/
│   │   │   │   ├── detail_service.py   # get_app_detail(app_id)
│   │   │   │   ├── review_service.py   # get_negative_reviews(app_id, sort, page)
│   │   │   │   └── summary_service.py  # generate_ai_summary(app_id, reviews)
│   │   │   ├── data/
│   │   │   │   ├── app_dto.py          # AppDetailDTO
│   │   │   │   └── review_dto.py       # ReviewDTO
│   │   │   ├── ui/
│   │   │   │   ├── review_card.html
│   │   │   │   ├── goldmine_banner.html
│   │   │   │   └── ai_summary_card.html
│   │   │   └── tests/
│   │   │
│   │   └── export/
│   │       ├── __init__.py      # PUBLIC API: build_csv
│   │       ├── logic/
│   │       │   └── csv_builder.py      # build_csv(apps) -> StringIO
│   │       └── tests/
│   │
│   └── app/                      # LEVEL 2: Orchestration
│       ├── __init__.py           # create_app() factory
│       ├── config.py             # Config class, loads .env
│       ├── routes/
│       │   ├── __init__.py
│       │   ├── home.py           # GET /
│       │   ├── search.py         # GET /search, GET /api/search
│       │   ├── detail.py         # GET /app/<id>, /api/app/<id>/reviews, /api/app/<id>/summary
│       │   └── export.py         # GET /api/export
│       ├── templates/
│       │   ├── base.html         # CDN links, Tailwind config, design system
│       │   ├── home.html         # Screen 1
│       │   ├── search_results.html  # Screen 2
│       │   └── app_detail.html   # Screen 3
│       └── static/
│           ├── css/custom.css    # Shimmer, goldmine-card, pattern-grid, scrollbar
│           └── js/
│               ├── home.js       # Recent searches, trending clicks
│               ├── search.js     # Goldmine filter, sort, load more, export
│               └── detail.js     # Review sort, load more, AI summary fetch
│
└── tests/                        # Integration / E2E
    ├── conftest.py
    ├── test_routes.py
    └── test_e2e_flow.py
```

---

## 5. Numbered Implementation Plan

### Phase 1: Global Foundation

#### Task 1.1 — Project Init & Dependencies

- Create `requirements.txt`: `flask>=3.0`, `gplay-scraper`, `openai>=1.0`, `python-dotenv`, `gunicorn`, `pytest`
- Create `.env` with `ZAI_API_KEY` and `FLASK_SECRET_KEY`
- Create `.gitignore` for Python
- Create `run.py` entry point calling `create_app()`
- Run `pip install -r requirements.txt`
- **Verify:** `python run.py` starts without error
- `passes: true`

#### Task 1.2 — Flask App Factory + Config

- `src/app/__init__.py`: `create_app()` — registers blueprints, configures Jinja2 template/static folders, loads config
- `src/app/config.py`: `Config` class with `SECRET_KEY`, `ZAI_API_KEY`, `ZAI_BASE_URL`, `ZAI_MODEL`
- **Verify:** `create_app()` returns Flask app, server starts
- `passes: true`

#### Task 1.3 — Design System: base.html + custom.css

- `src/app/templates/base.html`: Full Tailwind config (colors, fonts, radius, shadows), CDN links (fonts, icons, Tailwind), blocks for title/navbar/content/scripts
- `src/app/static/css/custom.css`: `.goldmine-card`, `.shimmer` + `@keyframes`, `.pattern-grid`, `.custom-scrollbar`
- **Verify:** Template renders with fonts loading, Tailwind working, animations visible
- `passes: true`

#### Task 1.4 — Shared UI Components (Jinja2 Macros)

- `src/core/ui/navbar.html` — 3 variants: `home`, `search` (with embedded search bar), `detail` (with back link)
- `src/core/ui/star_rating.html` — `render_stars(score)`
- `src/core/ui/goldmine_badge.html` — Amber pill with sparkle icon
- `src/core/ui/metrics_grid.html` — Rating + Demand 2-col grid
- `src/core/ui/empty_state.html` — Educational empty state
- `src/core/ui/error_state.html` — Graceful error with retry
- **Verify:** Each macro renders valid HTML in isolation
- `passes: true`

#### Task 1.5 — Core Network Clients

- `src/core/network/scraper_client.py`: `search_apps()`, `get_app_detail()`, `get_reviews()` — wraps gplay-scraper with try/except
- `src/core/network/ai_client.py`: `generate_summary(reviews_text)` — OpenAI client with Z.ai base URL, model `glm-4.7`
- **Verify:** Unit tests with mocks pass; manual test returns real data
- `passes: true`

#### Task 1.6 — Core Utilities

- `src/core/utils/goldmine.py`: `is_goldmine(app)` — `score < 3.5 AND minInstalls >= 100,000`
- `src/core/utils/formatting.py`: `format_installs()`, `format_rating()`, `format_date()`
- `src/core/utils/cache.py`: Session-based `get_cached()`, `set_cached()`, `is_cache_valid()`
- **Verify:** Unit tests pass for all edge cases
- `passes: true`

#### Task 1.7 — Hollow Page Stubs + Route Registration

- 4 route blueprints (`home.py`, `search.py`, `detail.py`, `export.py`) with "Coming Soon" stub templates
- Register all blueprints in `create_app()`
- **Verify:** All routes return 200
- `passes: true`

#### Task 1.8 — Global Navigation (Active Links)

- Home search form → `/search?q=<keyword>`
- Navbar search bar on results page re-submits
- Detail page back link → `/search?q=<from_search>`
- Trending tags → `/search?q=<category>`
- Logo → `/`
- **Verify:** Browser test: navigate Home → search → results → back works
- `passes: true`

#### Task 1.9 — Test Suite Setup

- `tests/conftest.py`: Flask test client fixture
- `tests/test_routes.py`: Smoke tests (all routes return 200)
- Module-level test stubs
- **Verify:** `pytest` runs, all smoke tests pass
- `passes: true`

---

### Phase 2: Vertical Slices

#### Screen 1: Search Dashboard (Home)

##### Task 2.1A — Visual Shell

Translate `00_docs/00_output/stitch/appgoldminer_home_search/code.html` into `home.html`:
Hero badge, gradient headline, pill search bar with glow, trending tags, recent searches, "Freshly Unearthed" teaser cards

- `visual_shell_matches_mockup: true` | `passes: true`

##### Task 2.1B — Logic: Search Submission + Recent Searches

`src/app/static/js/home.js`: localStorage recent searches (max 5), form submit saves + navigates, trending tag clicks

- `logic_integrated: true` | `passes: true`

##### Task 2.1C — Binding: Home to Search

E2E: Home → keyword → submit → `/search` loads. Trending tags link correctly. Teaser cards link to `/app/<id>`.

- `interlinking_verified: true` | `passes: true`

---

#### Screen 2: Search Results Grid

##### Task 2.2A — Visual Shell

Translate `00_docs/00_output/stitch/market_opportunity_results_grid/code.html` into `search_results.html`:
Sticky navbar with search, breadcrumbs, results header, goldmine toggle, export button, 4-col grid (goldmine vs standard cards), skeleton loaders, load more button

- `visual_shell_matches_mockup: true` | `passes: true`

##### Task 2.2B-1 — Logic Slice: Search + Display

- `src/modules/search/logic/search_service.py`: `search_apps(keyword)` → calls scraper, maps to `AppCardDTO`, annotates goldmine
- `src/modules/search/data/search_dto.py`: `AppCardDTO` dataclass
- `src/app/routes/search.py`: Server-side render + AJAX `/api/search` for pagination
- `src/app/static/js/search.js`: `handleLoadMore()` via AJAX
- `integration_tests_passed: true` | `browser_check_passed: true` | `passes: true`

##### Task 2.2B-2 — Logic Slice: Filter + Sort + Export

- `search.js`: `handleGoldmineToggle()` (client-side DOM hide/show), `handleSort()` (AJAX re-fetch), `handleExportCSV()` (triggers download)
- `src/modules/search/logic/sort.py`: `sort_results(apps, sort_key)`
- `src/modules/export/logic/csv_builder.py`: `build_csv(apps)` → CSV StringIO
- `src/app/routes/export.py`: Returns CSV response with download headers
- `integration_tests_passed: true` | `browser_check_passed: true` | `passes: true`

##### Task 2.2C — Binding: Home to Results to Detail

Verify: Home form → results, trending tags → results, "View Analysis" → `/app/<id>?from_search=<kw>`, navbar search re-submits, logo → home

- `interlinking_verified: true` | `passes: true`

---

#### Screen 3: App Detail View

##### Task 2.3A — Visual Shell

Translate `00_docs/00_output/stitch/app_pain_point_analysis_detail/code.html` into `app_detail.html`:
Fixed nav with back link, 12-col grid (4-col sticky sidebar + 8-col reviews feed), app hero card, goldmine banner, metrics, action buttons, AI summary card, review cards with avatars/stars/text, load more, mobile FAB

- `visual_shell_matches_mockup: true` | `passes: true`

##### Task 2.3B-1 — Logic Slice: App Detail + Reviews Feed

- `src/modules/analysis/logic/detail_service.py`: `get_app_detail(app_id)` → `AppDetailDTO`
- `src/modules/analysis/logic/review_service.py`: `get_negative_reviews(app_id, sort, page)` → filters 1-2 stars
- `src/modules/analysis/data/app_dto.py`, `review_dto.py`: DTOs
- `src/app/routes/detail.py`: Server-side render + AJAX `/api/app/<id>/reviews`
- `src/app/static/js/detail.js`: `handleLoadMoreReviews()`, `handleReviewSort()`
- `integration_tests_passed: true` | `browser_check_passed: true` | `passes: true`

##### Task 2.3B-2 — Logic Slice: AI Summary

- `src/modules/analysis/logic/summary_service.py`: `generate_ai_summary()` — concatenates top 20 reviews, calls Z.ai, caches result
- `src/app/routes/detail.py`: `/api/app/<id>/summary` endpoint
- `detail.js`: `fetchAISummary()` — loads async after page render, shows shimmer then content
- `integration_tests_passed: true` | `browser_check_passed: true` | `passes: true`

##### Task 2.3C — Binding: Detail to Search

Verify: "Back to Search Results" preserves `?q=<keyword>`, "View Analysis" links correctly, keyword survives round-trip, share button copies URL

- `interlinking_verified: true` | `passes: true`

---

### Phase 3: Full-Circuit UX Audit

#### Task 3.1 — End-to-End Regression

Full user journey: Home → search "PDF scanner" → results load → goldmine filter toggle → sort → export CSV → click "View Analysis" → detail loads → reviews display → AI summary loads → "Back to Search Results" preserves query → logo → home → recent search appears. Test at 375px, 768px, 1280px. No console errors.

- `full_site_audit_passed: true` | `passes: true`

---

## 6. Verification Strategy

| Level | Tool | What |
| --- | --- | --- |
| Unit | pytest | Formatting, goldmine classification, sort, CSV builder, DTOs |
| Integration | pytest + Flask test client | Route responses, API JSON shapes, CSV downloads |
| E2E / Visual | Playwright MCP | Full user journey, responsive layouts, visual comparison to mockup screenshots |

**Mockup reference files for visual verification:**

- Screen 1: `00_docs/00_output/stitch/appgoldminer_home_search/screen.png`
- Screen 2: `00_docs/00_output/stitch/market_opportunity_results_grid/screen.png`
- Screen 3: `00_docs/00_output/stitch/app_pain_point_analysis_detail/screen.png`

---

## 7. Key Implementation Rules

- **Module encapsulation:** Routes import only from module `__init__.py` public APIs — never from internal files
- **Size limits:** Functions ≤30 lines (hard 50), Files ≤200 lines (hard 300)
- **Goldmine logic:** `score < 3.5 AND minInstalls >= 100,000`
- **No framework:** Pure vanilla JS, no React/Vue — DOM manipulation only
- **Tailwind CDN:** No build step — `https://cdn.tailwindcss.com?plugins=forms,container-queries` with inline config
- **Error handling:** All scraper/AI calls wrapped in try/except with graceful fallback states
