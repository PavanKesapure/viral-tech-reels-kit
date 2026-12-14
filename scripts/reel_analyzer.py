#!/usr/bin/env python3
"""Score a rendered reel (0-100) across hook, pacing, audio hygiene, visual craft, and CTA."""
from __future__ import annotations

import argparse
import json
import re
import subprocess
import sys
import tempfile
from pathlib import Path

import numpy as np
from PIL import Image

ROOT = Path(__file__).resolve().parents[1]


def run(cmd: list[str]) -> subprocess.CompletedProcess:
    return subprocess.run(cmd, capture_output=True, text=True)


def measure_hook_motion(video: Path) -> float:
    """Measure mean pixel delta across 0.1s, 0.5s, 1.0s, 1.4s in the first 1.5s."""
    times = [0.1, 0.5, 1.0, 1.4]
    imgs = []
    with tempfile.TemporaryDirectory() as td:
        for i, t in enumerate(times):
            out = Path(td) / f"f{i}.png"
            run(["ffmpeg", "-y", "-v", "error", "-ss", str(t), "-i", str(video),
                 "-frames:v", "1", "-vf", "scale=180:320", str(out)])
            if out.is_file():
                imgs.append(np.asarray(Image.open(out).convert("RGB"), dtype=np.float32))
    if len(imgs) < 2:
        return 0.0
    deltas = [float(np.mean(np.abs(imgs[i + 1] - imgs[i]))) for i in range(len(imgs) - 1)]
    return round(sum(deltas) / len(deltas), 2)


def measure_audio_metrics(video: Path, duration: float) -> dict:
    eb = run(["ffmpeg", "-hide_banner", "-i", str(video), "-af", "ebur128=peak=true", "-vn", "-f", "null", "-"]).stderr
    lufs_vals = re.findall(r"I:\s+(-?\d+(?:\.\d+)?) LUFS", eb)
    lufs = float(lufs_vals[-1]) if lufs_vals else None

    pk = run(["ffmpeg", "-hide_banner", "-i", str(video), "-af", "astats=metadata=1:reset=0", "-vn", "-f", "null", "-"]).stderr
    pk_vals = [float(v) for v in re.findall(r"Peak level dB:\s+(-?\d+(?:\.\d+)?)", pk)]
    true_peak = max(pk_vals) if pk_vals else None

    sil = run(["ffmpeg", "-hide_banner", "-i", str(video), "-af", "silencedetect=noise=-42dB:d=0.25", "-vn", "-f", "null", "-"]).stderr
    starts = [float(x) for x in re.findall(r"silence_start:\s+(-?\d+(?:\.\d+)?)", sil)]
    ends = [float(x) for x in re.findall(r"silence_end:\s+(-?\d+(?:\.\d+)?)", sil)]

    onset_delay = 0.0
    if starts and starts[0] < 0.15 and ends:
        onset_delay = round(ends[0], 3)

    tail_silence = 0.0
    if starts and (len(starts) > len(ends) or (ends and abs(ends[-1] - duration) < 0.2)):
        tail_silence = round(max(0.0, duration - starts[-1]), 3)

    long_mid_silences = sum(
        1 for s, e in zip(starts, ends) if s > 0.3 and (e - s) > 1.2
    )
    return {
        "lufs": lufs,
        "true_peak_db": round(true_peak, 2) if true_peak is not None else None,
        "onset_delay_s": onset_delay,
        "tail_silence_s": tail_silence,
        "long_mid_silences": long_mid_silences,
    }


def analyze_episode(video: Path, ep_dir: Path | None) -> dict:
    probe = json.loads(
        run(["ffprobe", "-v", "error", "-show_streams", "-show_format", "-of", "json", str(video)]).stdout or "{}"
    )
    dur = float(probe.get("format", {}).get("duration", 0.0))
    hook_motion = measure_hook_motion(video)
    audio = measure_audio_metrics(video, dur)

    tl_path = (ep_dir / "timeline.json") if ep_dir else None
    sc_path = (ep_dir / "script.json") if ep_dir else None
    html_path = (ep_dir / "index.html") if ep_dir else None

    beats = []
    if tl_path and tl_path.is_file():
        beats = json.loads(tl_path.read_text(encoding="utf-8")).get("beats", [])

    beat_durs = []
    for i, b in enumerate(beats):
        nxt = float(beats[i + 1]["start"]) if i + 1 < len(beats) else dur
        beat_durs.append(round(max(0.1, nxt - float(b["start"])), 3))

    hook_words = len(beats[0]["text"].split()) if beats else 0
    avg_beat = round(sum(beat_durs) / len(beat_durs), 2) if beat_durs else 0.0
    max_beat = round(max(beat_durs), 2) if beat_durs else 0.0

    html_txt = html_path.read_text(encoding="utf-8") if (html_path and html_path.is_file()) else ""
    surfaces = re.findall(r'class="beat (surf-[a-z]+)', html_txt)
    surf_switches = sum(1 for i in range(1, len(surfaces)) if surfaces[i] != surfaces[i - 1])
    surf_ratio = round(surf_switches / max(1, len(surfaces) - 1), 2) if surfaces else 0.0
    unique_assets = len(set(re.findall(r'assets/(?:logos|icons)/[^"\']+\.svg', html_txt)))
    gsap_tweens = len(re.findall(r"\btl\.(?:from|to|fromTo|set)\(", html_txt))
    has_cta = "b15-phone" in html_txt and "Comment" in html_txt
    has_legacy_clock = "ios-clock" in html_txt

    mistakes = []
    recs = []

    # 1. Hook (25 pts)
    hook_score = 25
    if hook_motion < 3.0:
        hook_score -= 8
        mistakes.append(f"Low 0-1.5s hook visual motion delta ({hook_motion} < 3.0)")
        recs.append("Add immediate entrance motion (scale/slide/orbit) at t=0.05s in Beat 1")
    if audio["onset_delay_s"] > 0.25:
        hook_score -= 7
        mistakes.append(f"Slow audio onset ({audio['onset_delay_s']}s > 0.25s)")
        recs.append("Trim leading silence in voice.wav so speech hits before 0.20s")
    if hook_words > 8:
        hook_score -= 5
        mistakes.append(f"Hook beat too wordy ({hook_words} words > 8)")
        recs.append("Keep Beat 1 headline under 7 words for instant mobile readability")

    # 2. Pacing (25 pts)
    pacing_score = 25
    if len(beats) < 12:
        pacing_score -= 7
        mistakes.append(f"Too few visual beats ({len(beats)} < 12)")
        recs.append("Split sentences into 13-16 beats on WordBoundary anchors")
    if avg_beat > 1.75 or (avg_beat and avg_beat < 0.75):
        pacing_score -= 5
        mistakes.append(f"Suboptimal average beat duration ({avg_beat}s; target 0.85-1.65s)")
        recs.append("Rebalance anchor spacing toward ~1.1-1.4s per visual beat")
    if max_beat > 2.5:
        pacing_score -= 5
        mistakes.append(f"Long static beat detected ({max_beat}s > 2.5s)")
        recs.append("Split any >2.4s beat into two micro-beats or add mid-beat GSAP motion")
    if surf_ratio < 0.35:
        pacing_score -= 6
        mistakes.append(f"Low surface alternation ratio ({surf_ratio} < 0.35)")
        recs.append("Alternate surf-coral / surf-cream / surf-dark every 1-3 beats")

    # 3. Audio Hygiene (20 pts)
    audio_score = 20
    lufs = audio["lufs"]
    if lufs is None or not (-15.5 <= lufs <= -13.0):
        audio_score -= 8
        mistakes.append(f"Loudness {lufs} LUFS outside [-15.5, -13.0]")
        recs.append("Run finalize_reel.py loudnorm I=-14 TP=-1.5")
    if audio["true_peak_db"] is not None and audio["true_peak_db"] > -1.0:
        audio_score -= 4
        mistakes.append(f"True peak {audio['true_peak_db']} dBTP > -1.0")
    if audio["long_mid_silences"] > 0:
        audio_score -= 5
        mistakes.append(f"{audio['long_mid_silences']} mid-reel silence >1.2s")
    if audio["tail_silence_s"] > 0.75:
        audio_score -= 3
        mistakes.append(f"Long tail dead-time ({audio['tail_silence_s']}s > 0.75s)")
        recs.append("Keep tail_pad <= 0.45s in script.json")

    # 4. Visual Craft (20 pts)
    visual_score = 20
    if unique_assets < 6:
        visual_score -= 7
        mistakes.append(f"Low bundled SVG asset diversity ({unique_assets} < 6)")
        recs.append("Use >=6 unique logos/icons from assets/logos and assets/icons")
    if gsap_tweens < 15:
        visual_score -= 7
        mistakes.append(f"Low GSAP animation count ({gsap_tweens} < 15)")
        recs.append("Add staggered element entrances and continuous micro-motion tweens")

    # 5. CTA Discipline (10 pts)
    cta_score = 10
    if not has_cta:
        cta_score -= 7
        mistakes.append("Missing Beat 15 DM CTA phone card or Comment keyword")
        recs.append("Use reel_shell.ios_dm_cta_html() on Beat 15")
    if has_legacy_clock:
        cta_score -= 3
        mistakes.append("Legacy lock-screen date/clock detected in Beat 15 CTA")
        recs.append("Remove .ios-clock from Beat 15 phone card")

    total = max(0, hook_score + pacing_score + audio_score + visual_score + cta_score)
    return {
        "video": str(video),
        "duration_s": round(dur, 2),
        "scores": {
            "total": total,
            "hook": max(0, hook_score),
            "pacing": max(0, pacing_score),
            "audio_hygiene": max(0, audio_score),
            "visual_craft": max(0, visual_score),
            "cta_discipline": max(0, cta_score),
        },
        "metrics": {
            "hook_motion_delta": hook_motion,
            "hook_words": hook_words,
            "beat_count": len(beats),
            "avg_beat_s": avg_beat,
            "max_beat_s": max_beat,
            "surface_switch_ratio": surf_ratio,
            "unique_svg_assets": unique_assets,
            "gsap_tweens": gsap_tweens,
            **audio,
        },
        "mistakes": mistakes,
        "recommendations": recs,
    }


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("video", type=Path, help="Rendered MP4 path")
    ap.add_argument("--episode", type=Path, default=None, help="Episode directory containing timeline.json/index.html")
    ap.add_argument("--out", type=Path, default=None, help="Optional JSON output path")
    args = ap.parse_args()

    if not args.video.is_file():
        print(f"error: video not found: {args.video}", file=sys.stderr)
        return 2

    res = analyze_episode(args.video, args.episode)
    txt = json.dumps(res, indent=2)
    if args.out:
        args.out.parent.mkdir(parents=True, exist_ok=True)
        args.out.write_text(txt + "\n", encoding="utf-8")
    print(txt)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
