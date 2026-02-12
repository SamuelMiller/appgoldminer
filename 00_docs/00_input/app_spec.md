# Stitch Specification

## App Name: AppGoldMiner

## Product Ethos & System Logic

**Core Purpose:** Help entrepreneurs discover validated market opportunities by identifying Android apps with proven demand (>100K installs) but dissatisfied users (<3.5 star ratings). The system surfaces "goldmine" opportunities where existing solutions are failing.

**Primary UX Standout:** The system must prioritize **Speed of Discovery**. Every interaction should move the user toward identifying a viable market opportunity within 2 minutes. The interface must minimize cognitive load—entrepreneurs should scan results, not study them.

**Design System Foundation:** Playful Explorer Dashboard — blend **whimsical warmth** with professional utility. Think "treasure map meets modern SaaS" — approachable illustrations, rounded typography, and a warm color palette that makes market discovery feel like an adventure rather than a chore.

---

## Information Architecture (The Sitemap)

Generate a multi-screen flow for the following pages, focusing on their functional purpose and behavioral requirements:

---

### **Screen 1: Search Dashboard (Home)**

**Purpose:** Immediate entry point for market discovery

**Core Behaviors:** Should allow for:

- Single-input keyword search (no advanced filters to reduce friction)
- Instant visual feedback on what the system is searching for

**UX Intent:** Use **Progressive Disclosure** to keep the initial view clean. The search box should be the hero element—centered, prominent, with placeholder text that educates ("e.g., 'PDF scanner', 'fitness tracker'"). Show search history or trending categories as subtle suggestions below.

**Layout:**

- Centered search bar (hero treatment)
- Subtle "How it works" one-liner below
- Recent searches or popular categories as secondary CTAs

---

### **Screen 2: Search Results Grid**

**Purpose:** Rapid scanning and triage of potential opportunities

**Workflow:** This page is the destination immediately after user submits a search query on Screen 1.

**Feature Behavior:** Needs a **Goldmine Filter Toggle** that is always visible and one-click accessible. When activated, non-goldmine apps should gray out or collapse, leaving only high-potential opportunities visible.

**Key Elements:**

- **App Cards:** Display app icon, name, developer, rating (prominent star visualization), install count, review count
- **Goldmine Badge:** Visual indicator (icon + color) when app meets criteria: <3.5 stars AND >100K installs
- **Sort Controls:** "Worst Rated First," "Most Installed," "Most Reviewed"
- **Export CTA:** CSV export button in header

**UX Intent:** Use **Skeleton Screens** during loading states—show card placeholders with shimmer animation to set expectations for content density.

**Responsive Intent:**

- **Mobile:** Single-column cards, tap to expand details
- **Desktop:** 3-4 column grid, hover states reveal quick stats

---

### **Screen 3: App Detail View**

**Purpose:** Deep-dive into user pain points for a specific opportunity

**Workflow:** This page is the destination after user clicks an app card on Screen 2.

**Feature Behavior:** Needs a **Feedback Loop** where the system immediately displays negative reviews (1-2 star) in reverse chronological order. The most recent complaints appear first—this is the actionable intelligence the entrepreneur needs.

**Key Elements:**

- **App Header:** Icon, name, developer, rating (large), install count, review count
- **Goldmine Status:** Prominent banner if qualifies (<3.5 stars + >100K installs)
- **Negative Reviews Feed:** Last 20 reviews with 1-2 stars
  - Review text (full, expandable if long)
  - Star rating (visual)
  - Date posted
  - User avatar (anonymous placeholder)
- **Back Button:** Clear navigation to return to results

**UX Intent:** Use **Infinite Scroll** or pagination for reviews—don't overwhelm with 200+ reviews at once. Show 10 initially, lazy-load more as user scrolls.

**Layout:**

- **Mobile:** Stacked vertical layout—app info top, reviews below
- **Desktop:** Split view—app info left (sticky), reviews right (scrollable)

---

## Global Behaviors & Responsive Logic

**The "Why" Behind Features:** We include **one-click Goldmine Filter** because our users are often **time-constrained entrepreneurs** who need to **quickly eliminate noise** and focus only on high-potential opportunities. The filter eliminates 90% of non-viable results instantly.

**State Requirements:**

- **Empty States:** When no results match search, show educational empty state: "No goldmines found for '[keyword]'. Try broader terms like 'scanner' instead of 'PDF scanner pro'."
- **Loading States:** Skeleton screens for app cards and review cards (shimmer animation)
- **Error States:** Graceful degradation if Play Store data unavailable—show "Data temporarily unavailable" with retry option

**Responsive Intent:**

- **On Mobile:** Prioritize **Thumb-Driven Reachability**—place Goldmine Filter toggle and Export button in bottom navigation or easy-tap zones. Minimize scrolling required to take action.
- **On Desktop:** Utilize **Horizontal Space** for Side-by-Side Comparisons—consider allowing users to select 2-3 apps and view their negative reviews in adjacent columns for comparison shopping.

---

## Design Directives for Stitch

1. **Color Palette (Warm & Playful):**
   - **Goldmine Badge:** Warm amber/gold (#FFB84D or #F59E0B) with sparkly accent
   - **Low Ratings:** Soft coral/tangerine (#FF8A6B or #F87171) — friendly warning, not alarming
   - **Success/Positive:** Minty fresh green (#6EE7B7 or #34D399)
   - **Backgrounds:** Creamy off-white (#FEFCE8 or #FFFBEB) for warmth
   - **Accents:** Periwinkle (#A5B4FC) and lavender (#C4B5FD) for depth
   - **Non-goldmine (dimmed):** Muted sandy beige (#D6D3D1)

2. **Typography (Friendly & Round):**
   - **Headings:** `Nunito` or `Quicksand` — rounded sans-serif with personality
   - **Body Text:** `Poppins` or `Nunito` — highly readable with subtle warmth
   - **Numbers (ratings/installs):** `Poppins` with slightly bolder weight for emphasis
   - **Review Text:** Line-height 1.6 for comfortable reading; soft color (#4B5563)
   - **Playful Touch:** Use a quirky font like `Fredoka One` or `Baloo 2` sparingly for "Goldmine!" celebrations

3. **Iconography (Illustrated & Friendly):**
   - **Goldmine Badge:** Sparkly gem or treasure chest icon with subtle glow animation
   - **Star Ratings:** Rounded, friendly stars (not sharp/industrial) with subtle bounce on hover
   - **Search Icon:** Magnifying glass with cute handle detailing
   - **Export Action:** Download arrow with playful feathering
   - **Filter Toggle:** Cheerful switch with smooth, satisfying click feel
   - **Empty States:** Illustrated treasure map or prospector character (tasteful, not cartoonish)

4. **Micro-interactions (Delightful & Bouncy):**
   - **Card Hover:** Gentle lift with soft shadow + tiny wiggle/bounce (0.2s spring easing)
   - **Goldmine Discovery:** When filter reveals goldmines, subtle "sparkle" burst animation
   - **Toggle Switch:** Satisfying snap with small "ding" visual feedback
   - **Button Press:** Subtle scale down (0.95) + ripple with warm accent color
   - **Loading States:** Animated prospector character panning for gold OR playful shimmer with bouncing dots
   - **Card Reveal:** Staggered entrance animation (150ms delay between cards) with fade + slide-up
   - **Success States:** Confetti-style micro-burst when exporting or finding goldmines

---

## Notes for Stitch Generation

- Focus on **Data Density** over minimal whitespace—entrepreneurs want to see lots of apps at once
- Make the **Goldmine Filter** the most prominent interactive element after the search bar
- Negative reviews are the **core value proposition**—give them visual weight and readability
- The Export feature (CSV) should be discoverable but not compete with primary flows

---

## TECHNICAL CONSTRAINTS

Backend: Python with the Flask web framework.

Templating: Jinja2 to render HTML and loop over a list of app items (apps), generating repeated card components.

Frontend: pure vanilla HTML, modern tailwind and css, modern JavaScript with no frontend framework.

### Required Libraries & SDKs

**Google Play Store Data Access:**

- **Library:** gplay-scraper (Python)
- **Documentation:** <https://github.com/Mohammedcha/gplay-scraper>
- **Purpose:** Fetch app metadata and reviews from Google Play Store
- **Reason:** No official Play Store API available; scraper is standard approach

**AI/LLM Integration:**

- **Provider:** Z.ai
- **Model:** GLM 4.7
- **SDK:** Python SDK
- **Documentation:** <https://docs.z.ai/guides/develop/python/introduction>
- **Purpose:** Generate summaries of negative reviews, categorize complaints
- **API Key:** ZAI_API_KEY (stored in environment variable .env at project root). Use this temporary API key for testing: ZAI_API_KEY=45dec2f8258544709b7dae111e19e028.r5MYL21yplS69SvP
