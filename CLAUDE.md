# Viral Tech Reels Kit — Claude Code Instructions

Follow `AGENTS.md` and `.agents/skills/viral-tech-reels/SKILL.md` strictly for every reel task.

## Workflow
1. Read `LEARNINGS.md` and `.agents/skills/viral-tech-reels/SKILL.md`, and inspect `episodes/context-mode/` as the canonical template.
2. Research and verify all technical claims first, scaffold with `python3 scripts/new_episode.py <slug>`, and author `PLAN.md` + `script.json`.
3. Run `python3 scripts/voice_timeline.py episodes/<slug>/script.json` to produce continuous `voice.wav` + `WordBoundary`-aligned `timeline.json`.
4. If replacing the presenter, use `scripts/swap_character.py` (`references/character-rig.md`).
5. Author `episodes/<slug>/build.py` using `scripts/reel_shell.py` so every beat has custom UI cards, Coral/Cream/Dark alternation, matching character poses from `assets/character/poses/`, and cause-linked SFX.
6. Validate with `make check EP=<slug>`, visually inspect `make snapshot` + `make sheet EP=<slug>`, render via `make render EP=<slug>`, and log repeatable takeaways with `scripts/log_lesson.py`.
