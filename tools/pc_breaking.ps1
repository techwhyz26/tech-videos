# Every 20 minutes on the owner's PC: is there huge tech news right now? (RSS only, costs nothing.)
# If so, make the video at once and send it to Telegram; a tap on the check mark posts it straight away.
param([switch]$DryRun)
Set-Location (Split-Path -Parent $PSScriptRoot)
New-Item -ItemType Directory -Force output | Out-Null
$env:PYTHONIOENCODING = "utf-8"
$log = "output\breaking.log"
$said = python run.py breaking
"$(Get-Date -Format s) $said" | Add-Content $log -Encoding utf8
if (-not (Test-Path output\breaking_pick.json)) { Write-Host $said; return }
$pick = Get-Content output\breaking_pick.json -Raw -Encoding utf8 | ConvertFrom-Json
Write-Host $said
if ($DryRun) { return }
$title = $pick.title -replace '["`$]', "'"          # a headline is only text: nothing in it may run
powershell -NoProfile -ExecutionPolicy Bypass -File tools\pc_make.ps1 -Force -Breaking -Topic $title
$code = $LASTEXITCODE
if ($code -eq 3) { "  busy, trying again in 20 minutes" | Add-Content $log -Encoding utf8; return }
$result = $(if ($code -eq 0) { "made" } elseif ($code -eq 4) { "skipped" } else { "failed" })
python run.py breaking --done $title --result $result
"  $result" | Add-Content $log -Encoding utf8
