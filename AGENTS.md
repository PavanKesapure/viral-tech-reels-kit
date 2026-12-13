# Viral Tech Reels Kit — Agent Instructions

For **any** request to create or edit a 9:16 AI/tech reel in this repository:

1. **Read `LEARNINGS.md` and `.agents/skills/viral-tech-reels/SKILL.md` first**, along with its three reference files (`visual-grammar.md`, `voice-and-sfx.md`, `character-rig.md`).
2. **Study the golden working example** in `episodes/context-mode/` (`PLAN.md`, `script.json`, `build.py`) and the reference contact sheets in `references/sheets/` (`3_DgSYV3TGbEE_sheet.jpg` is the primary visual grammar).
3. **Read companion skills** as needed before rendering or QA:
   - `.agents/skills/hyperframes/SKILL.md` (HTML-to-video contract)
   - `.agents/skills/video-planning/SKILL.md`
   - `.agents/skills/motion-design-craft/SKILL.md`
   - `.agents/skills/voiceover-tts/SKILL.md` & `.agents/skills/audio-mixing/SKILL.md`
   - `.agents/skills/video-qa/SKILL.md`

## Non-Negotiable Rules (Every Episode, Every Agent)

- **Inspect References First**: Before writing any new episode, view `references/sheets/3_DgSYV3TGbEE_sheet.jpg`, `assets/character/pavan-character-sheet.jpg`, and `episodes/context-mode/build.py`. Scaffold new episodes with `python3 scripts/new_episode.py <slug>`.
- **Rapid Word-Synced Cuts**: 12–16 beats over ~18–26 s (`0.75s–1.9s` per beat) driven by `scripts/voice_timeline.py` (`edge-tts` `WordBoundary` on continuous sentences). Never build 6 slow 4-second slides.
- **Bespoke Scene UI**: Every beat gets custom HTML/CSS/SVG UI matching its exact claim (meters, chat threads, GitHub cards, interactive toggles, pipelines, terminals, before/after bars, iOS lock-screen DM CTA). Never copy-paste generic folder/pill templates across episodes.
- **Real Keyed Character Sprites**: Use the 5 transparent RGBA poses in `assets/character/poses/` (`point_up`, `shocked`, `thinking`, `explain`, `celebrate`) via `scripts/reel_shell.py`. Never replace the creator's character sheet with a generic flat SVG.
- **Surface Alternation & Symmetry**: Alternate `surf-coral`, `surf-cream`, `surf-dark`, ending on `surf-lock` (iOS `9:41` DM CTA). Keep headlines (`left: 80px; width: 920px`) and stage cards (`left: 96px; width: 888px`) symmetrically centered at `x = 540px`.
- **Mandatory Check -> Snapshot -> Sheet -> Render -> QA Loop**:
  1. `make check EP=<slug>` (`hyperframes check --json`) must return `ok: true` with `0` errors.
  2. Run `make snapshot EP=<slug> AT=<midpoints>` and `make sheet EP=<slug>`, then visually inspect `work/<slug>_sheet.jpg` **before** rendering MP4.
  3. Run `make render EP=<slug>` (`30 fps`, `finalize_reel.py` `-14 LUFS`, `video_qa.py`) and inspect `work/contact-sheets/<slug>-final_qa.jpg`.
- **Android / Termux Chromium Env**: When running `hyperframes` on Android/Termux, export:
  ```bash
  export PUPPETEER_EXECUTABLE_PATH="$(command -v headless_shell || command -v chromium)"
  export CHROMIUM_FLAGS="--no-sandbox --disable-gpu --disable-dev-shm-usage"
  ```
- **Easy Character Swap (Non-Tech Users)**: If the user drops an image in `assets/character/incoming/` or attaches a photo/character sheet asking to replace the character, follow `.agents/skills/viral-tech-reels/references/character-rig.md` — generate 5 `#00FF00` poses if you have an image-gen tool, or run `python3 scripts/swap_character.py --single <image> --handle @handle` (or `--auto`) directly, then inspect `work/character_key_qa.png`.
- **Self-Improvement Loop (Learn from Every Reel)**:
  1. Always read `LEARNINGS.md` before starting a new episode so past mistakes never repeat.
  2. Whenever `hyperframes check`, snapshot inspection, `video_qa.py`, or user feedback catches an issue, fix it AND record the takeaway via `python3 scripts/log_lesson.py --episode <slug> --title "..." --mistake "..." --fix "..." --rule "..."`.
  3. If a mistake is systemic (layout, contrast, audio, timing), update `scripts/reel_shell.py` or `.agents/skills/viral-tech-reels/` directly so all future reels inherit the improvement automatically.
- **Verify Claims**: Fact-check every repo name, command, metric, and benchmark before putting it on screen. Never invent fake star counts or stats.
