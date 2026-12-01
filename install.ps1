# Installs (or updates) the Agent Workshop agents for Claude Code on Windows.
# Usage, from this folder:   ./install.ps1
# Only for one project:      ./install.ps1 -Project C:\path\to\project
param([string]$Project = "")
$ErrorActionPreference = "Stop"
Set-Location $PSScriptRoot

$claude = if ($env:CLAUDE_CONFIG_DIR) { $env:CLAUDE_CONFIG_DIR } else { Join-Path $env:USERPROFILE ".claude" }
$agentsDir = if ($Project) { Join-Path $Project ".claude\agents" } else { Join-Path $claude "agents" }
$workshopDir = Join-Path $claude "agent-workshop"

New-Item -ItemType Directory -Force $agentsDir, (Join-Path $workshopDir "mascots") | Out-Null
$agents = Get-ChildItem "agents\*.md"
$agents | Copy-Item -Destination $agentsDir -Force
Get-ChildItem "mascots\*.svg" | Copy-Item -Destination (Join-Path $workshopDir "mascots") -Force
New-Item -ItemType Directory -Force (Join-Path $workshopDir "teams") | Out-Null
Get-ChildItem "teams\*.md" | Copy-Item -Destination (Join-Path $workshopDir "teams") -Force
# Lets viewers (such as the Agent Gauge widget) find the library and its mascots.
Set-Content -Path (Join-Path $workshopDir "source.txt") -Value $PSScriptRoot -Encoding utf8

Write-Host "Instalados $($agents.Count) agentes en $agentsDir"
$agents | ForEach-Object { Write-Host "  - $($_.BaseName)" }
Write-Host ""
Write-Host "Abre Claude Code y escribe /agents para verlos."
Write-Host "Para que Claude reparta el trabajo entre ellos, copia rules\pm.md en tu CLAUDE.md."
