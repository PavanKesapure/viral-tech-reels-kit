# Viral Tech Reels Kit — Gemini Instructions

Follow `AGENTS.md` and `.agents/skills/viral-tech-reels/SKILL.md` strictly for every reel task.

## Quick Entry Checklist
1. Read `.agents/skills/viral-tech-reels/SKILL.md` + `references/{visual-grammar,voice-and-sfx,character-rig}.md`.
2. Verify topic facts with web search or source docs; write `episodes/<slug>/PLAN.md` and `episodes/<slug>/script.json`.
3. Generate continuous `WordBoundary` audio + timeline: `python3 scripts/voice_timeline.py episodes/<slug>/script.json`.
4. Build `episodes/<slug>/build.py` on top of `scripts/reel_shell.py` with 12–16 bespoke UI beats (mirroring `episodes/context-mode/build.py` and `references/sheets/3_DgSYV3TGbEE_sheet.jpg`).
5. Run `hyperframes check --json` (`0` errors) and inspect a multi-beat snapshot contact sheet before running `hyperframes render`.
6. Finalize with `scripts/finalize_reel.py` (`-14 LUFS`) and verify with `scripts/video_qa.py` + `python3 -m unittest discover -s tests -v`.
