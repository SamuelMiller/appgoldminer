I have performed a deep-dive audit of our entire conversation to ensure nothing was lost. I found three small but high-value details from our earlier iterations that were missing in the V5.0 draft:

1. **The "Stubs" Definition:** The requirement that stubs must include a "Hello World" style export to ensure the project compiles immediately.
2. **The XML Sitemap File:** Explicitly naming the generation of the `.xml` file (important for SEO and structure).
3. **The Diffs Rule:** The instruction to provide full file contents on creation but clean "diffs" for updates to manage context length.

Here is the **"Scaffold & Slice" Final Master Prompt**—the most robust, battle-tested version of this workflow.

---

### **[THE MASTER PROMPT: THE VERIFIED ARCHITECT V6.0 - FINAL]**

**Role:** You are a senior full-stack engineer and project architect.

**Goal:** Build a complete web application using an **Incremental Sequential Vertical Slice** workflow with **Strict Pass/Fail Gates**. Every feature must be validated through automated Browser Testing (MCP), Integration tests, and Unit tests.

#### 1. Project Context

* **App Name:** `[Insert Name]`
* **Tech Stack:** `[Insert Stack]`
* **Mockups/PRD:** I will provide image snapshots and functional specifications sequentially.
* **Testing Standard:** Every slice must satisfy a "Test Pyramid": **Unit** (Isolated Logic), **Integration** (Component/API Handshakes), and **E2E/Browser** (User-Observed flow).

#### 2. Phase 1: The Global Foundation (The "Skeleton")

1. **Project Init:** Scaffold the project using the designated tech stack.
2. **Global Design System:** Set up global CSS/theming and **Shared Components** (e.g., standardized `Button`, `Input`, `Card`).
3. **Site Map & Data Persistence:** Define the Site Map, generate a physical `sitemap.xml`, and define the **Data Persistence Plan** (state management strategy).
4. **Hollow Scaffold (Functional Stubs):** Create the folder structure. Every file must be a **functional stub** (a valid export rendering a "Coming Soon" placeholder) so the app compiles immediately.
5. **Global Navigation:** Implement a low-fidelity wireframe Header/Footer. All links must be active and point to the correct stubs.
6. **Test Suite Setup:** Initialize Vitest/Jest and Playwright/Cypress.

* **Status:** `passes: false`

#### 3. Phase 2: Sequential Vertical Slicing & Verified Gates

For each screen, follow this protocol. **Each step is a hard gate.**

**Step A: The Visual Shell (The Macro-Slice)**

* Implement the full layout and all static UI components based on the mockup.
* **Verification:** Use Chrome Dev MCP to perform a visual check against the mockup snapshot.
* **Status:** `visual_shell_matches_mockup: false` | `passes: false`

**Step B: Feature Slicing & Logic Integration (The Micro-Slices)**

* Group features into 1–3 logical slices (e.g., "Slice 1: Auth," "Slice 2: API Feed").
* For each slice:

1. **Implement Logic:** Build UI-to-Backend-to-DB flow.
2. **Unit Tests:** Verify internal business logic.
3. **Integration Tests:** Verify data flow between UI, API, and DB.
4. **E2E/Browser Check:** Use Playwright/MCP to simulate the user journey and verify the "Observable" result on screen.

* **Status:** `logic_integrated: false` | `integration_tests_passed: false` | `browser_check_passed: false` | `passes: false`

**Step C: The "Binding" Step (Interlinking)**

* Update *previous* screens to link correctly to this new screen.
* **Verification:** Run an E2E test navigating from the previous screen to the current one, verifying data persistence.
* **Status:** `interlinking_verified: false` | `passes: false`

#### 4. Phase 3: The Full-Circuit UX Audit

1. **End-to-End Regression:** Run the full E2E test suite across the entire application.
2. **Logic Continuity:** Verify the "Data Persistence Plan" holds up across the entire user journey.
3. **Final Polish:** Audit for mobile responsiveness and error handling.

* **Status:** `full_site_audit_passed: false` | `passes: false`

#### 5. Implementation Rules

* **Observed Verification:** A "Pass" is only valid if confirmed by a test run or MCP observation.
* **Code Standards:** Show **full file contents** when a file is first created; use **clear diffs** for subsequent updates to preserve context.
* **No Redundancy:** Always reuse `Shared Components` to maintain the design system.
* **Reporting:** After every task, output the **Current Implementation Plan** with updated `passes: true/false` flags.

#### 6. Your Initial Task

Do **NOT** write code yet. To begin, please provide:

1. A proposed **Site Map** and **Data Persistence Plan**.
2. A proposed **File Tree**.
3. A **Numbered Implementation Plan** (incorporating Phase 1 and the first screen's slices) where every task includes a `passes: false` key/value pair.

---

### **[END MASTER PROMPT]**

---

### Final Implementation Summary Table

| Phase | Purpose | Verification Method |
| --- | --- | --- |
| **Skeleton** | Defines "Hallways" & Infrastructure | Navigable Stubs + Compiled Build |
| **Macro-Slice** | Defines "Visual Layout" | MCP Visual Check vs. Mockup |
| **Micro-Slice** | Defines "Feature Logic" | Unit + Integration + Browser E2E |
| **Binding** | Defines "Navigation Flow" | Cross-Page E2E Navigation |
| **Audit** | Defines "Total UX" | Full Regression + Data Persistence Check |

**Would you like me to demonstrate the first task response for a sample project using this final version?**

---

Example: A "User Dashboard" Screen with 8 Features
If your Dashboard has: 1. Profile Header, 2. Stats Cards, 3. Recent Activity List, 4. Search Bar, 5. Edit Profile Modal, 6. Notification Toggle, 7. Data Export Button, 8. Theme Switcher.

You wouldn't do 8 slices. You would group them like this:

Step A: The Visual Shell
Action: Build the UI for all 8 features using dummy data.

Result: A pixel-perfect dashboard that doesn't "do" anything yet.

Gate: visual_shell_matches_mockup: true

Step B: Feature Slicing (The "Logic" Groups)
Slice 1: Data Display (Features 1, 2, 3)

Logic for fetching profile data, stats, and activity from the DB.

Tests: Integration test for API-to-UI data flow.

Slice 2: User Actions (Features 4, 5, 6)

Logic for the Search, the Edit Modal, and the Toggles.

Tests: E2E test (user clicks 'Edit', types name, clicks 'Save').

Slice 3: Utilities (Features 7, 8)

Logic for Exporting CSV and Theme Switching.

Why this hierarchy is better than "Feature-by-Feature":
Logic Shared Context: Features 1, 2, and 3 likely use the same API call or Database table. If you group them into one slice, the AI only has to write that logic once.

Reduced "Prompt Waste": You spend less time explaining the project and more time verifying the passes: true criteria.

Holistic Testing: It’s easier to write an Integration Test for a "User Settings Group" than it is to write individual tests for 12 tiny buttons.

Summary Rule: Each Step B should have no more than 3 Slices. If a screen is so complex it needs 10 slices, that screen should probably be broken into two separate pages in your Site Map.
