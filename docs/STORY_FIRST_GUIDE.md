# Story-First Angle & `@itsflxkzy` Motion Guide

Extracted from `@itsflxkzy`'s top-performing reels (`3_DgSYV3TGbEE`: 1,605 likes / 2,316 comments; `2_DfH4hs2NTP0`: 1,115 likes / 2,662 comments).

## 1. Story-First Curiosity Hook (Instead of Feature Lists)
Never open with `"Meet X, it has features A, B, C"`. Pick one of 3 proven angles:
1. **Hidden Free Offer / Value Shock**: `"Anthropic is giving away $1,200 of Claude Ultra for free — and almost nobody knows."`
2. **Boring-Topic Curiosity Gap**: `"I gave Claude one word — Elevators — and it found a terrifying question..."`
3. **Myth / Contrarian Reveal**: `"It's not an AI video model. Every frame is written in code so nothing melts."`

## 2. `@itsflxkzy` Visual Upgrades Available in `reel_shell.py`
- **Two-Tier Kinetic Type**: `<span class="k-setup">Setup line</span><span class="k-stamp">BIG PUNCH</span>`
- **Persistent Connected Rig**: Anchor a central device/cabinet/folder with a red cable or morphing LED marquee across multiple beats.
- **Halftone Dot Wipe**: Pass `halftone_at=[s[2], s[6], s[10]]` to `reel_shell.render_composition(...)`.
- **Chapter & Handle Chrome**: Pass `handle_pill=True` and `chapter_labels=[...]` (`PART 1/5 .. 5/5`).
- **60 fps Final Master**: `make render EP=<slug> FPS=60` + `make grade EP=<slug>`.
