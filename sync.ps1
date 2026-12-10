# Two-way sync: Google Drive <-> local Git repo <-> GitHub. Never deletes files.
$ErrorActionPreference = "Continue"
$repo  = "C:\Users\ae20164\smash-bros-qatar"
$drive = "G:\My Drive\drive\Smash bros burger"
$log   = Join-Path $repo "sync.log"

function Log($m) { "$(Get-Date -Format 'yyyy-MM-dd HH:mm:ss')  $m" | Tee-Object -FilePath $log -Append }

if (-not (Test-Path $drive)) { Log "Drive folder not found, aborting."; exit 1 }

$xd = @(".git", ".venv", "__pycache__", ".pytest_cache", ".vercel", "node_modules")
$xf = @("*.gsheet", "*.gdoc", "*.gslides", ".env", ".env.*", "*.mp4", "*.zip", "sync.log", "desktop.ini")
$max = 94371840  # 90 MB

function Copy-Newer($src, $dst) {
    robocopy $src $dst /E /XO /R:1 /W:1 /MAX:$max /XD $xd /XF $xf /NFL /NDL /NJH /NJS /NP | Out-Null
    # robocopy exit codes < 8 are success
    if ($LASTEXITCODE -ge 8) { Log "robocopy error ($LASTEXITCODE) $src -> $dst" }
}

Log "== Sync start =="
Log "Drive -> Repo"
Copy-Newer $drive $repo

Set-Location $repo
git pull --rebase --autostash origin main 2>&1 | ForEach-Object { Log $_ }
git add -A
git diff --cached --quiet
if ($LASTEXITCODE -ne 0) {
    git commit -m "Auto-sync $(Get-Date -Format 'yyyy-MM-dd HH:mm')" 2>&1 | ForEach-Object { Log $_ }
}
git push origin main 2>&1 | ForEach-Object { Log $_ }

Log "Repo -> Drive"
Copy-Newer $repo $drive
Log "== Sync done =="
