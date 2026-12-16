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

## 3. Real Topic Screenshots & `motionmaxxing` Curves
- **Always capture real product/repo screenshots** before building a topic reel:
  ```bash
  python3 scripts/capture_topic_media.py --episode episodes/<slug> --url "repo.png=https://github.com/org/repo" --url "site.png=https://example.com"
  ```
  Then embed them via `prop_assets.screenshot_card("assets/media/repo.png", "github.com/org/repo")`.
- **10 Character Poses** (`assets/character/poses/`): `point_up`, `shocked`, `thinking`, `explain`, `celebrate`, `confident`, `point_viewer`, `talking`, `smartphone`, `laptop`.
- **`motionmaxxing` Measured Easing Curves**: Include `prop_assets.MOTIONMAXXING_EASES_JS` to use `"mm.snapSettle"`, `"mm.softLand"`, `"mm.crashIn"`, `"mm.whip"`, and `"mm.accelExit"` in GSAP tweens.

## 4. Permanent Topic-Asset & Scriptwriting Workflow
1. **Script Gate (`scripts/script_lint.py`)**: Run `python3 scripts/script_lint.py episodes/<slug>/script.json` before `voice_timeline.py` to enforce a curiosity/what-if hook (`<= 9` words), tight beat length (`<= 10` words), zero AI cliches, and a clear CTA.
2. **Real Asset Sourcing (`scripts/capture_topic_media.py`)**: Capture live screenshots (`--url`), Wikimedia CC0/PD images (`--wikimedia`), or local B-roll clips. All sources & licenses are automatically logged in `episodes/<slug>/assets/media/SOURCES.json`.
3. **Custom Topic Visuals (`scripts/prop_assets.py`)**: Use `code_diff_card`, `github_pr_card`, `animated_chart`, `rough_highlight`, and `media_plate_card` (plus `image-generator` for bespoke hero illustrations when no screenshot exists).
