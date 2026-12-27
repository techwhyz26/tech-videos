# Makes one video on the channel owner's PC (where YouTube clips can be downloaded), then hands it to the
# cloud for Telegram review. Windows Task Scheduler runs it half an hour before each cloud slot; the cloud
# job skips a slot the PC has claimed (data/pc_run.json). If this fails, it asks the cloud to make the video.
#   powershell -ExecutionPolicy Bypass -File tools\pc_make.ps1 [-Force] [-Kind story|news|explainer] [-Topic "<subject>"]
param([switch]$Force, [string]$Kind = "alternate", [string]$Topic = "")
$ErrorActionPreference = "Stop"
$Root = Split-Path -Parent $PSScriptRoot
Set-Location $Root
New-Item -ItemType Directory -Force output | Out-Null
Start-Transcript -Path "output\pc_make.log" -Append | Out-Null
$gh = "C:\Program Files\GitHub CLI\gh.exe"
$repo = "techwhyz26/tech-videos"
# Builds must finish inside Claude's run (it used to quit while a render was still going).
$env:CLAUDE_CODE_PRINT_BG_WAIT_CEILING_MS = "0"
# Give up on a stalled network instead of hanging for half an hour.
$env:GIT_HTTP_LOW_SPEED_LIMIT = "1000"; $env:GIT_HTTP_LOW_SPEED_TIME = "60"
try {
    # Decide the slot from the start time (the PC may wake late or the network may be slow).
    $hour = (Get-Date).Hour
    $inSlot = ($hour -ge 11 -and $hour -le 14) -or ($hour -ge 19 -and $hour -le 22)
    git pull --rebase --autostash -q
    $cfg = Get-Content config.json -Raw | ConvertFrom-Json
    $boosted = [bool]$cfg.automation.schedule.boosted_since
    # Three a day once boosted (11:00, 15:00 and 19:00); the task's 07:00 and 23:00 triggers do nothing.
    if ($boosted) { $inSlot = $hour -ge 11 -and $hour -le 22 }
    if (-not $Force -and -not $inSlot) { Write-Host "Not a slot now (11:00, 15:00 when boosted, and 19:00)."; return }
    # Skip if this slot's video was already started (by an earlier trigger of this task).
    if (-not $Force -and (Test-Path data\pc_run.json)) {
        $last = [datetime]::Parse((Get-Content data\pc_run.json -Raw | ConvertFrom-Json).started).ToUniversalTime()
        if (((Get-Date).ToUniversalTime() - $last).TotalHours -lt 3.5) { Write-Host "This slot's video was already started at $last UTC."; return }
    }

    # Claim this slot so the cloud skips it.
    $json = @{started = (Get-Date).ToUniversalTime().ToString("yyyy-MM-ddTHH:mm:ssZ")} | ConvertTo-Json
    [IO.File]::WriteAllText((Join-Path $Root "data\pc_run.json"), $json, (New-Object Text.UTF8Encoding $false))
    git add data/pc_run.json; git commit -q -m "PC is making a video" -- data/pc_run.json; git push -q

    # Doc style only (owner, 2026-12-27): stories or news at midday and afternoon, and in the evening how
    # something works, also with real footage.
    if ($Kind -eq "alternate") { $Kind = $(if ($hour -ge 18) { "explainer" } else { @("story", "news")[(Get-Date).DayOfYear % 2] }) }
    $task = switch ($Kind) {
        "story" { "Make a DOC STYLE tech story video (format C in CLAUDE.md): the people, money or moves behind a tech headline people are talking about this week, with a shocking number or person in the first sentence, real footage and the real people's own voices. Check every fact in at least one source." }
        "news" { "Make a DOC STYLE tech-update video about the biggest tech or gaming story people are talking about right now, with real footage and the real people's own voices." }
        default { "Make a DOC STYLE video, with real footage and the real people's own voices, about the surprising technology behind something trending this week and the person behind it: how it works or what is inside it. No drawings." }
    }
    if ($Topic) { $task += " The owner chose the subject: $Topic. Make the video about exactly this (skip choosing a subject from topics.json), using only facts from the sources." }
    Remove-Item output\last.json -ErrorAction SilentlyContinue
    claude -p "$task This runs on the channel owner's PC, where YouTube clips can be downloaded: use real YouTube footage for doc style videos. Follow the section 'Making one video' in CLAUDE.md exactly, including checking the frames. The standard in CLAUDE.md is non-negotiable. Run every build in the foreground (never in the background) and wait for it to finish. Finish by writing output/last.json." `
        --model opus --max-turns 200 --permission-mode default `
        --allowedTools "Read,Write,Edit,Glob,Grep,WebSearch,WebFetch,Bash(python run.py *),Bash(python tools/*)" `
        --output-format text
    if (-not (Test-Path output\last.json)) { throw "Claude did not finish the video (no output/last.json)" }
    $slug = (Get-Content output\last.json -Raw | ConvertFrom-Json).slug
    if (-not (Test-Path "output\$slug.mp4")) { throw "No output/$slug.mp4" }

    git add --all -- "public/videos/$slug" tools
    if (Test-Path data\used.json) { git add data/used.json }
    git commit -q -m "New video: $slug (made on the PC)"
    git pull --rebase --autostash -q; git push -q
    $files = @("output\$slug.mp4", "output\$slug.txt") + @(Get-Item "output\$slug.jpg" -ErrorAction SilentlyContinue | ForEach-Object { $_.FullName })
    & $gh release create "video-$slug" @files --title $slug --notes-file "output\$slug.txt" -R $repo
    & $gh workflow run send-review.yml -f "slug=$slug" -R $repo
    Write-Host "Done: $slug sent for review."
} catch {
    Write-Host "PC run failed: $_ - asking the cloud to make the video instead."
    & $gh workflow run make-video.yml -R $repo
} finally {
    Stop-Transcript | Out-Null
}
