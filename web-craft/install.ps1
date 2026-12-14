[CmdletBinding()]
param([switch]$WhatIf)

$ErrorActionPreference = 'Stop'
$ProgressPreference = 'SilentlyContinue'
[Net.ServicePointManager]::SecurityProtocol = [Net.SecurityProtocolType]::Tls12

$RepoZip = 'https://codeload.github.com/omar-priv/skills/zip/refs/heads/main'
$Work = Join-Path $env:TEMP ('web-craft-install-' + [guid]::NewGuid().ToString('N'))
$ZipPath = Join-Path $Work 'skills.zip'
$ExtractPath = Join-Path $Work 'extract'
$Source = Join-Path $ExtractPath 'skills-main\web-craft'

try {
    New-Item -ItemType Directory -Force -Path $Work, $ExtractPath | Out-Null
    Write-Host 'Downloading Web Craft from omar-priv/skills ...' -ForegroundColor Cyan
    Invoke-WebRequest -UseBasicParsing -Uri $RepoZip -OutFile $ZipPath
    if (-not (Test-Path -LiteralPath $ZipPath) -or (Get-Item -LiteralPath $ZipPath).Length -lt 1000) {
        throw 'The GitHub archive download is missing or unexpectedly small.'
    }
    Expand-Archive -LiteralPath $ZipPath -DestinationPath $ExtractPath -Force
    if (-not (Test-Path -LiteralPath (Join-Path $Source 'SKILL.md'))) {
        throw 'The archive did not contain web-craft/SKILL.md. No agent files were changed.'
    }
    $Targets = @(
        (Join-Path $HOME '.config\opencode\skills\web-craft'),
        (Join-Path $HOME '.hermes\skills\web-craft')
    )
    foreach ($Target in $Targets) {
        if ($WhatIf) {
            Write-Host "WHATIF: would copy skill to $Target"
            continue
        }
        New-Item -ItemType Directory -Force -Path $Target | Out-Null
        Get-ChildItem -LiteralPath $Source -Force | ForEach-Object {
            Copy-Item -LiteralPath $_.FullName -Destination $Target -Recurse -Force
        }
        if (-not (Test-Path -LiteralPath (Join-Path $Target 'SKILL.md'))) {
            throw "Installation verification failed for $Target"
        }
        Write-Host "Installed and verified: $Target" -ForegroundColor Green
    }
    if (-not $WhatIf) {
        Write-Host 'Restart OpenCode and Hermes Agent to refresh skill discovery.' -ForegroundColor Yellow
        Write-Host "Windows profile used: $HOME"
    }
}
finally {
    if (Test-Path -LiteralPath $Work) {
        Remove-Item -LiteralPath $Work -Recurse -Force -ErrorAction SilentlyContinue
    }
}
