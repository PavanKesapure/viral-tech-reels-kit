---
name: viral-tech-reels
description: Build 9:16 faceless AI/tech Instagram Reels, YouTube Shorts, and TikTok explainers in the rapid UI-card + creator-presenter style (reference 3_DgSYV3TGbEE + iOS DM CTA). Use for any request to make a viral tech reel from a trending topic using HyperFrames, GSAP, continuous edge-tts WordBoundary timing, keyed character pose sprites, and FFmpeg QA.
---

# Viral Tech Reels — Production Playbook

Every episode produced with this skill is code-rendered (`1080×1920`, `30 fps`, H.264 + AAC, `-14 LUFS`) with **zero AI video-model footage**. The visual grammar matches `references/sheets/3_DgSYV3TGbEE_sheet.jpg`: rapid `0.8s–1.8s` micro-beats, alternating Coral / Cream / Dark surfaces, bespoke domain-authentic UI mockups, and an expressive multi-pose 2D character presenter anchored bottom-center.

## Non-Negotiable Quality Rules (Anti-Slop Guardrails)

1. **Never reuse generic card templates across beats.** Every beat must have a bespoke, domain-authentic UI visual (context meters, chat threads, GitHub cards, interactive cursor toggles, architecture pipelines, SQLite/terminal windows, before/after bars, iOS lock-screen notifications) — never 6 generic `.folder`/`.pill` slides.
2. **Never use slow 3–4 second static slides.** Break 18–26 s into **12–16 rapid visual beats** (`0.75s–1.9s` each), cutting on exact `WordBoundary` timestamps from a continuous `edge-tts` take.
3. **Never replace the creator's character sheet with a flat geometric SVG.** Always use high-res keyed transparent PNG sprites matching the character sheet (`assets/character/poses/*.png`) and switch poses (`point_up`, `shocked`, `thinking`, `explain`, `celebrate`) to match emotion.
4. **Always center symmetrically around `x = 540px`.** Headlines at `left: 80px; width: 920px; top: 236px` and stage cards at `left: 96px; width: 888px; top: 410px` keep UI safely inside 9:16 safe zones while aligning perfectly with the bottom-center presenter (`width: 670px`).
5. **Always verify visually before final render.** Stitch a contact sheet of all 15 beats via `hyperframes snapshot` and inspect it before rendering the MP4; run `finalize_reel.py` and `video_qa.py` before delivering.

## 6-Step Workflow

### Step 1: Read Learnings, Inspect References, Research & Plan
- Read `LEARNINGS.md` first so past mistakes are never repeated.
- View `references/sheets/3_DgSYV3TGbEE_sheet.jpg`, `assets/character/pavan-character-sheet.jpg`, and `episodes/context-mode/build.py`.
- Verify every number, CLI command, and repo detail via web search or source docs before writing copy.
- Scaffold with `python3 scripts/new_episode.py <slug>`, then fill `episodes/<slug>/PLAN.md` (brief, verified claims, 12–16 beat table) and `episodes/<slug>/script.json` (4–6 natural spoken sentences + `WordBoundary` anchors). See `references/voice-and-sfx.md`.

### Step 2: Generate Continuous Voice & Timeline
```bash
python3 scripts/voice_timeline.py episodes/<slug>/script.json
```
Produces `episodes/<slug>/assets/voice.wav`, `episodes/<slug>/timeline.json`, and `captions.srt/.vtt`.

### Step 3: Verify Character Sprites
- Default presenter sprites live in `assets/character/poses/` (`point_up.png`, `shocked.png`, `thinking.png`, `explain.png`, `celebrate.png`, `avatar.png`).
- If swapping in a new creator character sheet, generate green-screen (`#00FF00`) poses and run `python3 scripts/prep_character_sprites.py`. See `references/character-rig.md`.

### Step 4: Build Bespoke Beats Using `scripts/reel_shell.py`
- Write `episodes/<slug>/build.py` defining each beat's `(surface, pose, headline_html, stage_html)`, custom CSS, GSAP micro-animations, and cause-linked SFX (`pop`, `click`, `whoosh`, `thump`).
- Run `python3 episodes/<slug>/build.py` to bootstrap assets and generate `episodes/<slug>/index.html`.
- See `references/visual-grammar.md` for surface alternation, headline `.hl` pills, card depths, and the Beat 15 iOS Lock Screen DM CTA.

### Step 5: Check & Visual Snapshot Loop
```bash
make check EP=<slug>
make snapshot EP=<slug> AT=<comma-separated beat midpoints>
make sheet EP=<slug>
```
- `hyperframes check` must report `ok: true` with `0` errors (`layout`, `motion`, `contrast`, `audio`, `runtime`, `lint`).
- Visually inspect `work/<slug>_sheet.jpg` for: unique topic-specific UI on every beat, centered `x=540` alignment, alternating Coral/Cream/Dark surfaces, zero overlap with Pavan, and zero green-screen halos before rendering.

### Step 6: Render, Loudnorm, QA Gate & Retro Learning
```bash
make render EP=<slug>
```
Inspect the rendered MP4 contact sheet (`work/contact-sheets/<slug>-final_qa.jpg`) before reporting completion.

**Self-Improvement Step**: Whenever `hyperframes check`, snapshot inspection, `video_qa.py`, or user feedback reveals a flaw or improvement, fix it, log the rule via `python3 scripts/log_lesson.py --episode <slug> --title "..." --mistake "..." --fix "..." --rule "..."`, and upgrade `scripts/reel_shell.py` or `SKILL.md` if systemic.

## Companion Skills in `.agents/skills/`
- `hyperframes` / `hyperframes-cli` / `hyperframes-registry` — composition contract, CLI commands, reusable blocks.
- `video-planning`, `motion-design-craft`, `voiceover-tts`, `audio-mixing`, `video-qa`.
