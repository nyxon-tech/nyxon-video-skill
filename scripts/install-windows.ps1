# One-shot setup on Windows 10/11 (PowerShell). The bash helpers then run in Git Bash.
# For the smoothest experience use WSL2 + scripts/install-linux.sh instead.
#   powershell -ExecutionPolicy Bypass -File scripts\install-windows.ps1
$ErrorActionPreference = "Stop"
$skill = Split-Path -Parent $PSScriptRoot

Write-Host "== system tools (winget)"
winget install -e --id OpenJS.NodeJS.LTS --accept-source-agreements --accept-package-agreements
winget install -e --id Gyan.FFmpeg
winget install -e --id astral-sh.uv
winget install -e --id Git.Git
winget install -e --id Python.Python.3.12
winget install -e --id GitHub.cli
Write-Host "Close and reopen PowerShell if 'node' or 'ffmpeg' is not found below."

Write-Host "== helper scripts, headless Chrome, HyperFrames skills"
npm install --prefix "$skill\scripts" --no-fund --no-audit
npx --yes @puppeteer/browsers install chrome-headless-shell@stable --path "$env:USERPROFILE\.cache\puppeteer"
npx --yes hyperframes skills update

Write-Host "== this skill for Claude Code"
$dest = "$env:USERPROFILE\.claude\skills\nyxon-video"
if (-not (Test-Path $dest)) {
  New-Item -ItemType Directory -Force -Path "$env:USERPROFILE\.claude\skills" | Out-Null
  Copy-Item -Recurse $skill $dest
  Write-Host "copied to $dest (re-copy after git pull, or clone straight into that folder)"
}
Write-Host "Done. In Git Bash run: bash scripts/doctor.sh"
