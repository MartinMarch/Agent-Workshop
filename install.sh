#!/usr/bin/env bash
# Installs (or updates) the Agent Workshop agents for Claude Code on macOS/Linux.
# Usage, from this folder:   ./install.sh
# Only for one project:      ./install.sh /path/to/project
set -euo pipefail
cd "$(dirname "$0")"

claude="${CLAUDE_CONFIG_DIR:-$HOME/.claude}"
if [[ $# -gt 0 ]]; then agents_dir="$1/.claude/agents"; else agents_dir="$claude/agents"; fi
workshop="$claude/agent-workshop"

mkdir -p "$agents_dir" "$workshop/mascots"
cp agents/*.md "$agents_dir/"
cp mascots/*.svg "$workshop/mascots/"
mkdir -p "$workshop/teams" && cp teams/*.md "$workshop/teams/"
# Lets viewers (such as the Agent Gauge widget) find the library and its mascots.
pwd > "$workshop/source.txt"

echo "Instalados $(ls agents/*.md | wc -l | tr -d ' ') agentes en $agents_dir"
for f in agents/*.md; do echo "  - $(basename "$f" .md)"; done
echo
echo "Abre Claude Code y escribe /agents para verlos."
echo "Para que Claude reparta el trabajo entre ellos, copia rules/pm.md en tu CLAUDE.md."
