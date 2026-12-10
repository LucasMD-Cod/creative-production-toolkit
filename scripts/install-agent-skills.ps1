$ErrorActionPreference = "Stop"

# Installs upstream Agent Skills only. Does not install desktop applications,
# runtimes, codecs, Python packages, browsers, or GPU drivers.

if (-not (Get-Command npx -ErrorAction SilentlyContinue)) {
    throw "Node.js/npm (npx) is required. Install Node.js 22 LTS or newer first."
}

Write-Host "This installs selected skills from upstream repositories."
Write-Host "Review upstream licenses and your agent's supported skill format first."
$answer = Read-Host "Install the complete creative skill set? [y/N]"
if ($answer -notin @("y", "Y", "yes", "YES")) {
    Write-Host "Cancelled."
    exit 0
}

$repos = @(
    "LottieFiles/motion-design-skill",
    "remotion-dev/skills",
    "NiazMorshed2007/reanimate",
    "Leonxlnx/cinetic",
    "Tejashmakwana/motionmaxxing",
    "EL4CTEO/blender-skills",
    "alchaincyf/huashu-art-motion"
)

foreach ($repo in $repos) {
    Write-Host "`n==> Installing $repo"
    & npx --yes skills add $repo
    if ($LASTEXITCODE -ne 0) { throw "Installation failed for $repo (exit $LASTEXITCODE)" }
}

Write-Host "`nSkill CLI commands completed. Verify each skill in your target agent."
Write-Host "Install system tools (FFmpeg, Blender, Chrome, Python, etc.) separately."
