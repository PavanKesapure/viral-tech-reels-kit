# Kit Learnings & Continuous Improvement Log

**Every agent MUST read this file before planning a new reel**, and append new entries via `python3 scripts/log_lesson.py` whenever a render, QA check, or user review uncovers a repeatable mistake or better pattern.

---

## Baseline Lessons (Seeded from Early Episodes)

### [2026-12-13] Generic card templates make every reel look like AI slop
- **Mistake**: Reusing the same 4 CSS card types (`.folder`, `.pill`, `.term`, `.stat`) across episodes made consecutive reels look identical and bare.
- **Rule**: Every beat in `episodes/<slug>/build.py` must use a bespoke, topic-authentic UI mockup (meters, chat bubbles, GitHub repo cards, interactive cursor toggles, pipelines, terminals, bar comparisons, iOS `9:41` DM CTA).

### [2026-12-13] Slow 3–4 second slides kill retention
- **Mistake**: Synthesizing 6 isolated sentences with `0.28s` pauses produced sluggish ~4-second static shots.
- **Rule**: Synthesize 4–6 natural continuous sentences and cut **12–16 visual beats** (`0.75s–1.9s` each) on exact `WordBoundary` offsets via `scripts/voice_timeline.py`.

### [2026-12-13] Flat SVG mascots break character-sheet fidelity
- **Mistake**: Hand-drawing an approximate chibi SVG diverged sharply from the creator's illustrated character sheet (`assets/character/pavan-character-sheet.jpg`).
- **Rule**: Always render keyed transparent PNG sprites (`assets/character/poses/*.png`) generated via `scripts/swap_character.py` / `prep_character_sprites.py`.

### [2026-12-13] Asymmetric safe-zone offsets misalign headlines and cards
- **Mistake**: Using `left: 120px; width: 768px` centered UI at `x = 504px` while the presenter sat at `x = 540px`.
- **Rule**: Always center headlines (`left: 80px; width: 920px`) and stage cards (`left: 96px; width: 888px`) symmetrically around `x = 540px`.

### [2026-12-13] Outer flood-fill alone misses enclosed green-screen holes
- **Mistake**: Flood-filling only from image corners left tiny green pockets between arms/torso and hair locks.
- **Rule**: `prep_character_sprites.py` and `swap_character.py` also key enclosed green pockets and inspect `work/character_key_qa.png` on Coral, Cream, and Dark tiles.

---

## Agent-Logged Retrospectives (Newest Below)
