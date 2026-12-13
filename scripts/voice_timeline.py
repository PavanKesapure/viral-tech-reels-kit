#!/usr/bin/env python3
"""Generate continuous edge-tts voiceover + WordBoundary beat timeline from script.json."""
from __future__ import annotations

import argparse
import asyncio
import json
import re
import subprocess
import tempfile
import wave
from pathlib import Path

import edge_tts

SAMPLE_RATE = 48000
CHANNELS = 2
SAMPLE_WIDTH = 2


def fmt_srt(sec: float) -> str:
    ms = max(0, int(round(sec * 1000)))
    h, ms = divmod(ms, 3600000)
    m, ms = divmod(ms, 60000)
    s, ms = divmod(ms, 1000)
    return f"{h:02d}:{m:02d}:{s:02d},{ms:03d}"


def write_captions(assets_dir: Path, beats: list[dict], total_duration: float) -> None:
    srt, vtt = [], ["WEBVTT", ""]
    for i, b in enumerate(beats, 1):
        start = float(b["start"])
        end = float(beats[i]["start"]) if i < len(beats) else total_duration
        srt += [str(i), f"{fmt_srt(start)} --> {fmt_srt(end)}", b["text"], ""]
        vtt += [f"{fmt_srt(start).replace(',', '.')} --> {fmt_srt(end).replace(',', '.')}", b["text"], ""]
    (assets_dir / "captions.srt").write_text("\n".join(srt), encoding="utf-8")
    (assets_dir / "captions.vtt").write_text("\n".join(vtt), encoding="utf-8")


async def synth_sentence(text: str, voice: str, rate: str, mp3_path: Path) -> list[dict]:
    comm = edge_tts.Communicate(text, voice, rate=rate, boundary="WordBoundary")
    words: list[dict] = []
    with mp3_path.open("wb") as f:
        async for chunk in comm.stream():
            if chunk["type"] == "audio":
                f.write(chunk["data"])
            elif chunk["type"] == "WordBoundary":
                words.append(
                    {
                        "text": chunk["text"],
                        "start": chunk["offset"] / 1e7,
                        "duration": chunk["duration"] / 1e7,
                    }
                )
    return words


async def generate(script_path: Path) -> dict:
    cfg = json.loads(script_path.read_text(encoding="utf-8"))
    ep_dir = script_path.parent
    assets_dir = ep_dir / "assets"
    assets_dir.mkdir(parents=True, exist_ok=True)

    voice = cfg.get("voice", "en-US-AndrewNeural")
    rate = cfg.get("rate", "+12%")
    gap = float(cfg.get("gap", 0.12))
    tail_pad = float(cfg.get("tail_pad", 0.45))
    sentences = cfg["sentences"]

    chunks: list[tuple[bytes, float, list[dict], list[dict]]] = []
    with tempfile.TemporaryDirectory() as td:
        td_path = Path(td)
        for i, item in enumerate(sentences):
            mp3 = td_path / f"{i:02d}.mp3"
            wav = td_path / f"{i:02d}.wav"
            words = await synth_sentence(item["text"], voice, rate, mp3)
            subprocess.run(
                [
                    "ffmpeg", "-y", "-v", "error", "-i", str(mp3),
                    "-af",
                    "silenceremove=start_periods=1:start_silence=0.02:start_threshold=-45dB,"
                    "areverse,silenceremove=start_periods=1:start_silence=0.05:start_threshold=-45dB,areverse",
                    "-ar", str(SAMPLE_RATE), "-ac", str(CHANNELS),
                    "-c:a", "pcm_s16le", str(wav),
                ],
                check=True,
            )
            with wave.open(str(wav)) as w:
                frames = w.readframes(w.getnframes())
                dur = w.getnframes() / w.getframerate()
            chunks.append((frames, dur, words, item["anchors"]))

        out = assets_dir / "voice.wav"
        with wave.open(str(out), "wb") as w:
            w.setnchannels(CHANNELS)
            w.setsampwidth(SAMPLE_WIDTH)
            w.setframerate(SAMPLE_RATE)
            for i, (frames, _dur, _words, _anchors) in enumerate(chunks):
                if i:
                    w.writeframes(b"\0\0" * int(SAMPLE_RATE * gap * CHANNELS * SAMPLE_WIDTH))
                w.writeframes(frames)
            w.writeframes(b"\0\0" * int(SAMPLE_RATE * tail_pad * CHANNELS * SAMPLE_WIDTH))

    beats, all_words, t = [], [], 0.0
    for idx, (_frames, dur, words, anchors) in enumerate(chunks):
        lead_shift = max(0.0, words[0]["start"] - 0.03) if words else 0.0
        shifted_words = []
        for w_item in words:
            sw = {
                "text": w_item["text"],
                "start": round(t + max(0.0, w_item["start"] - lead_shift), 3),
                "duration": round(w_item["duration"], 3),
            }
            shifted_words.append(sw)
            all_words.append(sw)

        for a_idx, anc in enumerate(anchors):
            if a_idx == 0:
                beat_start = round(t, 3)
            else:
                target = anc["word"].lower()
                occ = int(anc.get("occ", 0))
                matches = [w for w in shifted_words if w["text"].lower() == target]
                if len(matches) <= occ:
                    norm = lambda s: re.sub(r"[^\w']+", "", s.lower())
                    matches = [w for w in shifted_words if norm(w["text"]) == norm(target)]
                if len(matches) <= occ:
                    avail = [w["text"] for w in shifted_words]
                    raise RuntimeError(f"Anchor word {target!r} (occ={occ}) missing in {avail}")
                beat_start = round(max(t, matches[occ]["start"] - 0.03), 3)
            beats.append({"start": beat_start, "text": anc["caption"]})

        t += dur + (gap if idx < len(chunks) - 1 else 0.0)

    total_duration = round(t + tail_pad, 3)
    for i, b in enumerate(beats):
        nxt = beats[i + 1]["start"] if i + 1 < len(beats) else total_duration
        b["duration"] = round(nxt - b["start"], 3)

    timeline = {
        "voice": voice,
        "rate": rate,
        "gap": gap,
        "tail_pad": tail_pad,
        "duration": total_duration,
        "beats": beats,
        "words": all_words,
    }
    (ep_dir / "timeline.json").write_text(json.dumps(timeline, indent=2), encoding="utf-8")
    write_captions(assets_dir, beats, total_duration)
    return timeline


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("script_json", type=Path, help="Path to episodes/<slug>/script.json")
    ap.add_argument("--reuse", action="store_true", help="Rewrite SRT/VTT from existing timeline.json")
    args = ap.parse_args()
    script_path = args.script_json.resolve()
    ep_dir = script_path.parent
    if args.reuse:
        tl = json.loads((ep_dir / "timeline.json").read_text(encoding="utf-8"))
        write_captions(ep_dir / "assets", tl["beats"], float(tl["duration"]))
    else:
        tl = asyncio.run(generate(script_path))
    print(f"OK: {len(tl['beats'])} beats, {tl['duration']}s total -> {ep_dir / 'timeline.json'}")


if __name__ == "__main__":
    main()
