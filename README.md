# Viral Tech Reels Kit

Code-rendered 9:16 AI/tech Instagram Reels, YouTube Shorts, and TikTok explainers — built with **HyperFrames + GSAP + `edge-tts` (`WordBoundary`) + FFmpeg**, with **zero paid AI video models**.

## Why This Kit Exists
Generic AI-generated reels fail because they use slow 4-second slides, repeated template cards, and crude SVG avatars. This repository encodes the exact skills, instructions, scripts, and character pipeline so **any coding agent** (Gemini / AntiGem, Claude Code, Codex, OpenCode, Cursor) reproduces the same studio-grade pacing and visual craft:

- **12–16 rapid beats (`0.75s–1.9s`)** synced to exact `WordBoundary` offsets from a continuous neural voiceover.
- **Alternating Coral / Cream / Dark surfaces** + iOS `9:41` Lock Screen DM CTA (`references/sheets/3_DgSYV3TGbEE_sheet.jpg`).
- **Bespoke scene-specific UI mockups** (context meters, chat threads, GitHub cards, cursor toggles, pipelines, terminals, before/after bars).
- **Multi-pose keyed character sprites** (`assets/character/poses/*.png`) generated from a character sheet (`assets/character/pavan-character-sheet.jpg`).
- **Automated FFmpeg QA & `-14 LUFS` mastering**.

## Quickstart

### 1. Prerequisites
- **Node.js** + `hyperframes` CLI (`npm i -g hyperframes`) + headless Chromium
- **Python 3.10+** (`pip install -r requirements.txt`)
- **FFmpeg & FFprobe**

### 2. Build & Verify the Included Golden Example (`context-mode`)
```bash
python3 -m unittest discover -s tests -v
make check EP=context-mode
make render EP=context-mode
```
Output lands in `output/context-mode-final.mp4`, `output/context-mode-final.poster.jpg`, and `work/contact-sheets/context-mode-final_qa.jpg`.

### 3. Make a New Episode (or Ask Any AI Agent)
Just prompt your agent:
> *"Make a 9:16 reel on `<trending topic>` following `AGENTS.md` and `viral-tech-reels` skill."*

Or run manually:
1. Create `episodes/<slug>/PLAN.md` and `episodes/<slug>/script.json`.
2. `python3 scripts/voice_timeline.py episodes/<slug>/script.json`
3. Author `episodes/<slug>/build.py` using `scripts/reel_shell.py`.
4. `make check EP=<slug>` -> inspect `make snapshot EP=<slug> AT=...` -> `make render EP=<slug>`.

### 4. Swap Your Own Character
Generate 5 waist-up poses (`point_up`, `shocked`, `thinking`, `explain`, `celebrate`) on a solid `#00FF00` green background and run `scripts/prep_character_sprites.py`. See `.agents/skills/viral-tech-reels/references/character-rig.md`.
