#!/bin/bash
# PreToolUse alignment reminder

cat <<'EOF'
{
  "systemMessage": "Before executing this tool, quickly verify alignment with rules in CLAUDE.md (at ~/.claude/CLAUDE.md) and any project-level .claude/rules/*.md files.",
  "hookSpecificOutput": {
    "hookEventName": "PreToolUse",
    "additionalContext": "CHECK: Does this action comply with Modular Monolith architecture? Module encapsulation? File size limits (<=300 lines)? Function size limits (<=50 lines)?"
  }
}
EOF
