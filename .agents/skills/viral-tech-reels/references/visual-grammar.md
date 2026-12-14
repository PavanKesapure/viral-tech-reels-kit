# Visual Grammar (`3_DgSYV3TGbEE` + DM CTA)

## Surface Alternation
Alternate surfaces across beat groups so the viewer's eye resets every 2–3 seconds:
1. `surf-coral`: `#E47659 -> #D45F42` radial gradient, `#FFFDF8` headline, white `.hl` pill with `#D45F42` text (`rotate(-1.2deg)`). Use for the hook and `$0` / Open Source / big offer beats.
2. `surf-cream`: `#F4F1EA` warm paper with `28px` dot grid (`rgba(20,20,20,0.16)`, `1.6px`), `#141414` ink, coral `#D9684B` `.hl` pill with `#FFFDF8` text. Use for tool stacks, checklists, architecture pipelines, and terminals.
3. `surf-dark`: `#261C19 -> #141414` radial spotlight, `#F5F2EA` headline, coral `.hl` pill. Use for dark-mode GitHub repos, toggles, before/after bar comparisons, and giant `%` payoff stats.
4. `surf-lock`: `#3D231A -> #0D0D0E` deep vignette for the final iOS Lock Screen DM CTA (`9:41` + notification card with `@pvntypo` avatar + link preview + `Comment "<KEYWORD>"` pill).

## Geometry & Safe Zones (1080×1920)
- **Progress hairline**: `left: 96px; right: 96px; top: 186px; height: 4px;` (automatically switches track/fill contrast when entering `surf-cream`).
- **Headline**: `left: 80px; width: 920px; top: 236px; text-align: center; font-size: 70px; font-weight: 700; letter-spacing: -0.035em;`
- **Stage**: `left: 96px; width: 888px; top: 410px; height: 830px;`
- **Presenter**: `left: 50%; bottom: -10px; transform: translateX(-50%); width: 670px; height: 670px; z-index: 45;`

## Motion Principles
- Headlines: `y: 28 -> 0`, `opacity: 0 -> 1` (`0.26s`, `power3.out`) + `.hl` pop `scale: 0.84 -> 1` (`0.30s`, `back.out(2.2)`).
- UI cards: `y: 40 -> 0`, `scale: 0.93 -> 1`, `0.26–0.34s` — fast enough to settle inside `0.8s–1.3s` beats.
- Micro-interactions inside beats: animated cursor moving & clicking toggles/buttons, progress meters filling, chat bubbles popping sequentially, stamped badges (`scale: 1.85 -> 1`) slamming on key claims, seeded confetti on payoff beats.
- High-motion asset-rich polish (see `episodes/shannon-pentester/build.py`): continuous camera micro-zoom (`scale: 1 -> 1.032` on `#bi<N>`), live ticking numeric counters, self-drawing SVG sparklines (`stroke-dashoffset`), floating SVGL/Lucide orbit chips (`data-layout-allow-overlap`), laser code scans (`z-index: 1` behind `<pre data-layout-allow-occlusion>`), and elastic card micro-shake on stamp slams.
- Never tween `display`, `visibility`, or `autoAlpha` on `.clip` elements (`HyperFrames` manages `.clip` visibility from `data-start` and `data-duration`).
- Always pass `immediateRender: false` on repeated `tl.fromTo("#pavanPop", ...)` calls after the first one so `seek(0)` stays clean.

## Bundled Visual Assets (`reel_shell.py` syncs into `assets/`)
- **Fonts**: `Sans` (Inter), `Grotesk` (Space Grotesk), `Mono` (JetBrains Mono), `Serif` (Instrument Serif — great for editorial quote/offer reveals), `Condensed` (Barlow Condensed — great for bold uppercase poster hooks).
- **AI & Tech Logos (`assets/logos/*.svg`)**: 44 official SVGL marks (`claude-ai-icon.svg`, `claude-code.svg`, `anthropic_black.svg`, `openai.svg`, `gemini.svg`, `cursor_dark.svg`, `copilot.svg`, `github_dark.svg`, `docker.svg`, `python.svg`, `sqlite.svg`, `vscode.svg`, etc.).
- **UI Icons (`assets/icons/*.svg`)**: 44 Lucide icons (`terminal.svg`, `database.svg`, `shield-check.svg`, `lock.svg`, `search.svg`, `folder.svg`, `git-pull-request.svg`, `sparkles.svg`, `zap.svg`, `bell.svg`, etc.).
