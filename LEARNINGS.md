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

### [2026-12-13] (shannon-pentester) Layer animated scanlines behind code text and avoid translucent coral pills
- **Mistake**: Animated laser bar above <pre> triggered text_occluded, and white text on rgba(255,253,248,0.20) over coral scored 2.42:1 contrast
- **Fix**: Put scan beam at z-index: 1 behind <pre data-layout-allow-occlusion> (z-index: 2) and switched pills on coral to solid #1C1C21 or #B91C1C
- **Rule**: Always place moving overlays behind text with data-layout-allow-occlusion and use solid high-contrast badges (>=3:1) over coral backgrounds

### [2026-12-14] (shannon-pentester) Omit lock-screen date and clock from Beat 15 DM CTA
- **Mistake**: Showing a hardcoded date and 9:41 clock above the DM notification looked dated and cluttered the CTA phone card
- **Fix**: Removed .ios-clock (.ios-date and .ios-time) from ios_dm_cta_html in scripts/reel_shell.py
- **Rule**: Keep the Beat 15 DM CTA phone card focused solely on the DM notification preview and Comment CTA pill without date or clock

### [2026-12-14] (day01-r01-aider-git) Keep Beat 1 motion active across 0-1.5s and cap every beat <=2.2s
- **Mistake**: Beat 1 entrance finished at 0.53s (hook_motion_delta 2.57 < 3.0) and one beat hit 2.62s
- **Fix**: Add continuous 0.05-1.45s bob/sweep tweens in Beat 1 and place tighter WordBoundary anchors
- **Rule**: Target hook_motion_delta >= 5.0 and max_beat_s <= 2.2s in every reel
