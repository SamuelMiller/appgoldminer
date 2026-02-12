#!/bin/bash
# PostToolUse alignment verification

cat <<'EOF'
{
  "systemMessage": "After tool execution, verify compliance: Check file sizes (<=300 lines), function sizes (<=50 lines), module encapsulation, and that changes follow the Modular Monolith pattern.",
  "hookSpecificOutput": {
    "hookEventName": "PostToolUse",
    "additionalContext": "VERIFY: Did this change violate any CLAUDE.md rules? If so, immediately correct it before responding to user."
  }
}
EOF
