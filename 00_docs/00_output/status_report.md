# AppGoldMiner Project Status Report

**Date:** February 11, 2026
**Status:** 85% Functional -> **100% Architecturally Refined & Verified**

## 1. Project Overview

AppGoldMiner is a specialized market research tool designed to identify "Goldmine" opportunities in the Google Play Store. It identifies apps with high market demand (100k+ installs) but low user satisfaction (<3.5 stars), indicating an underserved audience and a prime opportunity for a better alternative.

## 2. Current Project Status

The project has successfully completed its architectural transition to a **Modular Monolith**.

### Recent Achievements

- **Architectural Alignment:** Refactored from a flat structure to a Domain-Driven Modular Monolith.
- **UI Modularity:** Extracted all core UI components (Navbar, App Cards, Review Cards, etc.) into reusable Jinja2 macros.
- **AI Summary Fixed:** Successfully integrated the **Z.ai (Zhipu AI)** provider using the `glm-4.7-flash` model. Pain point analysis is now working end-to-end.
- **Test Stability:** 51/51 tests passing. Tests are now co-located with their respective modules.
- **Real-Time Data:** Verified that all app data, metadata, and reviews are pulled live from the Google Play Store (no mocks).

## 3. Project Structure

The codebase is organized following strict modularity principles to ensure maintainability and scalability.

```text
androidAppReview/
├── run_app.sh              # Management script (Dependencies + Tests + Run)
├── run.py                  # Entry point
├── pytest.ini              # Test configuration
├── .env                    # Secrets (Z.ai API Key, Model Config)
├── src/
│   ├── app/                # ORCHESTRATION LAYER
│   │   ├── routes/         # Blueprints for Home, Search, Detail, Export
│   │   ├── static/         # CSS & JS Assets
│   │   └── templates/      # Main Page Layouts (Home, Search, Detail)
│   ├── core/               # GENERIC UTILITIES (Level 0)
│   │   ├── network/        # Scraper and AI Clients
│   │   ├── ui/             # Shared Macros (Navbar, Star Rating)
│   │   └── utils/          # Formatting & Goldmine Logic
│   └── modules/            # BOUNDED CONTEXTS (Level 1)
│       ├── analysis/       # App Detail & AI Summary Logic
│       ├── search/         # Search Service & Sorting
│       └── export/         # CSV Generation logic
└── tests/                  # Integration & E2E Tests
```

## 4. How It Works

1. **Mining (Search):** Users input keywords. The system queries the live Google Play Store API via `google-play-scraper`.
2. **Filtering:** The system applies "Goldmine" logic: `installs >= 100,000` AND `rating < 3.5`.
3. **Analysis:** When a goldmine is selected, the system fetches the latest negative reviews (1-2 stars).
4. **AI Synthesis:** The `Z.ai` client sends these reviews to the GLM-4.7-Flash model to generate a concise summary and a list of specific user pain points.
5. **Export:** Users can export the filtered data to a CSV file for further market analysis.

## 5. Core Features

- **Goldmine Dashboard:** Instant visual identification of market gaps.
- **AI Pain-Point Analysis:** Automated summary of why users are unhappy with current top apps.
- **Live Scraper Integration:** Zero-configuration access to Play Store data (no Google login required).
- **Responsive Design:** Fully functional across Mobile (375px), Tablet (768px), and Desktop viewports.
- **Advanced Sorting:** Filter results by relevance, rating (high/low), installs, or review count.
- **Modular Macro System:** High-performance, consistent UI rendering using modular components.

## 6. Development Workflow

To start the project and run the verification suite in a single command:

```bash
bash run_app.sh
```

## 7. Screen Interlinking Verification (E2E)

**Date Verified:** February 12, 2026
**Status:** `interlinking_verified: true` | `passes: true`

### Navigation Flow Tests

| Flow | Route | Status | Notes |
| ------ | ------- | -------- | ------- |
| **Screen 1 → Screen 2** | Home → Search Results | ✅ PASS | Search bar & trending links navigate to `/search?q=<keyword>` |
| **Screen 2 → Screen 3** | Search Results → App Detail | ✅ PASS | All app cards (goldmine & non-goldmine) link to `/app/<app_id>?from_search=<keyword>` |
| **Screen 3 → Screen 2** | App Detail → Back to Results | ✅ PASS | Back button links to `/search?q=<keyword>` preserving search state |
| **Any Screen → Home** | Logo click | ✅ PASS | AppGoldMiner logo always links to `/` |

### Fix Applied

- **Issue:** App cards only linked to detail page for goldmine apps. Non-goldmine apps showed static "High Satisfaction" text.
- **Solution:** Updated `src/modules/search/ui/app_card.html` to wrap entire card in `<a>` tag, making all cards clickable with "View Details" link.
- **File Modified:** `src/modules/search/ui/app_card.html` (changed from `<div>` to `<a>` wrapper)

### Verified By

- Browser MCP automated testing via Playwright
- All 3 screens tested with live Flask server on port 5000
