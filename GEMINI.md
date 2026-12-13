# Viral Tech Reels Kit — Gemini Instructions

Follow `AGENTS.md` and `.agents/skills/viral-tech-reels/SKILL.md` strictly for every reel task.

## Quick Entry Checklist
1. Read `LEARNINGS.md` and `.agents/skills/viral-tech-reels/SKILL.md` + `references/{visual-grammar,voice-and-sfx,character-rig}.md`.
2. Verify topic facts with web search or source docs; scaffold `episodes/<slug>/` with `python3 scripts/new_episode.py <slug>`.
3. Generate continuous `WordBoundary` audio + timeline: `python3 scripts/voice_timeline.py episodes/<slug>/script.json`.
4. If the user provided a new character image, swap it via `scripts/swap_character.py` (`character-rig.md`).
5. Build `episodes/<slug>/build.py` on top of `scripts/reel_shell.py` with 12–16 bespoke UI beats (mirroring `episodes/context-mode/build.py` and `references/sheets/3_DgSYV3TGbEE_sheet.jpg`).
6. Run `make check EP=<slug>` (`0` errors) and visually inspect `make snapshot` + `make sheet EP=<slug>` before rendering.
7. Finalize with `make render EP=<slug>` (`-14 LUFS`, `video_qa.py`), and log any fixes/insights via `scripts/log_lesson.py`.
