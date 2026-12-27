# Skills

Personal skills for my agents.

## Available skills

| Skill | Purpose |
| --- | --- |
| [web-craft](./web-craft/) | Frontend design, UI/UX, visual-direction interview, purposeful animation, reverse engineering, debugging, code review, and verified QA. |
| [universal-educational-engine](./universal-educational-engine/) | Educational content and exam/dossier workflows. |
| [cinematic-portfolio-web](./cinematic-portfolio-web/) | Premium WebGL portfolio motion, scroll-driven storytelling, and visual verification. |

## Install Web Craft on Windows

Run this one-liner in PowerShell under the same Windows account used by OpenCode and Hermes (Administrator is fine):

```powershell
$ErrorActionPreference='Stop'; [Net.ServicePointManager]::SecurityProtocol=[Net.SecurityProtocolType]::Tls12; $u='https://raw.githubusercontent.com/omar-priv/skills/main/web-craft/install.ps1'; $p=Join-Path $env:TEMP 'install-web-craft.ps1'; Invoke-WebRequest -UseBasicParsing -Uri $u -OutFile $p; Set-ExecutionPolicy -Scope Process Bypass -Force; try { & $p } finally { Remove-Item $p -Force -ErrorAction SilentlyContinue }
```
