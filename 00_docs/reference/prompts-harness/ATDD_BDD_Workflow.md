# Autonomous Coding: Operationalizing ATDD and BDD

This document outlines the methodology used in this autonomous coding project, specifically how it operationalizes Acceptance Test-Driven Development (ATDD) and Behavior-Driven Development (BDD) for AI agents.

## 1. The Core Concept

In traditional software development, TDD and BDD are disciplines enforced by human culture. In this autonomous workflow, these methodologies are enforced by **data structures**.

The bridge between the abstract requirements (`app_spec.txt`) and the concrete code is a JSON file (`feature_list.json`). This file acts as the "nervous system" of the project, dictating exactly what the agent builds, when it builds it, and how it verifies success.

## 2. Behavior-Driven Development (BDD)

**The "What"**

We use BDD to define the interface and user experience before any code is written. This is captured in the `feature_list.json` format.

### Key Characteristics

* **User-Centric:** Features are described from the user's perspective (e.g., "User can start a new conversation"), not the developer's perspective ("Create Conversation class").
* **Black Box Steps:** The testing steps describe interactions with the UI (clicks, typing, reading text). They ignore internal implementation details.
  * *Example:* "Click 'New Chat' button" is valid. "Call `initChat()` function" is invalid.
* **Implementation Agnostic:** Because the steps are behavioral, the coding agent is free to refactor the backend (e.g., switching from Node.js to Python) as long as the UI behavior remains consistent.

## 3. Acceptance Test-Driven Development (ATDD)

**The "When"**

We use ATDD to enforce the development lifecycle. The agent is mechanically prevented from building features until a test case exists for them.

### The Workflow Loop

1. **Red (Write Test):** The `Initializer Agent` generates the `feature_list.json`. All features start with `"passes": false`. This represents the "Red" state in TDD.
2. **Green (Make it Work):** The `Coding Agent` selects a the highest priority failing feature (where `passes: false` and dependencies are met). It writes *only* enough code to satisfy the specific steps defined in that feature.
3. **Verify (The Test):** A testing agent (using tools like Chrome Dev Tools MCP or Playwright MCP) executes the steps literally.
    * If the steps fail (e.g., button not found), the Coder must fix it.
    * If the steps pass, the status is updated to `"passes": true`.

## 4. How to Reproduce This Approach

To implement this workflow in your own AI-driven projects, follow these steps:

### Step 1: The Specification (`app_spec.txt`)

Write a comprehensive text document describing your application. Include:

* Core features
* Tech stack
* UI layout
* Database schema

### Step 2: The Initializer Prompt

Create a prompt for your AI agent that forces the creation of the "Contract" (the JSON list).

* **Constraint:** Must generate a JSON list of features.
* **Constraint:** Each feature must have `steps` (BDD).
* **Constraint:** Each feature must have a `passes` boolean (ATDD).
* **Constraint:** Enforce `depends_on` logic to handle complexity.

### Step 3: The JSON Structure

Ensure your agent generates a file following this schema ("depends_on" key is optional depending upon context):

```json
[
  {
    "id": "unique-id",
    "description": "High-level user story",
    "steps": [
      "Step 1: Action",
      "Step 2: Action",
      "Step 3: Verification"
    ],
    "depends_on": ["previous-feature-id"],
    "passes": false
  }
]
```

### Step 4: The Execution Loop

Run your coding agents with the following logic:

1. **Read** `feature_list.json`.
2. **Find** the first item where `passes` is `false` and all `depends_on` IDs are `true`.
3. **Read** the `steps` for that item.
4. **Write Code** to satisfy those specific steps.
5. **Test** (Manually or via a secondary agent running Playwright MCP).
6. **Update** `feature_list.json` to `true` upon success.

By strictly adhering to this JSON contract, you prevent "agent drift" and ensure that every line of code serves a specific, verified user requirement.
