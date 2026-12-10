$ErrorActionPreference = "Stop"

# Interactive Windows 10/11 bootstrap. No packages install without consent.
if (-not (Get-Command winget -ErrorAction SilentlyContinue)) {
    throw "winget was not found. Install/update App Installer from Microsoft Store first."
}

$packages = @(
    @{ Id = "Git.Git"; Name = "Git" },
    @{ Id = "OpenJS.NodeJS.LTS"; Name = "Node.js LTS (npm/npx)" },
    @{ Id = "Python.Python.3.12"; Name = "Python 3.12" },
    @{ Id = "Gyan.FFmpeg.Shared"; Name = "FFmpeg + ffprobe" },
    @{ Id = "BlenderFoundation.Blender"; Name = "Blender" },
    @{ Id = "Google.Chrome"; Name = "Google Chrome (browser rendering)" },
    @{ Id = "Oven-sh.Bun"; Name = "Bun (selected workflows)" }
)

Write-Host "The following dependencies can be installed:"
$packages | ForEach-Object { Write-Host (" - " + $_.Name + " [" + $_.Id + "]") }
Write-Host "This does not install AI model weights or GPU drivers."
$answer = Read-Host "Proceed with installation of missing packages? [y/N]"
if ($answer -notin @("y", "Y", "yes", "YES")) {
    Write-Host "Cancelled."
    exit 0
}

foreach ($package in $packages) {
    $existing = winget list --exact --id $package.Id 2>$null
    if ($LASTEXITCODE -eq 0 -and ($existing -join " ") -match [regex]::Escape($package.Id)) {
        Write-Host "Already installed: $($package.Name)"
        continue
    }
    Write-Host "Installing $($package.Name)..."
    winget install --exact --id $package.Id --accept-source-agreements --accept-package-agreements
    if ($LASTEXITCODE -ne 0) {
        Write-Warning "Installation did not complete successfully: $($package.Name)"
    }
}

Write-Host "Bootstrap finished. Close and reopen PowerShell, then run:"
Write-Host "python scripts/check-environment.py"
Write-Host "Package availability may vary by Windows Package Manager source/region."
