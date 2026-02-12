#!/bin/bash
# PostToolUse hook: Auto-fix linting with sequential formatting + linting
# Formatters run before linters to prevent false errors from style changes
# TEST: Successfully edited on 2026-01-03 - auto-fix approach working

file_path=$(jq -r '.tool_input.file_path // empty')
{ [ -z "$file_path" ] || [ ! -f "$file_path" ]; } && { echo "{}"; exit 0; }

# Security: Explicit path traversal check
[[ "$file_path" == *".."* ]] && { echo "{}"; exit 0; }

ext="${file_path##*.}"

case "$ext" in
  md|markdown)
    output=$(npx --yes markdownlint-cli2 "$file_path" --fix 2>&1)
    exit_code=$?
    ;;
  ts|tsx|js|jsx|mjs|cjs|json|jsonc|css|html|htm)
    output=$(npx --yes @biomejs/biome format --write "$file_path" && npx --yes @biomejs/biome check --write --error-on-warnings "$file_path" 2>&1)
    exit_code=$?
    ;;
  py)
    output=$(ruff format "$file_path" && ruff check --fix "$file_path" 2>&1)
    exit_code=$?
    ;;
  *)
    echo "{}"
    exit 0
    ;;
esac

if [ $exit_code -ne 0 ]; then
  jq -n --arg reason "Linting/formatting issues in $file_path. Fix these:
$output" '{"decision": "block", "reason": $reason}'
else
  echo "{}"
fi
