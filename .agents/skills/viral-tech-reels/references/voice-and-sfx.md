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
- SFX (track index `7`, placed `1–2` frames after the visual cause, `data-duration` clamped to the actual WAV length or `<= 0.45s` for `whoosh`/`thump`, `<= 0.14s` for `pop`, `<= 0.08s` for `click`):
  - `whoosh.wav` (`0.22` vol): major surface shifts (Coral -> Cream -> Dark)
  - `pop.wav` (`0.26–0.30` vol): chat bubbles, checklist pops, iOS notification drop
  - `click.wav` (`0.34` vol): animated cursor clicking a toggle or Copy button
  - `thump.wav` (`0.30–0.34` vol): warning stamp slams and giant `%` payoff stat
- Final master is loudnormed to **`-14 LUFS`** (`-1.5 dBTP` ceiling) via `scripts/finalize_reel.py`.
