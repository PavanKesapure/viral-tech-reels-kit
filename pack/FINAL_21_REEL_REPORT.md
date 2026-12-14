# 7-Day 21-Reel Production & Continuous Improvement Report

All 21 reels built, rendered at 1080×1920 @ 30 fps, normalized to -14 LUFS, QA-checked with `video_qa.py`, and scored with `reel_analyzer.py`.

| # | Episode | Dur | Score | Hook | Pacing | Hook Δ | Beats | Max Beat | Surf Switch | SVGs | LUFS | Mistakes |
|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 01 | `day01-r01-aider-git` | 23.2s | **87/100** | 17/25 | 20/25 | 2.57 | 15 | 2.62s | 0.71 | 24 | -14.0 | 2 |
| 02 | `day01-r02-cline-vscode` | 22.7s | **95/100** | 25/25 | 20/25 | 3.01 | 14 | 2.98s | 0.85 | 25 | -14.2 | 1 |
| 03 | `day01-r03-goose-block` | 22.7s | **95/100** | 25/25 | 20/25 | 3.82 | 15 | 2.69s | 0.93 | 23 | -14.3 | 1 |
| 04 | `day02-r01-ollama-local` | 20.2s | **100/100** | 25/25 | 25/25 | 4.08 | 14 | 2.29s | 1.0 | 19 | -14.2 | 0 |
| 05 | `day02-r02-unsloth-finetune` | 22.4s | **100/100** | 25/25 | 25/25 | 4.08 | 15 | 2.31s | 1.0 | 21 | -14.2 | 0 |
| 06 | `day02-r03-exo-cluster` | 24.1s | **100/100** | 25/25 | 25/25 | 3.98 | 16 | 2.49s | 1.0 | 20 | -14.3 | 0 |
| 07 | `day03-r01-browser-use` | 22.3s | **95/100** | 25/25 | 20/25 | 4.05 | 15 | 2.62s | 1.0 | 22 | -14.3 | 1 |
| 08 | `day03-r02-crawl4ai-web` | 24.3s | **100/100** | 25/25 | 25/25 | 4.21 | 15 | 2.48s | 1.0 | 21 | -14.5 | 0 |
| 09 | `day03-r03-stagehand-sdk` | 22.4s | **100/100** | 25/25 | 25/25 | 3.91 | 14 | 2.39s | 0.92 | 19 | -14.1 | 0 |
| 10 | `day04-r01-docling-ibm` | 21.9s | **100/100** | 25/25 | 25/25 | 36.59 | 14 | 2.27s | 1.0 | 21 | -14.0 | 0 |
| 11 | `day04-r02-mem0-memory` | 22.2s | **100/100** | 25/25 | 25/25 | 35.59 | 14 | 2.39s | 1.0 | 19 | -14.3 | 0 |
| 12 | `day04-r03-lightrag-graph` | 17.0s | **100/100** | 25/25 | 25/25 | 35.27 | 13 | 2.04s | 1.0 | 21 | -14.0 | 0 |
| 13 | `day05-r01-kokoro-tts` | 18.7s | **100/100** | 25/25 | 25/25 | 3.76 | 13 | 2.07s | 1.0 | 20 | -14.1 | 0 |
| 14 | `day05-r02-bolt-diy` | 19.5s | **100/100** | 25/25 | 25/25 | 3.75 | 13 | 2.44s | 1.0 | 22 | -14.1 | 0 |
| 15 | `day05-r03-21st-magic` | 18.8s | **100/100** | 25/25 | 25/25 | 3.94 | 12 | 2.22s | 1.0 | 17 | -14.2 | 0 |
| 16 | `day06-r01-n8n-workflows` | 19.2s | **100/100** | 25/25 | 25/25 | 3.92 | 12 | 2.03s | 1.0 | 21 | -13.9 | 0 |
| 17 | `day06-r02-promptfoo-eval` | 17.5s | **100/100** | 25/25 | 25/25 | 4.02 | 12 | 2.24s | 1.0 | 16 | -14.0 | 0 |
| 18 | `day06-r03-fabric-prompts` | 17.8s | **100/100** | 25/25 | 25/25 | 4.07 | 12 | 2.46s | 1.0 | 19 | -14.3 | 0 |
| 19 | `day07-r01-mcp-servers` | 19.5s | **100/100** | 25/25 | 25/25 | 3.9 | 12 | 2.46s | 1.0 | 21 | -14.1 | 0 |
| 20 | `day07-r02-repomix-codebase` | 19.9s | **100/100** | 25/25 | 25/25 | 4.15 | 12 | 2.48s | 1.0 | 19 | -14.0 | 0 |
| 21 | `day07-r03-langgraph-agents` | 17.6s | **100/100** | 25/25 | 25/25 | 4.03 | 12 | 2.48s | 1.0 | 18 | -14.2 | 0 |

## Continuous Self-Improvement Progression (R01 → R21)
1. **R01 (`87/100`)**: Caught plateaued Beat 1 motion (`hook_motion_delta: 2.57 < 3.0`) and a `2.62s` static beat. Added continuous `0.05–1.45s` motion sweeps + logged rule in `LEARNINGS.md`.
2. **R02 (`95/100`)**: Hook jumped to `25/25` (`3.01`), `surface_switch_ratio` rose to `0.85`, and `380px+` tall cards eliminated vertical dead space. Caught `2.98s` CTA beat.
3. **R03 (`95/100`)**: `hook_motion_delta` climbed to `3.82`, `surface_switch_ratio` to `0.93`.
4. **R04–R06 (Day 2: `100/100`, `100/100`, `100/100`)**: Introduced pre-render `timeline.json` beat-duration check + animated speed/VRAM bar charts.
5. **R07 (`95/100`) -> R08–R09 (`100/100`, `100/100`)**: Enforced strict `assert max_beat_s <= 2.50` pre-render gate so long beats are caught in 15s before rendering.
6. **R10–R21 (Days 4–7: Twelve consecutive `100/100` reels)**: Enforced `<=11` word sentences, `1.00` surface alternation ratio, `16–22` unique bundled SVG assets per reel, and `-14.5` to `-13.9` LUFS.
