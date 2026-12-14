# Reference Video Benchmark Analysis (`@itsflxkzy` / `Hamza`)

Analysis of the 5 Instagram reference reels in `../AI-Tech-Video-Editor/input/reference/instagram/` and contact sheets in `references/sheets/`.

---

## 1. Quantitative Metrics (Measured via `ffprobe` & `ffmpeg`)

| Ref ID | Duration | Resolution / FPS | Loudness | Hard Scene Cuts (>0.28) | Likes | Comments | Core Format |
|---|---:|---|---|---:|---:|---:|---|
| `3_DgSYV3TGbEE` | 34.28 s | 1080×1920 @ 60 fps | -14.1 LUFS | 11 | **1,605** | **2,316** | Coral/Cream/Dark UI cards + iOS DM CTA |
| `2_DfH4hs2NTP0` | 30.42 s | 1080×1920 @ 60 fps | -14.1 LUFS | **16** | **1,115** | **2,662** | Curiosity-gap hook + elevator metaphor + `PART 1/6` |
| `4_DgclmGjDFui` | 41.15 s | 1080×1920 @ 60 fps | -14.1 LUFS | 5 | 779 | 433 | Top `@handle` pill + `#1..#5` listicle podiums |
| `5_DgkyivaCWc0` | 42.37 s | 1080×1920 @ 60 fps | -14.1 LUFS | 0 | 95 | 56 | Dark skeuomorphic UI + flying bird motif |
| `00001_Dgagr-NtT8y` | 44.91 s | 1080×1920 @ 60 fps | -14.1 LUFS | 0 | 84 | 271 | Paper folder + code split + `2.5M` analytics |

### Key Correlation
Reels with **11–16 hard visual/surface cuts** and **30–34 s runtime** (`3_DgSYV3TGbEE`, `2_DfH4hs2NTP0`) achieved **10×–19× higher engagement** than 42–45 s single-palette reels with 0 hard scene cuts (`00001_Dgagr-NtT8y`, `5_DgkyivaCWc0`).

---

## 2. Qualitative Breakdown

### A. Script & Hook
- **Winning pattern (`3_`, `2_`)**: Open with a concrete claim or curiosity gap in ≤8 words (`"Anthropic is giving away Claude Ultra for free"`, `"Give me the most boring topic..."`). Zero greeting or throat-clearing.
- **Weakness in `00001_` & `5_`**: Slower setup and longer mid-section explanations (>40 s) dilute retention before the CTA.

### B. Voice Quality & Delivery
- **Strengths**: Tight `-14.1 LUFS` loudness across all 5 references, zero dead air at frame 0, crisp sentence-to-sentence pacing.
- **Improvement for our kit**: Our `voice_timeline.py` uses `edge-tts` (`en-US-AndrewNeural` at `+12%`) with `0.12s` sentence gaps. Adding optional per-sentence `rate`/`pitch` energy and strict leading-silence trimming (`<0.08s` audio onset) tightens hook punch.

### C. Visuals & Editing
- **Winning pattern (`3_`, `2_`)**: High-contrast Coral (`#D9684B`) / Cream (`#FAF7F2`) / Dark (`#18181B`) surface alternation, centered 920px headlines with tilted highlight pill, and topic-authentic UI mockups (pricing tables, iMessage chats, GitHub PR lists, usage sliders).
- **Mistakes observed in `5_` & `00001_`**:
  - `5_` uses dark-on-dark skeuomorphic cards with small bottom captions, reducing scannability on mobile.
  - `00001_` has overlapping kinetic text layers on Cream/Dark mid-beats.

### D. Transitions, Animations & Sound Effects
- **Winning pattern**: Beat cuts aligned to exact word boundaries (`0.75s–1.8s` per beat), springy card pop-ins (`back.out(1.5)`), subtle presenter pose swaps (`point_up`, `shocked`, `explain`, `thinking`, `celebrate`), and layered whoosh/pop/click/impact SFX over `-22 LUFS` lofi bed.
- **Mistakes observed in our earlier baseline**:
  - `video_qa.py` only checked technical specs (resolution, fps, LUFS, black/freeze) — it did not score hook motion, cut rhythm, surface alternation, or tail dead-time.

---

## 3. GitHub Tools Evaluated & Integrated

| GitHub Reference | Capability Studied | How Integrated into `viral-tech-reels-kit` |
|---|---|---|
| `itzjk/hookcheck` | First-1.5s visual motion delta, first-frame brightness, audio onset latency | Implemented in `scripts/reel_analyzer.py` (`hook_score` / 25 pts) |
| `Sehrish64/reel-hook-analyzer` | Pre-publish 0–100 scoring across hook, pacing, and audio energy with actionable fixes | Implemented in `scripts/reel_analyzer.py` (`total_score` / 100 + `recommendations`) |
| `opus-pro/reel-runbook` | Tail dead-time detection, mid-clip dead-air check, explicit edit timestamps | Implemented in `scripts/reel_analyzer.py` (`audio_hygiene` + `pacing_score`) |
