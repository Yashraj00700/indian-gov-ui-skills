#!/usr/bin/env bash
# Install the Indian Gov UI skills for your AI coding agent.
#
#   ./install.sh                 # interactive
#   ./install.sh claude          # Claude Code, user-wide  (~/.claude/skills)
#   ./install.sh claude-project  # Claude Code, this project only (./.claude/skills)
#   ./install.sh cursor          # Cursor rules (./.cursor/rules)
#   ./install.sh copy <dir>      # plain copy of skills/ into <dir>
#
set -euo pipefail

SRC="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)/skills"
SKILLS=(indian-gov-web-ui dbim-brand-identity ux4g-design-system gov-service-patterns)

say()  { printf '%s\n' "$*"; }
ok()   { printf '  \033[32m✓\033[0m %s\n' "$*"; }
warn() { printf '  \033[33m!\033[0m %s\n' "$*"; }

copy_skills() {
  local dest="$1"
  mkdir -p "$dest"
  for s in "${SKILLS[@]}"; do
    rm -rf "${dest:?}/$s"
    cp -R "$SRC/$s" "$dest/$s"
    ok "$s"
  done
  say ""
  say "Installed to: $dest"
}

install_cursor() {
  local dest="./.cursor/rules"
  mkdir -p "$dest"
  for s in "${SKILLS[@]}"; do
    # Cursor uses .mdc with its own frontmatter keys; carry the description across.
    local desc
    desc="$(awk '/^description:/{sub(/^description: */,""); print; exit}' "$SRC/$s/SKILL.md")"
    {
      printf -- '---\ndescription: %s\nalwaysApply: false\n---\n\n' "$desc"
      awk 'NR>1 && /^---$/{f=1; next} f' "$SRC/$s/SKILL.md"
    } > "$dest/$s.mdc"
    ok "$s.mdc"
  done
  say ""
  say "Installed to: $dest"
  warn "Reference files (tokens.md etc.) were not copied — Cursor rules are single files."
  warn "Keep this repo nearby, or point Cursor at skills/ for the full tables."
}

target="${1:-}"

if [ -z "$target" ]; then
  say ""
  say "  Indian Gov UI Skills — installer"
  say ""
  say "  1) Claude Code — all projects      (~/.claude/skills)"
  say "  2) Claude Code — this project      (./.claude/skills)"
  say "  3) Cursor                          (./.cursor/rules)"
  say "  4) Somewhere else                  (you choose the folder)"
  say ""
  printf "  Choose [1-4]: "
  read -r choice
  case "$choice" in
    1) target=claude ;;
    2) target=claude-project ;;
    3) target=cursor ;;
    4) printf "  Folder: "; read -r d; target=copy; set -- copy "$d" ;;
    *) say "  Nothing chosen. Exiting."; exit 1 ;;
  esac
  say ""
fi

case "$target" in
  claude)         copy_skills "$HOME/.claude/skills" ;;
  claude-project) copy_skills "./.claude/skills" ;;
  cursor)         install_cursor ;;
  copy)           copy_skills "${2:?usage: ./install.sh copy <dir>}" ;;
  *) say "Unknown target: $target"; say "Use: claude | claude-project | cursor | copy <dir>"; exit 1 ;;
esac

say ""
say "Skills are markdown — any agent that can read files can use them."
say "For Codex / Gemini CLI / Copilot CLI, see the README's compatibility section."
say ""
say "Optional — fetch the DBIM manual text for full-text search:"
say "  python3 scripts/fetch-dbim-manual.py"
say ""
