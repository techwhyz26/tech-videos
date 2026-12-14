# Makes one video on the channel owner's PC (where YouTube clips can be downloaded), then hands it to the
# cloud for Telegram review. Windows Task Scheduler runs it half an hour before each cloud slot; the cloud
# job skips a slot the PC has claimed (data/pc_run.json). If this fails, it asks the cloud to make the video.
#   powershell -ExecutionPolicy Bypass -File tools\pc_make.ps1 [-Force] [-Kind story|news|explainer]
param([switch]$Force, [string]$Kind = "alternate")
$ErrorActionPreference = "Stop"
$Root = Split-Path -Parent $PSScriptRoot
Set-Location $Root
New-Item -ItemType Directory -Force output | Out-Null
Start-Transcript -Path "output\pc_make.log" -Append | Out-Null
$gh = "C:\Program Files\GitHub CLI\gh.exe"
$repo = "techwhyz26/tech-videos"
try {
    git pull --rebase --autostash -q
    $cfg = Get-Content config.json -Raw | ConvertFrom-Json
    $boosted = [bool]$cfg.automation.schedule.boosted_since
    $hour = (Get-Date).Hour
    if (-not $Force -and -not $boosted -and $hour -ne 11 -and $hour -ne 19) { Write-Host "Not a slot today (2 a day)."; return }

    # Claim this slot so the cloud skips it.
    @{started = (Get-Date).ToUniversalTime().ToString("yyyy-MM-ddTHH:mm:ssZ")} | ConvertTo-Json | Set-Content -Encoding utf8 data\pc_run.json
    git add data/pc_run.json; git commit -q -m "PC is making a video" -- data/pc_run.json; git push -q

    if ($Kind -eq "alternate") { $Kind = @("story", "news", "explainer", "story")[((Get-Date).DayOfYear * 2 + [int]($hour -ge 15)) % 4] }
    $task = switch ($Kind) {
        "story" { "Make a tech story video (format C in CLAUDE.md): the people, money or moves behind a tech headline people are talking about this week, with a shocking number or person in the first sentence. Check every fact in at least one source." }
        "news" { "Make a tech-update video about the biggest tech or gaming story people are talking about right now." }
        default { "Make a video about the surprising technology behind something trending this week." }
    }
    Remove-Item output\last.json -ErrorAction SilentlyContinue
    claude -p "$task This runs on the channel owner's PC, where YouTube clips can be downloaded: use real YouTube footage. Follow the section 'Making one video' in CLAUDE.md exactly, including checking the frames. The standard in CLAUDE.md is non-negotiable. Finish by writing output/last.json." `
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
