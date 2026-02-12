# APP SPEC: Goldmine Finder

## Agent-Oriented Implementation Specification

**VERSION:** 1.0
**STATUS:** Ready for Implementation
**LAST UPDATED:** 2026-01-31

---

## 1. PROJECT OVERVIEW

### Purpose

Build a web application that identifies "goldmine" market opportunities by finding Android apps with high install counts (>100K) but low ratings (<3.5 stars), then uses AI to analyze negative reviews and extract actionable pain points.

### Target Users

- Solo entrepreneurs seeking validated markets
- Indie developers looking for app ideas
- Product managers researching competitive opportunities

---

## 2. TECH STACK

| Component      | Technology              | Rationale                                      |
|----------------|-------------------------|------------------------------------------------|
| Backend        | Python 3.11+            | Required for gplay-scraper and Z.ai SDK        |
| Web Framework  | FastAPI                 | Async support, auto OpenAPI docs, type-safe    |
| Play Store Data| gplay-scraper           | Only viable option for Play Store data         |
| AI Provider    | Z.ai GLM 4.7            | Specified in PRD                               |
| Frontend       | Vanilla HTML/JS + htmx  | Minimal complexity, no build step              |
| CSS            | Tailwind CSS (CDN)      | Rapid styling, responsive                      |
| Persistence    | In-memory + file cache  | No DB required for v1                          |
| Task Queue     | asyncio                 | Built-in async sufficient for MVP              |

---

## 3. PROJECT STRUCTURE

```text
goldmine-finder/
├── src/
│   ├── __init__.py
│   ├── main.py                 # FastAPI app entry point
│   ├── config.py               # Settings, environment variables
│   ├── models.py               # Pydantic models for requests/responses
│   ├── services/
│   │   ├── __init__.py
│   │   ├── playstore.py        # gplay-scraper wrapper
│   │   ├── ai_analysis.py      # Z.ai GLM integration
│   │   └── scoring.py          # Opportunity score calculation
│   ├── api/
│   │   ├── __init__.py
│   │   ├── routes.py           # API route handlers
│   │   └── dependencies.py     # FastAPI dependencies
│   └── utils/
│       ├── __init__.py
│       ├── cache.py            # In-memory LRU cache
│       └── exporters.py        # CSV/JSON export functions
├── static/
│   ├── css/
│   │   └── styles.css          # Custom CSS overrides
│   └── js/
│       └── app.js              # Frontend logic
├── templates/
│   ├── base.html               # Base template
│   ├── index.html              # Search/results page
│   └── app_detail.html         # App detail page
├── tests/
│   ├── __init__.py
│   ├── test_playstore.py
│   ├── test_ai_analysis.py
│   └── test_scoring.py
├── pyproject.toml              # Project config
├── requirements.txt            # Dependencies
├── .env.example                # Environment template
└── README.md
```

---

## 4. DATA MODELS

### 4.1 App Metadata

```python
class AppMetadata(BaseModel):
    package_id: str              # Unique identifier
    title: str
    developer: str
    category: str
    rating: float                # 1.0 - 5.0
    installs: int                # Parsed from "100K+" format
    install_display: str         # Original display format
    review_count: int
    description: str
    icon_url: str
    screenshots: list[str]
    price: float                 # 0.0 for free
    content_rating: str
    updated: datetime | None
```

### 4.2 Review

```python
class Review(BaseModel):
    review_id: str
    package_id: str
    username: str
    text: str
    rating: int                  # 1-5
    thumbs_up: int
    date: datetime
    app_version: str | None
    developer_reply: str | None
    reply_date: datetime | None
```

### 4.3 Analysis Result

```python
class ComplaintTheme(BaseModel):
    theme: str                   # e.g., "Frequent crashes"
    category: str                # Bugs, UX, Pricing, Features, Performance
    frequency: float             # 0.0 - 1.0 (percentage)

class ExtractedQuote(BaseModel):
    text: str
    rating: int
    date: datetime
    category: str

class AnalysisResult(BaseModel):
    package_id: str
    analyzed_at: datetime
    reviews_analyzed: int
    complaint_themes: list[ComplaintTheme]  # Top 5
    category_breakdown: dict[str, float]     # Category -> percentage
    extracted_quotes: list[ExtractedQuote]   # 3-5 quotes
    confidence_score: float      # 0.0 - 1.0
    sentiment_score: float       # 0.0 - 1.0 (negative sentiment)
    opportunity_score: int       # 0 - 100
```

### 4.4 Search Filters

```python
class SearchFilters(BaseModel):
    keyword: str | None = None
    category: str | None = None
    developer: str | None = None
    max_rating: float | None = None      # e.g., 3.5 for <3.5
    min_installs: int | None = None      # e.g., 100000
    goldmine_only: bool = False          # One-click goldmine filter
    chart_type: str | None = None        # "top_free", "top_paid", "trending"
```

---

## 5. API ENDPOINTS

### 5.1 Search & Discovery

```text
GET  /api/search
     Query params: q (keyword), category, developer, chart
     Returns: list[AppMetadata]

GET  /api/categories
     Returns: list[str]  # All Play Store categories
```

### 5.2 Filtering & Scoring

```text
POST /api/filter
     Body: SearchFilters
     Returns: list[AppMetadata] with opportunity_score

GET  /api/app/{package_id}
     Returns: AppMetadata + basic stats
```

### 5.3 Review Analysis

```text
GET  /api/app/{package_id}/reviews
     Query params: limit (default 100), min_score (default 1), max_score (default 2)
     Returns: list[Review]

POST /api/app/{package_id}/analyze
     Body: { review_limit?: int }
     Returns: AnalysisResult
     Background task for long-running analysis
```

### 5.4 Export

```text
GET  /api/export/csv
     Query params: package_ids (comma-separated)
     Returns: CSV file download

GET  /api/export/json
     Query params: package_ids (comma-separated)
     Returns: JSON file download
```

### 5.5 Saved Searches

```text
GET  /api/saved-searches
     Returns: list[SavedSearch]

POST /api/saved-searches
     Body: { name: str, filters: SearchFilters }
     Returns: SavedSearch

DELETE /api/saved-searches/{id}
     Returns: 204 No Content
```

---

## 6. SERVICE LAYERS

### 6.1 PlayStore Service (`services/playstore.py`)

**Responsibilities:**

- Wrap gplay-scraper library
- Parse install strings ("100K+" → 100000)
- Handle rate limiting and errors
- Cache results

**Key Methods:**

```python
async def search_apps(keyword: str, limit: int = 100) -> list[AppMetadata]
async def get_app_details(package_id: str) -> AppMetadata
async def get_reviews(package_id: str, limit: int = 100,
                      min_score: int = 1, max_score: int = 2) -> list[Review]
async def get_category_apps(category: str, limit: int = 100) -> list[AppMetadata]
async def get_developer_apps(developer: str) -> list[AppMetadata]
async def get_chart(chart_type: str) -> list[AppMetadata]
```

### 6.2 AI Analysis Service (`services/ai_analysis.py`)

**Responsibilities:**

- Call Z.ai GLM 4.7 API
- Parse and structure AI responses
- Handle API errors and retries
- Calculate confidence scores

**Key Methods:**

```python
async def analyze_complaints(reviews: list[Review]) -> AnalysisResult
async def extract_themes(reviews: list[Review]) -> list[ComplaintTheme]
async def categorize_complaints(reviews: list[Review]) -> dict[str, float]
async def extract_quotes(reviews: list[Review], themes: list[ComplaintTheme]) -> list[ExtractedQuote]
def calculate_confidence(review_count: int, theme_diversity: int) -> float
```

**Prompt Template for AI:**

```text
Analyze these {review_count} negative reviews (1-2 stars) for {app_name}.
Return JSON with:
1. top_5_themes: array of {theme, category, frequency_percent}
2. category_breakdown: {Bugs, UX, Pricing, Features, Performance} with percentages
3. top_quotes: array of {text, category} - 3-5 most illustrative quotes

Categories:
- Bugs: crashes, errors, broken features
- UX: confusing, slow, complex interface
- Pricing: expensive, ads, hidden costs
- Features: missing or requested features
- Performance: battery drain, data usage, lag

Reviews:
{reviews_text}
```

### 6.3 Scoring Service (`services/scoring.py`)

**Responsibilities:**

- Calculate opportunity score (0-100)
- Rank apps by opportunity

**Opportunity Score Formula:**

```python
def calculate_opportunity_score(app: AppMetadata, analysis: AnalysisResult | None) -> int:
    # Install volume (30%): log scale, higher = better
    install_score = min(100, log10(app.installs) / log10(10_000_000) * 100)

    # Rating inverse (30%): lower = better
    rating_score = (5.0 - app.rating) / 4.0 * 100

    # Negative sentiment (20%): from analysis if available
    sentiment_score = analysis.sentiment_score * 100 if analysis else 50

    # Review recency (20%): more recent activity = better
    recency_score = calculate_recency_score(app.review_count, app.updated)

    return int(install_score * 0.3 +
               rating_score * 0.3 +
               sentiment_score * 0.2 +
               recency_score * 0.2)
```

---

## 7. FRONTEND COMPONENTS

### 7.1 Pages

**index.html** - Main search/results page

- Search bar (keyword, category dropdown, developer input)
- Filter panel (rating slider, install presets, goldmine toggle)
- Results table (sortable columns)
- Export buttons
- Saved searches sidebar

**app_detail.html** - App detail page

- App header (icon, title, stats)
- Opportunity score prominent display
- Complaint themes summary cards
- Category breakdown chart (simple bar using CSS)
- Extracted quotes section
- Negative reviews feed
- Export options

### 7.2 UI Components (htmx + hyperscript or vanilla JS)

- **Filter Panel:** Collapsible, live filter updates
- **Results Table:** Sortable, pagination
- **Goldmine Toggle:** One-click button with visual indicator
- **Progress Indicator:** For long-running analysis
- **Export Buttons:** Simple file download triggers

### 7.3 Styling (Tailwind CSS)

- Mobile-first responsive
- Clean, minimal interface
- Color coding: red (low rating), green (high opportunity)
- Dark mode support

---

## 8. CACHING STRATEGY

### 8.1 In-Memory Cache (LRU)

```python
from functools import lru_cache

# Cache app details for 1 hour
@lru_cache(maxsize=1000)
async def get_app_details_cached(package_id: str) -> AppMetadata:
    # ... fetch data
```

### 8.2 File Cache (Optional)

- Save analysis results to `cache/` directory
- Use for persistence across restarts
- TTL: 24 hours for analysis, 1 hour for metadata

---

## 9. ERROR HANDLING

| Scenario                | Handler                        | User Response                                |
|-------------------------|--------------------------------|----------------------------------------------|
| Play Store rate limit   | Retry with exponential backoff | "Retrying... (attempt X/Y)"                  |
| AI API unavailable      | Fall back to basic analysis    | "AI unavailable, showing basic stats"        |
| No search results       | Return empty list              | "No results found. Try different filters."    |
| Invalid package ID      | Return 404                     | "App not found"                              |
| Timeout                 | Return partial results         | "Analysis incomplete. Some data missing."     |

---

## 10. IMPLEMENTATION PHASES

### Phase 1: Foundation (MVP)

**Goal:** Basic search and filter without AI

- [ ] Project setup, dependencies
- [ ] FastAPI app structure
- [ ] PlayStore service (search, details, reviews)
- [ ] Basic API endpoints (/search, /filter, /app/{id})
- [ ] Simple frontend (search + results table)
- [ ] Install/rating filters (no AI yet)

**Success:** Can search apps and filter by rating/installs

### Phase 2: AI Integration

**Goal:** Analyze negative reviews

- [ ] Z.ai SDK integration
- [ ] AI analysis service
- [ ] /analyze endpoint with background task
- [ ] Complaint themes display
- [ ] Confidence scoring

**Success:** Can view AI-summarized complaint themes

### Phase 3: Scoring & Ranking

**Goal:** Opportunity scoring

- [ ] Scoring service implementation
- [ ] Opportunity score calculation
- [ ] Goldmine filter one-click
- [ ] Sort by opportunity score
- [ ] Visual indicators for top opportunities

**Success:** Goldmine filter works, results ranked by score

### Phase 4: Export & UI Polish

**Goal:** Complete user experience

- [ ] CSV/JSON export endpoints
- [ ] Saved searches (file-based storage)
- [ ] App detail page
- [ ] Progress indicators
- [ ] Responsive design polish

**Success:** Complete workflows as defined in PRD

### Phase 5: Testing & Documentation

**Goal:** Production readiness

- [ ] Unit tests for services
- [ ] Integration tests for API
- [ ] README with setup instructions
- [ ] Environment configuration

**Success:** Deployable application

---

## 11. DEPENDENCIES

### requirements.txt

```text
fastapi>=0.104.0
uvicorn[standard]>=0.24.0
pydantic>=2.5.0
gplay-scraper>=1.0.0
zhipuai>=2.0.0  # Z.ai SDK
httpx>=0.25.0
python-dotenv>=1.0.0
```

### Development Dependencies

```text
pytest>=7.4.0
pytest-asyncio>=0.21.0
black>=23.0.0
ruff>=0.1.0
```

---

## 12. ENVIRONMENT VARIABLES

### .env.example

```text
# Z.ai API Key
ZAI_API_KEY=your_api_key_here

# Server Configuration
HOST=0.0.0.0
PORT=8000
DEBUG=false

# Cache Configuration
CACHE_TTL=3600
MAX_CACHE_SIZE=1000

# Rate Limiting
PLAY_STORE_RATE_LIMIT=10  # requests per second
AI_RATE_LIMIT=5  # requests per second
```

---

## 13. ACCEPTANCE CRITERIA SUMMARY

### Must Have (MVP)

- [ ] Search Play Store apps by keyword/category/developer
- [ ] Filter by rating and install count
- [ ] Display negative reviews (1-2 stars)
- [ ] Basic web UI

### Should Have (Core Value)

- [ ] AI analysis of complaint themes
- [ ] Opportunity scoring
- [ ] One-click goldmine filter
- [ ] Export to CSV/JSON

### Nice to Have (Polish)

- [ ] Saved searches
- [ ] Progress indicators
- [ ] Responsive mobile design
- [ ] Dark mode

---

## 14. NOTES FOR CODING AGENTS

1. **Start with Phase 1** - Get the data flow working first
2. **Use type hints** - Pydantic models are already defined
3. **Keep it simple** - No database, no auth, no complex state
4. **Handle external API failures gracefully** - Both Play Store and AI can fail
5. **Cache aggressively** - Reduce external API calls
6. **Test with real apps** - Use popular apps with bad ratings for validation

---

## END OF APP SPEC
