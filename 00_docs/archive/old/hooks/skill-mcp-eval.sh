#!/bin/bash
# "UserPromptSubmit" 

cat <<'EOF'
{ 
  "systemMessage": "Evaluating skills and MCPs...",
  "hookSpecificOutput": {
    "hookEventName": "UserPromptSubmit",
    "additionalContext": "REQUIRED: Before any implementation, analyze the keywords in user's prompt to determine if and which Claude Code skills and MCPs apply. Whenever the user is asking about, developing, or editing claude code features such as skills, agents/subagents, hooks, custom slash commands, consult with local claude-docs skill. Use Brave MCP for all web searches"
  }
}
EOF