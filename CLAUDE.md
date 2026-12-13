# Viral Tech Reels Kit — Claude Code Instructions

Follow `AGENTS.md` and `.agents/skills/viral-tech-reels/SKILL.md` strictly for every reel task.

## Workflow
1. Read `.agents/skills/viral-tech-reels/SKILL.md` and inspect `episodes/context-mode/` as the canonical template.
2. Research and verify all technical claims first, then author `episodes/<slug>/PLAN.md` and `episodes/<slug>/script.json`.
3. Run `python3 scripts/voice_timeline.py episodes/<slug>/script.json` to produce continuous `voice.wav` + `WordBoundary`-aligned `timeline.json`.
4. Author `episodes/<slug>/build.py` using `scripts/reel_shell.py` so every beat has custom UI cards, Coral/Cream/Dark alternation, matching character poses from `assets/character/poses/`, and cause-linked SFX.
5. Validate with `hyperframes check --json`, visually inspect `hyperframes snapshot` across all beats, render `--fps 30`, run `scripts/finalize_reel.py`, and pass `scripts/video_qa.py`.
