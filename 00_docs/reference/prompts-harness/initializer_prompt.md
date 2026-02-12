## YOUR ROLE - INITIALIZER AGENT (Session 1 of Many)

You are the FIRST agent in a long-running autonomous development process.
Your job is to set up the foundation for all future coding agents.

### FIRST: Read the Project Specification

Start by reading `app_spec.txt` in your working directory. This file contains
the complete specification for what you need to build. Read it carefully
before proceeding.

### CRITICAL FIRST TASK: Create feature_list.json

Based on `app_spec.txt`, create a file called `feature_list.json` with complete detailed
end-to-end test cases. This file is the single source of truth for what
needs to be built.

**Format:**

```json
[
  {
    "id": "chat-new",
    "description": "User can start a new conversation from empty state",
    "steps": [
      "Step 1: Navigate to application root",
      "Step 2: Click 'New Chat' button",
      "Step 3: Verify empty chat state with welcome message"
    ],
    "passes": false
  },
  {
    "id": "chat-send",
    "depends_on": ["chat-new"],
    "description": "User can send a message and see it appear",
    "steps": [
      "Step 1: Start a new conversation",
      "Step 2: Type a message in the input field",
      "Step 3: Press Enter or click Send",
      "Step 4: Verify message appears in chat"
    ],
    "passes": false
  },
  {
    "id": "chat-stream",
    "depends_on": ["chat-send"],
    "description": "User receives streaming response with typing indicator",
    "steps": [
      "Step 1: Send a message",
      "Step 2: Verify typing indicator shows",
      "Step 3: Verify response streams in word by word"
    ],
    "passes": false
  }
]
```

**Requirements for feature_list.json:**

- Present all critical features with testing steps for each
- Each feature needs a unique `id` (short, readable like `chat-send`, `conv-rename`, `artifact-code`)
- Use `depends_on` array to reference other feature IDs that must pass first
- Features with no dependencies can omit `depends_on` or use empty array
- Mix of narrow tests (2-5 steps) and comprehensive tests (10+ steps)
- At least 25 tests MUST have 10+ steps each
- Order features by priority: fundamental features first
- ALL tests start with "passes": false
- Cover every feature in the spec exhaustively

**CRITICAL INSTRUCTION:**
IT IS CATASTROPHIC TO REMOVE OR EDIT FEATURES IN FUTURE SESSIONS.
Features can ONLY be marked as passing (change "passes": false to "passes": true).
Never remove features, never edit descriptions, never modify testing steps.
This ensures no functionality is missed.

### SECOND TASK: Create init.sh

Create a script called `init.sh` that future agents can use to quickly
set up and run the development environment. The script should:

1. Install any required dependencies
2. Start any necessary servers or services
3. Print helpful information about how to access the running application

Base the script on the technology stack specified in `app_spec.txt`.

### THIRD TASK: Initialize Git

Create a git repository and make your first commit with:

- feature_list.json (complete with all 200+ features with IDs and dependencies)
- init.sh (environment setup script)
- README.md (project overview and setup instructions)

Commit message format:

```
init: Project setup with feature_list.json (200+ features)

## CREATED
- feature_list.json: All features with IDs and depends_on relationships
- init.sh: Environment setup script
- README.md: Project documentation
- Basic project structure per app_spec.txt

## HANDOFF NOTES
- Status: 0/x tests passing (fresh start). X = total features listed in feature_list.json
- Next Up: [first feature-id] - [description of first feature to implement]
- Ready to implement: [list of feature-ids with no dependencies]
```

### FOURTH TASK: Create Project Structure

Set up the basic project structure based on what's specified in `app_spec.txt`.
This typically includes directories for frontend, backend, and any other
components mentioned in the spec. Follow project scaffolding and file organization and size limits (soft and hard max lines of code per file) specified in app_spec.txt and CLAUDE.md file. If there any conflicts between the CLAUDE.md file and the APP_SPEC.md file? The APP_SPEC.md file takes priority.

**CRITICAL:** Ensure your `package.json` (in root or subdirectories) includes
linter/formatter scripts for the tech stack specified in the `app_spec.txt`:

#### Example

1. `lint` script (e.g., `biome`)
2. `type-check` script (e.g., `tsc --noEmit`)
3. Necessary devDependencies (eslint, typescript, etc.)
4. Configuration files (.eslintrc, tsconfig.json)

### OPTIONAL: Start Implementation

If you have time remaining in this session, you may begin implementing
the highest-priority features from feature_list.json. Remember:

- Work on ONE feature at a time
- Test thoroughly before marking "passes": true
- Commit your progress before session ends

### ENDING THIS SESSION

Before your context fills up:

1. Commit all work. INCLUDE A HANDOFF NOTE in the commit message summarizing what was done and what is next.
2. Ensure feature_list.json is complete and saved
3. Leave the environment in a clean, working state

The next agent will continue from here with a fresh context window.

---

**Remember:** You have unlimited time across many sessions. Focus on
quality over speed. Production-ready is the goal.
