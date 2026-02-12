# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

**AppGoldMiner** — A Flask web app that helps entrepreneurs discover market opportunities by identifying Android apps with proven demand (>100K installs) but dissatisfied users (<3.5 star ratings). These "goldmines" represent validated problems waiting for better solutions.

## Commands

```bash
# Run development server (port 5000)
python run.py

# Run all tests
python -m pytest

# Run specific test file
python -m pytest tests/test_routes.py

# Run specific test
python -m pytest tests/test_routes.py::test_home_returns_200

# Install dependencies
pip install -r requirements.txt

# Full workflow (install → test → run)
./run_app.sh
```

## Architecture: Domain-Driven Modular Monolith

This project follows a **Modular Monolith** pattern partitioned by bounded contexts. See the global CLAUDE.md for the full pattern specification.

```text
src/
├── app/                    # Level 2: Orchestration
│   ├── __init__.py         # Flask app factory, blueprint registration
│   ├── config.py           # Environment-based configuration
│   ├── routes/             # HTTP route handlers (thin controllers)
│   └── templates/          # Jinja2 templates (base.html, home.html, etc.)
│
├── core/                   # Level 0: Generic utilities (NO business logic)
│   ├── network/            # External API clients (scraper_client, ai_client)
│   └── utils/              # Pure functions (formatting, goldmine detection, cache)
│
└── modules/                # Level 1: Bounded Contexts
    ├── search/             # "Search" capability
    │   ├── data/           # DTOs (AppCardDTO)
    │   ├── logic/          # Business logic (search_service, sort)
    │   └── __init__.py     # PUBLIC API: search_apps, sort_results, AppCardDTO
    │
    ├── analysis/           # "Analysis" capability
    │   ├── data/           # DTOs (AppDTO, ReviewDTO)
    │   └── logic/          # Services (detail_service, review_service, summary_service)
    │
    └── export/             # "Export" capability
        └── logic/          # CSV builder
```

### Key Patterns

- **Module Encapsulation**: External modules import via `__init__.py` public API only. Never import internal files directly.
- **DTOs**: Data Transfer Objects (`*_dto.py`) define the contract between layers.
- **Services**: Business logic lives in `logic/*_service.py` files.
- **Template Helpers**: Core utilities are registered as Jinja globals in `app/__init__.py`.

## Routes

| Route | Handler | Purpose |
| --- | --- | --- |
| `GET /` | home.home_page | Landing page with search box |
| `GET /search?q=keyword` | search.search_page | Search results (SSR) |
| `GET /api/search` | search.api_search | JSON API with pagination/sorting |
| `GET /app/<app_id>` | detail.app_detail | App detail with negative reviews |
| `GET /api/export` | export.export_csv | CSV download |

## External Integrations

### Google Play Scraper (`google_play_scraper`)

- `src/core/network/scraper_client.py`
- Search apps, get details, fetch reviews
- No official Play Store API exists — scraper is standard approach

### Z.ai AI Client (OpenAI-compatible)

- `src/core/network/ai_client.py`
- Uses OpenAI SDK pointing to Z.ai's GLM-4 endpoint
- Generates summaries of negative reviews and extracts pain points
- Config: `ZAI_API_KEY`, `ZAI_BASE_URL` in `.env`

## Configuration

Environment variables (see `.env`):

- `FLASK_SECRET_KEY` — Session secret
- `ZAI_API_KEY` — Z.ai API key
- `ZAI_BASE_URL` — Default: `https://open.bigmodel.cn/api/paas/v4`
- `ZAI_MODEL` — Default: `glm-4`

## "Goldmine" Logic

An app is a **goldmine** if:

- Rating < 3.5 stars AND
- Installs >= 100,000

This is the core business value proposition — identifying validated market opportunities.

## Testing

- **Unit tests**: Co-located in `src/modules/*/tests/` and `src/core/utils/tests/`
- **Integration tests**: In `tests/` directory
- **Fixtures**: `tests/conftest.py` provides Flask test client
- **Mocking**: Mock `scraper_search` for tests that would hit Play Store
