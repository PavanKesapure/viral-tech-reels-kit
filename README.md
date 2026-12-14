<div align="center">

# 🎬 Viral Tech Reels Kit

**Build studio-grade, code-rendered `9:16` AI & tech reels from a single prompt — with any coding agent.**

*Zero paid AI video models. Zero garbled text. Every frame is deterministic HTML + CSS + GSAP, synced to `edge-tts` WordBoundary timestamps, and mastered to `-14 LUFS`.*

<p>
  <img src="https://img.shields.io/badge/Renderer-HyperFrames_%2B_GSAP-D9684B?style=for-the-badge" alt="HyperFrames + GSAP" />
  <img src="https://img.shields.io/badge/Format-1080×1920_·_30fps-141414?style=for-the-badge" alt="1080x1920 30fps" />
  <img src="https://img.shields.io/badge/Voice-edge--tts_WordBoundary-2563EB?style=for-the-badge" alt="edge-tts WordBoundary" />
  <img src="https://img.shields.io/badge/Loudness--14_LUFS-15803D?style=for-the-badge" alt="-14 LUFS" />
  <img src="https://img.shields.io/badge/Render_Cost-%240_Local-F59E0B?style=for-the-badge" alt="$0 Local" />
</p>

<p>
  <a href="https://github.com/PavanKesapure/viral-tech-reels-kit/releases/download/v1.0.0/context-mode-demo.mp4">
    <img src="https://img.shields.io/badge/▶_Watch_Full_1080p_Demo_MP4_(with_Audio)-D9684B?style=for-the-badge" alt="Watch Demo MP4" />
  </a>
  &nbsp;
  <a href="#-quickstart">
    <img src="https://img.shields.io/badge/Quickstart-Build_Your_First_Reel-141414?style=for-the-badge" alt="Quickstart" />
  </a>
</p>

</div>

---

## ⚡ Live Demo Showcase (`episodes/context-mode`)

Generated end-to-end by this kit on the trending open-source topic **`mksglu/context-mode`** (`15` rapid visual beats in `18.53 s`, `0.75–1.96 s` per beat, `-14.1 LUFS`):

<table>
  <tr>
    <td width="350" align="center" valign="top">
      <a href="https://github.com/PavanKesapure/viral-tech-reels-kit/releases/download/v1.0.0/context-mode-demo.mp4" title="Click to watch/download full 1080×1920 MP4 with audio">
        <img src="docs/media/demo-preview.gif" width="300" alt="Context Mode 9:16 Reel Animated Demo Preview" />
      </a>
      <br/><br/>
      <sub><b>Click preview</b> to download full <code>1080×1920</code> MP4 with voice, music &amp; SFX (<code>8.8 MB</code>)</sub>
    </td>
    <td valign="top">
      <h3>Why Generic AI Reels Look Bad vs. This Kit</h3>
      <table>
        <thead>
          <tr>
            <th>Dimension</th>
            <th>❌ Typical AI Output</th>
            <th>✅ Viral Tech Reels Kit</th>
          </tr>
        </thead>
        <tbody>
          <tr>
            <td><b>Pacing</b></td>
            <td>5–6 static 4s slides</td>
            <td><b>12–16 rapid beats</b> (<code>0.8–1.8s</code>) cut on exact spoken words</td>
          </tr>
          <tr>
            <td><b>Voice Timing</b></td>
            <td>Robotic sentence-by-sentence gaps</td>
            <td>Continuous <code>edge-tts</code> take + <code>WordBoundary</code> anchors</td>
          </tr>
          <tr>
            <td><b>Visuals</b></td>
            <td>Same generic folder/pill template</td>
            <td><b>Bespoke UI per beat</b> (meters, chats, GitHub, cursors, terminals)</td>
          </tr>
          <tr>
            <td><b>Presenter</b></td>
            <td>Flat geometric SVG stick-figure</td>
            <td><b>5 keyed 2D cartoon poses</b> matching creator character sheet</td>
          </tr>
          <tr>
            <td><b>Color Rhythm</b></td>
            <td>Monotone cream or dark gradient</td>
            <td>Dynamic <b>Coral ↔ Cream ↔ Dark</b> + iOS <code>9:41</code> DM CTA</td>
          </tr>
          <tr>
            <td><b>Quality Gate</b></td>
            <td>Blind render without inspection</td>
            <td><code>hyperframes check</code> + 15-beat snapshot QA + <code>-14 LUFS</code></td>
          </tr>
        </tbody>
      </table>
      <br/>
      <b>Verified Demo Metrics (<code>context-mode-demo.mp4</code>):</b>
      <ul>
        <li><code>1080×1920</code> · <code>30 fps</code> CFR · <code>H.264 (yuv420p)</code> + <code>AAC 192k</code></li>
        <li><code>18.53s</code> runtime · <code>15</code> beats · <code>-14.1 LUFS</code> / <code>-1.49 dBTP</code></li>
        <li><code>0</code> black frames · <code>0</code> layout/motion/audio errors</li>
      </ul>
    </td>
  </tr>
</table>

### 🖼️ Full 15-Beat Visual Storyboard (`Coral → Cream → Dark → DM Lock Screen`)

<div align="center">
  <img src="docs/media/15-beat-showcase.jpg" width="100%" alt="15-Beat Contact Sheet of Context Mode Reel" />
</div>

---

## 🧭 How Any AI Agent Produces the Same Quality

This repository ships with universal instructions ([`AGENTS.md`](AGENTS.md), [`GEMINI.md`](GEMINI.md), [`CLAUDE.md`](CLAUDE.md)) and the dedicated [`viral-tech-reels`](.agents/skills/viral-tech-reels/SKILL.md) skill so **Gemini / AntiGem, Claude Code, Codex, OpenCode, and Cursor** follow the exact same deterministic pipeline:

```mermaid
flowchart LR
    A["1. Research & Plan<br/>PLAN.md + script.json"] --> B["2. Continuous Voice<br/>voice_timeline.py<br/>(WordBoundary)"]
    B --> C["3. Keyed Character<br/>5 RGBA Poses<br/>(prep_character_sprites.py)"]
    C --> D["4. Bespoke Beats<br/>reel_shell.py + GSAP<br/>(Coral / Cream / Dark)"]
    D --> E["5. Pre-Render QA<br/>hyperframes check<br/>+ 15-Beat Snapshot"]
    E --> F["6. Render & Master<br/>30fps MP4 + -14 LUFS<br/>+ video_qa.py"]
```

---

## 🎭 Character Pipeline (`Pavan` / `@pvntypo` + Easy Swap)

Rather than hand-coding crude SVG faces, this kit uses **5 waist-up transparent RGBA PNG poses** (`760×760`) keyed cleanly from green-screen art generated off [`assets/character/pavan-character-sheet.jpg`](assets/character/pavan-character-sheet.jpg):

<div align="center">
  <img src="docs/media/pavan-poses-showcase.png" width="100%" alt="Pavan 5 Keyed Character Poses across Coral, Cream, and Dark backgrounds" />
  <br/>
  <sub><code>point_up</code> · <code>shocked</code> · <code>thinking</code> · <code>explain</code> · <code>celebrate</code> — zero green fringe across Coral, Cream, and Dark surfaces.</sub>
</div>

<details>
<summary><b>🔄 Replace the Character in 1 Message (Even for Non-Tech Users)</b></summary>

You don't need to touch code or Photoshop:
1. **Attach 1 photo, avatar, or character sheet** in chat (or drop it into [`assets/character/incoming/`](assets/character/incoming/DROP_YOUR_CHARACTER_HERE.md)).
2. Tell your coding agent in plain English or Hinglish:
   > *"Swap the character to this photo and change my handle to `@yourhandle`."*
3. **What the agent runs automatically**:
   - If the agent has image generation, it creates 5 `#00FF00` poses (`point_up`, `shocked`, `thinking`, `explain`, `celebrate`) and runs:
     ```bash
     python3 scripts/swap_character.py --from-dir <generated_dir> --sheet <your_image> --handle "@yourhandle"
     ```
   - If the agent has **no** image generation, it still works in 1 command from a single photo/PNG:
     ```bash
     python3 scripts/swap_character.py --single <your_image> --handle "@yourhandle"
     # or if dropped into assets/character/incoming/:
     make swap HANDLE=@yourhandle
     ```
   - `assets/character/character.json` updates your `@handle` automatically across future reels.

</details>

---

## 🧠 Self-Improving Retro Loop (`LEARNINGS.md`)

Every reel teaches the kit how to make the next one better:
- Before planning a new video, every agent reads [`LEARNINGS.md`](LEARNINGS.md).
- Whenever a QA check fails (`hyperframes check` or `video_qa.py`) or you give feedback (*"captions felt tight"*, *"card looked too plain"*), the agent fixes it and runs:
  ```bash
  python3 scripts/log_lesson.py --episode <slug> --title "..." --mistake "..." --fix "..." --rule "..."
  ```
- Systemic improvements get promoted directly into `scripts/reel_shell.py` or `.agents/skills/viral-tech-reels/` so **mistakes never repeat**.

---

## 🚀 Quickstart

### Prerequisites
- **Node.js** + [`hyperframes`](https://github.com/heygen-com/hyperframes) CLI (`npm i -g hyperframes`) + Chromium / `headless_shell`
- **Python 3.10+** (`pip install -r requirements.txt`)
- **FFmpeg & FFprobe**

### 1. Clone & Verify the Kit
```bash
git clone https://github.com/PavanKesapure/viral-tech-reels-kit.git
cd viral-tech-reels-kit
pip install -r requirements.txt

# Run contract & hygiene tests
python3 -m unittest discover -s tests -v

# Validate the included golden episode
make check EP=context-mode
```

### 2. Render the Demo Episode Locally
```bash
make render EP=context-mode
```
Outputs:
- `output/context-mode-final.mp4` (`1080×1920`, `30 fps`, `-14 LUFS`)
- `output/context-mode-final.poster.jpg`
- `work/contact-sheets/context-mode-final_qa.jpg`

### 3. Make a New Viral Reel with Any AI Agent
Open this repo in **AntiGem / Gemini, Claude Code, OpenCode, Codex, or Cursor** and prompt:

> *"Pick a trending AI/tech topic, verify the facts, and build a new 9:16 reel with DM CTA following `AGENTS.md` and `.agents/skills/viral-tech-reels/SKILL.md`."*

---

## 🗂️ Repository Map

```text
viral-tech-reels-kit/
├── AGENTS.md / GEMINI.md / CLAUDE.md   # Cross-agent rules & anti-slop guardrails
├── LEARNINGS.md                        # Continuous retro log read before every reel
├── .agents/skills/
│   ├── viral-tech-reels/               # Master production playbook + 3 references
│   ├── hyperframes*/                   # HyperFrames contract, CLI & component registry
│   └── video-{planning,qa}, motion-design-craft, voiceover-tts, audio-mixing
├── assets/
│   ├── character/                      # Character sheet + 5 keyed poses + incoming/ dropbox
│   ├── fonts/                          # Space Grotesk, Inter, JetBrains Mono, Instrument Serif, Barlow Condensed
│   ├── logos/                          # 44 official AI/dev SVG brand logos (MIT, svgl)
│   ├── icons/                          # 44 clean UI SVG icons (ISC, Lucide)
│   ├── music/ & sfx/                   # Lo-fi tech bed + 24 CC0 UI/whoosh/riser/impact WAVs
│   └── vendor/gsap.min.js              # Offline GSAP runtime
├── docs/media/                         # Animated README demo GIF + showcase strips
├── episodes/
│   ├── context-mode/                   # Golden 15-beat example (mksglu/context-mode)
│   └── shannon-pentester/              # High-motion SVGL/Lucide example (KeygraphHQ/shannon)
├── references/                         # Studied @itsflxkzy grammar + contact sheets
├── scripts/
│   ├── voice_timeline.py               # Continuous edge-tts + WordBoundary mapper
│   ├── prep_character_sprites.py       # Anti-aliased green-screen keyer & normalizer
│   ├── reel_shell.py                   # Reusable surface/safe-zone/pose/SFX shell
│   ├── finalize_reel.py                # -14 LUFS mastering + manifest provenance
│   └── video_qa.py                     # Automated FFmpeg QA & 5×3 contact sheet
└── tests/test_kit.py                   # Automated kit integrity tests
```

---

## 🛠️ Makefile Reference

| Command | What it does |
|---|---|
| `make test` | Run repository hygiene & composition contract tests (`tests/test_kit.py`) |
| `make voice EP=<slug>` | Synthesize continuous `voice.wav`, `WordBoundary` `timeline.json`, and `SRT/VTT` |
| `make build EP=<slug>` | Sync assets & compile `episodes/<slug>/index.html` via `reel_shell.py` |
| `make check EP=<slug>` | Run `hyperframes check --json` (layout, motion, contrast, audio, runtime) |
| `make snapshot EP=<slug> AT=0.6,1.55,...` | Capture instant Chromium PNG frames at beat midpoints |
| `make render EP=<slug>` | Render `30 fps` MP4, loudnorm to `-14 LUFS`, and run `video_qa.py` |
| `make qa EP=<slug>` | Re-run FFmpeg QA checks and rebuild the `5×3` contact sheet |

---

<div align="center">
  <sub>Built with <b>HyperFrames</b>, <b>GSAP</b>, <b>edge-tts</b>, and <b>FFmpeg</b> · See <a href="THIRD_PARTY_NOTICES.md">THIRD_PARTY_NOTICES.md</a> for asset licenses.</sub>
</div>
