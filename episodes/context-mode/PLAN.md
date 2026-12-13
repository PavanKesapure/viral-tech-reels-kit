# Plan — Context Mode (`mksglu/context-mode`) Reel (9:16, 30 fps)

## 1. Brief

```
Goal:      Show developers why AI coding agents waste tokens on raw tool logs and how mksglu/context-mode cuts context bloat ~98% locally with SQLite FTS5; CTA Comment CONTEXT for DM link.
Audience:  AI builders / coding-agent users (Claude Code, Gemini CLI, Cursor, Copilot CLI) on Instagram Reels / Shorts.
Platform:  Instagram Reels / YouTube Shorts / TikTok — 1080x1920 (9:16), 30 fps, H.264 + AAC, -14 LUFS, SRT sidecar.
Length:    ~22–25 s (15 rapid visual beats, ~1.2–1.8 s average shot, matching ref 3_DgSYV3TGbEE).
Tone:      Fast, punchy, tactile, high-contrast editorial UI breakdown; Cream (#F4F1EA) / Coral (#E2603F) / Dark (#141414) alternation + DM Lock Screen CTA.
```

## 2. Script (56 words, ~22 s at +12% edge-tts)

Continuous natural sentences (visual beats cut on exact spoken word boundaries):
1. "Your AI coding agent is burning tokens on giant logs."
2. "Every tool call causes agent amnesia."
3. "Until Context Mode."
4. "Instead of dumping raw outputs in chat, it indexes them locally and shrinks three hundred fifteen kilobytes down to five."
5. "Works inside Claude Code with one command install. Free and open source."
6. "Comment CONTEXT and I'll DM you the link."

## 3. 15-Beat Storyboard

| # | Anchor spoken phrase | Surface | Headline on screen | Custom UI / Visual | Pavan Pose |
|---|---|---|---|---|---|
| 1 | Your AI coding agent | Coral `#D9684B` | `Your AI coding agent` | Crisp agent badge cluster (`Claude Code`, `Gemini`, `Cursor`) + typing cursor | `point-up` |
| 2 | is burning tokens | Coral `#D9684B` | `is burning [tokens.]` | White card: Context Window Meter jumping `18% -> 94% FULL` + cost counter | `shock` |
| 3 | on giant logs. | Coral `#D9684B` | `on giant [logs.]` | iMessage/Chat card (`agent chat >`) flooded by `315 KB` raw log dump | `shock` |
| 4 | Every tool call | Cream `#F4F1EA` | `Every tool call` | Stacked trace cards (`Read`, `Playwright`, `npm test`) filling bar | `think` |
| 5 | causes agent amnesia. | Cream `#F4F1EA` | `causes [amnesia.]` | Alert card: `Context Compacted` · `Forgot auth.ts` · red warning stamp | `think` |
| 6 | Until Context Mode. | Dark `#141414` | `Until [Context Mode.]` | GitHub dark repo card (`mksglu/context-mode`, `MIT`, `0 Telemetry`) | `point-up` |
| 7 | Instead of dumping | Dark `#141414` | `Instead of [dumping]` | Interactive toggle card: `Raw Output` OFF, `ctx_execute` Sandbox ON + cursor | `point-up` |
| 8 | raw outputs in chat, | Cream `#F4F1EA` | `raw outputs [in chat,]` | 3-node pipeline card: `Tool Call -> Sandbox -> Summary Only` | `explain` |
| 9 | it indexes locally | Cream `#F4F1EA` | `it indexes [locally]` | SQLite FTS5 card (`~/.context-mode`, `BM25`, `Porter Stemming`, `0 API calls`) | `explain` |
| 10 | and shrinks 315 KB | Dark `#141414` | `and shrinks [315 KB]` | Dark Before/After bar comparison (`315 KB` vs `5.4 KB` sliver) | `point-up` |
| 11 | down to five. | Dark `#141414` | `down to [5.4 KB.]` | Giant payoff stat: `98%` less context used + floating tech pills | `thumbs-up` |
| 12 | Works inside Claude Code | Cream `#F4F1EA` | `Works in [Claude Code,]` | Integration checklist card (`Claude Code`, `Gemini CLI`, `Copilot CLI`, `OpenCode`) | `thumbs-up` |
| 13 | with one command install. | Cream `#F4F1EA` | `one command [install.]` | macOS terminal card with `/plugin marketplace add mksglu/context-mode` + cursor | `point-up` |
| 14 | Free and open source. | Coral `#D9684B` | `Free. [Open source.]` | Giant `$0` + `100% Local` + `github.com/mksglu/context-mode` card | `thumbs-up` |
| 15 | Comment CONTEXT and I'll DM you the link. | Dark Lock Screen | `I'll DM you [the link.]` | iOS Lock Screen `9:41` + `@pvntypo` DM notification + `Comment CONTEXT` pill | `phone-point` |

## 4. Asset & Audio Checklist

- Voiceover: `edge-tts` (`en-US-AndrewNeural`, `+12%`) continuous sentences + `WordBoundary` JSON -> `assets/voice.wav`, `timeline.json`, `captions.srt/.vtt`
- Music bed: `assets/music/lofi_tech_bed.wav` ducked under speech (`0.12` base volume, fades)
- SFX: `assets/sfx/whoosh.wav`, `pop.wav`, `click.wav`, `thump.wav` synced to cuts & UI actions
- Fonts: `assets/fonts/SpaceGrotesk-Variable.ttf`, `Inter-Variable.ttf`, `JetBrainsMono-Variable.ttf`
- Presenter: Custom upgraded Pavan SVG rig (5 poses, outlines, shading, RMS lip-sync, blinks)
- QA: `hyperframes check --json` (`ok: true`), `hyperframes snapshot`, `scripts/finalize_reel.py` (`-14 LUFS`, 0 black frames)
