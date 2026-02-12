#!/bin/bash
# Stop hook: Format all modified files after Claude finishes responding
# This replaces PostToolUse formatters to avoid race conditions with Edit/Write
# TEST: Successfully edited on 2026-01-03

# Read input
transcript_path=$(jq -r '.transcript_path // empty')
[[ -z "$transcript_path" ]] && { echo "# STOP HOOK: No transcript_path" >&2; echo "{}"; exit 0; }

# Parse transcript for Write/Edit operations and extract file paths
# The transcript is JSONL - one JSON object per line
modified_files=$(
  jq -r 'select(.tool_name == "Write" or .tool_name == "Edit") |
         .tool_input.file_path // empty' "$transcript_path" 2>/dev/null | \
  sort -u
)

# Early exit if no files modified
[[ -z "$modified_files" ]] && { echo "# STOP HOOK: No modified files found in transcript" >&2; echo "{}"; exit 0; }

# Count files for debugging
file_count=$(echo "$modified_files" | grep -c .)
echo "# Formatting $file_count modified file(s)..." >&2

# Process each file with appropriate formatter
while IFS= read -r file_path; do
  [[ -z "$file_path" ]] && continue
  [[ ! -f "$file_path" ]] && continue

  # Security: Skip files with path traversal
  [[ "$file_path" == *".."* ]] && continue

  ext="${file_path##*.}"

  case "$ext" in
    md|markdown)
      echo "# → Formatting markdown: $file_path" >&2
      npx --yes markdownlint-cli2 --fix "$file_path" >/dev/null 2>&1
      ;;
    ts|tsx|js|jsx|mjs|cjs|json|jsonc|css|html|htm)
      echo "# → Formatting with Biome: $file_path" >&2
      npx --yes @biomejs/biome check --write "$file_path" >/dev/null 2>&1
      ;;
    py)
      echo "# → Formatting Python: $file_path" >&2
      ruff format "$file_path" >/dev/null 2>&1
      ruff check --fix "$file_path" >/dev/null 2>&1
      ;;
  esac
done <<< "$modified_files"

# Return empty JSON to allow stop
echo "{}"
