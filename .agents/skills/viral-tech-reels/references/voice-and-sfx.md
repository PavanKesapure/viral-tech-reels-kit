# Voiceover Timing & SFX Design

## Why Continuous `WordBoundary` Beats Sentence-by-Sentence Gaps
Synthesizing each visual beat separately with 0.28s pauses makes a 15-beat reel sound robotic. Instead:
1. Group the script into **4–6 natural spoken sentences** in `episodes/<slug>/script.json`.
2. `scripts/voice_timeline.py` synthesizes each sentence cleanly with `edge-tts` (`en-US-AndrewNeural`, `+12%`, `boundary="WordBoundary"`), trims only leading/trailing dead air (`silenceremove`), and joins sentences with a tight `0.12s` breath (`tail_pad: 0.45s`).
3. Visual beats cut **inside** sentences on exact `WordBoundary` offsets (`word_start - 0.03s`).

## `script.json` Schema
```json
{
  "voice": "en-US-AndrewNeural",
  "rate": "+12%",
  "gap": 0.12,
  "tail_pad": 0.45,
  "sentences": [
    {
      "text": "Your AI coding agent is burning tokens on giant logs.",
      "anchors": [
        { "word": "Your", "occ": 0, "caption": "Your AI coding agent" },
        { "word": "is", "occ": 0, "caption": "is burning tokens." },
        { "word": "on", "occ": 0, "caption": "on giant logs." }
      ]
    }
  ]
}
```

## SFX & Music Rules
- Music bed: `assets/music/lofi_tech_bed.wav` at `data-volume="0.11"`, track index `6`.
- SFX (track index `7`, placed `1–2` frames after the visual cause, `data-duration` clamped to the actual WAV length — `reel_shell.py` measures WAV duration automatically):
  - **Whooshes & Swishes** (major surface shifts): `whoosh-fast-soft.wav`, `whoosh-fast-medium.wav`, `whoosh-medium-soft.wav`, `swish-soft.wav`, `swish-medium.wav`, `zip-in-soft.wav`, `whoosh.wav`
  - **Pops & Notifications** (chat bubbles, badges, DM drops): `pop-small-in.wav`, `pop-medium-in.wav`, `pop-medium-bubble.wav`, `pop-large-bubble.wav`, `notification-alert-soft.wav`, `notification-attention-soft.wav`, `notification-error-soft.wav`, `pop.wav`
  - **UI Clicks & Keyboard** (cursor clicks, typing beats): `click-button-firm.wav`, `click-button-soft.wav`, `keyboard-letter-soft.wav`, `keyboard-return-firm.wav`, `click.wav`
  - **Risers & Impacts** (warning stamps, giant `%` payoff): `riser-1s-soft.wav`, `impact-deep-firm.wav`, `impact-heavy-firm.wav`, `thump.wav`
  - Rotate takes across cuts instead of repeating one sound everywhere.
- Final master is loudnormed to **`-14 LUFS`** (`-1.5 dBTP` ceiling) via `scripts/finalize_reel.py`.
