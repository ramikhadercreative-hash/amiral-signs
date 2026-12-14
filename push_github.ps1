$ErrorActionPreference = "Stop"
Set-Location $PSScriptRoot

# --- get stored GitHub credential (never printed) ---
$credLines = "protocol=https`nhost=github.com`n" | git credential fill
$ghUser = $null; $ghToken = $null
foreach ($line in $credLines) {
    if ($line -like "username=*") { $ghUser = $line.Substring(9) }
    if ($line -like "password=*") { $ghToken = $line.Substring(9) }
}
if (-not $ghToken) { throw "No stored GitHub credential found." }
Write-Host "Authenticated GitHub user (from credential store): $ghUser"

$headers = @{
    Authorization = "Bearer $ghToken"
    Accept = "application/vnd.github+json"
    "X-GitHub-Api-Version" = "2022-11-28"
}

# --- create repo (try names in order) ---
$repoName = $null; $repoUrl = $null
foreach ($candidate in @("amiral-signs", "amira-signs", "amiral-driving-signs")) {
    try {
        $body = @{
            name = $candidate
            description = "AMIRAL Auto-ecole - driving signs learning site (Arabic/French)"
            homepage = "https://$ghUser.github.io/$candidate/"
            private = $false
            auto_init = $false
        } | ConvertTo-Json
        $resp = Invoke-RestMethod -Uri "https://api.github.com/user/repos" -Method Post -Headers $headers -Body $body -ContentType "application/json"
        $repoName = $resp.name; $repoUrl = $resp.html_url
        Write-Host "Created repo: $repoUrl"
        break
    } catch {
        Write-Host "Repo name '$candidate' unavailable or error: $($_.Exception.Message)"
    }
}
if (-not $repoName) { throw "Could not create a GitHub repository (all names failed)." }

# --- gitignore (site-only upload; large unused folders excluded) ---
@"
assets_backup/
exam/
PDF/
__pycache__/
*.pyc
check.js
.DS_Store
"@ | Out-File -Encoding utf8 .gitignore

# --- init, commit, push ---
if (-not (Test-Path ".git")) { git init -b main | Out-Null }
git config user.name "$ghUser"
git config user.email "$ghUser@users.noreply.github.com"
git add -A
$status = git status --short
Write-Host "--- staged files (first 30) ---"
$status | Select-Object -First 30
$stagedCount = (git diff --cached --name-only | Measure-Object -Line).Lines
Write-Host "Staged file count: $stagedCount"
git commit -m "AMIRAL driving signs site - sign learning carousel with book signs section" | Out-Null
Write-Host "Committed."
git remote remove origin 2>$null
git remote add origin "https://github.com/$ghUser/$repoName.git"
git push -u origin main
Write-Host "Pushed to $repoUrl"

# --- enable GitHub Pages (legacy, root of main) ---
try {
    $pagesBody = '{"build_type":"legacy","source":{"branch":"main","path":"/"}}'
    $pages = Invoke-RestMethod -Uri "https://api.github.com/repos/$ghUser/$repoName/pages" -Method Post -Headers $headers -Body $pagesBody -ContentType "application/json"
    Write-Host "Pages enabled: $($pages.html_url)"
} catch {
    try {
        $pages = Invoke-RestMethod -Uri "https://api.github.com/repos/$ghUser/$repoName/pages" -Method Get -Headers $headers
        Write-Host "Pages: $($pages.html_url) (status $($pages.status))"
    } catch {
        Write-Host "Pages enable failed: $($_.Exception.Message)"
    }
}
Write-Host "REPO_URL=$repoUrl"
Write-Host "PAGES_URL=https://$ghUser.github.io/$repoName/"
