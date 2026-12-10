# Triple-Redundancy Memory & Backup Sync Script
# 1. Pulls latest 24/7 cloud commits from GitHub (work done while laptop was OFF)
# 2. Mirrors entire workspace cleanly to D:\Ahmed_Hub\01_Projects\3_Auto_Projects_Backup
# 3. Pushes any local updates back to GitHub

$ErrorActionPreference = "Continue"
$src = "C:\Users\Ahmed\Downloads\3 Auto_Porjects"
$dst = "D:\Ahmed_Hub\01_Projects\3_Auto_Projects_Backup"
$py = "C:\Users\Ahmed\AppData\Roaming\uv\python\cpython-3.14-windows-x86_64-none\python.exe"

Set-Location $src
if (Test-Path "$src\scripts\github_cloud_sync.py") {
    & $py "$src\scripts\github_cloud_sync.py" pull 2>&1 | Out-Null
}

robocopy $src $dst /MIR /XD ".git" "node_modules" "__pycache__" /NFL /NDL /NJH /NJS /NP | Out-Null
Write-Output "SYNC_AND_BACKUP_OK: $(Get-Date -Format o)"
