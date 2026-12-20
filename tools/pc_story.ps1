# Makes one long cartoon story video on the channel owner's PC, about once a week, then sends it to Telegram
# for approval (the cloud's "Post approved videos" job uploads it to YouTube after the ✅ tap).
#   powershell -ExecutionPolicy Bypass -File tools\pc_story.ps1 [-Force] [-Topic "<subject>"]
param([switch]$Force, [string]$Topic = "")
$ErrorActionPreference = "Stop"
$Root = Split-Path -Parent $PSScriptRoot
Set-Location $Root
New-Item -ItemType Directory -Force output | Out-Null
Start-Transcript -Path "output\pc_story.log" -Append | Out-Null
$gh = "C:\Program Files\GitHub CLI\gh.exe"
$repo = "techwhyz26/tech-videos"
$env:CLAUDE_CODE_PRINT_BG_WAIT_CEILING_MS = "0"
$env:GIT_HTTP_LOW_SPEED_LIMIT = "1000"; $env:GIT_HTTP_LOW_SPEED_TIME = "60"
try {
    git pull --rebase --autostash -q
    # One a week: skip if the last one started less than six days ago.
    if (-not $Force -and (Test-Path data\pc_story.json)) {
        $last = [datetime]::Parse((Get-Content data\pc_story.json -Raw | ConvertFrom-Json).started).ToUniversalTime()
        if (((Get-Date).ToUniversalTime() - $last).TotalDays -lt 6) { Write-Host "This week's long video was already started at $last UTC."; return }
    }
    $json = @{started = (Get-Date).ToUniversalTime().ToString("yyyy-MM-ddTHH:mm:ssZ")} | ConvertTo-Json
    [IO.File]::WriteAllText((Join-Path $Root "data\pc_story.json"), $json, (New-Object Text.UTF8Encoding $false))

    $task = "Make one LONG cartoon story video for YouTube (16:9, 8-13 minutes). Follow docs/longform-howto.md exactly, especially 'Explain the actual thing' (show the real mechanism with diagrams, company logos for every company named, a different number style each time), 'Character-driven storytelling', 'Humour and irony', 'Packaging' and 'Making one long video', and read docs/longform-style.md. The approved quality reference is public/stories/crowdstrike-outage: read its story.json and bg drawings first and match that standard."
    if ($Topic) { $task += " The owner chose the subject: $Topic." }
    Remove-Item output\last_story.json -ErrorAction SilentlyContinue
    claude -p "$task Check every fact in the sources. Run every command in the foreground and wait for it to finish. Finish by writing output/last_story.json." `
        --model opus --max-turns 300 --permission-mode default `
        --allowedTools "Read,Write,Edit,Glob,Grep,WebSearch,WebFetch,Bash(python tools/story.py *)" `
        --output-format text
    if (-not (Test-Path output\last_story.json)) { throw "Claude did not finish the long video (no output/last_story.json)" }
    $slug = (Get-Content output\last_story.json -Raw | ConvertFrom-Json).slug
    foreach ($f in @("output\stories\$slug.mp4", "output\stories\$slug.jpg", "output\stories\$slug.txt")) {
        if (-not (Test-Path $f)) { throw "Missing $f" }
    }

    git add -- "public/stories/$slug" data/pc_story.json
    git commit -q -m "New long video: $slug (made on the PC)"
    git pull --rebase --autostash -q; git push -q
    & $gh release create "story-$slug" "output\stories\$slug.mp4" "output\stories\$slug.jpg" "output\stories\$slug.txt" --title "Long video: $slug" --notes-file "output\stories\$slug.txt" -R $repo
    & $gh workflow run send-story-review.yml -f "slug=$slug" -R $repo
    Write-Host "Done: $slug sent for review."
} catch {
    Write-Host "Long video run failed: $_"
    Remove-Item data\pc_story.json -ErrorAction SilentlyContinue   # so the next night's trigger tries again
    & $gh workflow run send-story-review.yml -f "slug=-" -f "message=The weekly long video failed on the PC: $_ (see output/pc_story.log). It will try again tomorrow night." -R $repo
} finally {
    Stop-Transcript | Out-Null
}
