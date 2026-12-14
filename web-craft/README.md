# Web Craft

A self-contained frontend skill for OpenCode and Hermes Agent. It combines distinctive art direction, UI/UX, anti-slop review, reverse engineering, purposeful animation, debugging, code review, and evidence-based testing.

## What it does

- Asks for your preferred visual direction before a new site is built when the brief has not already specified one.
- Plans interaction and animation as part of the design, from quiet micro-interactions to cinematic scroll choreography.
- Avoids generic AI-looking templates through purpose, specificity, convergence, and restraint checks.
- Inspects before editing, investigates root causes, and reruns tests before reporting success.
- Does not label fake analytics, mock forms, or visual-only demos as working features.

## Contents

- `SKILL.md` — core instructions.
- `references/six-reference-patterns.md` — lessons from the six supplied website examples.
- `references/animation-playbook.md` — purposeful motion, implementation choices, accessibility, performance, and QA.
- `install.ps1` — installs the skill for the current Windows user into OpenCode and Hermes.

## One-command Windows / RDP install

Open PowerShell as Administrator under the same Windows account that runs OpenCode and Hermes, then paste this single line:

```powershell
$ErrorActionPreference='Stop'; [Net.ServicePointManager]::SecurityProtocol=[Net.SecurityProtocolType]::Tls12; $u='https://raw.githubusercontent.com/omar-priv/skills/main/web-craft/install.ps1'; $p=Join-Path $env:TEMP 'install-web-craft.ps1'; Invoke-WebRequest -UseBasicParsing -Uri $u -OutFile $p; Set-ExecutionPolicy -Scope Process Bypass -Force; try { & $p } finally { Remove-Item $p -Force -ErrorAction SilentlyContinue }
```

The installer copies the skill to:

- `$HOME\.config\opencode\skills\web-craft`
- `$HOME\.hermes\skills\web-craft`

Restart both agents afterwards. Elevation is not technically required for these per-user folders. If you use alternate credentials to elevate into a different Windows account, it will install into that other account's profile.

## Example

```text
Use @web-craft. Inspect my project first. Ask me for the visual direction if I have not specified it. Build a distinctive site with purposeful animations and real interactions, then run it, test desktop and mobile, fix root causes, rerun checks, and report only what you verified.
```
