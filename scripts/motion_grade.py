#!/usr/bin/env python3
"""@itsflxkzy-style 5-axis Motion Grade (TRAVEL, SMOOTH, FLAT, CLUTTER, SLIDE)."""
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


def run(cmd: list[str]) -> subprocess.CompletedProcess:
    return subprocess.run(cmd, capture_output=True, text=True)


def sample_frame_deltas(video: Path, duration: float, step: float = 0.4) -> list[float]:
    times = [round(t, 2) for t in np.arange(0.05, max(0.5, duration - 0.1), step)]
    imgs = []
    with tempfile.TemporaryDirectory() as td:
        for i, t in enumerate(times):
            out = Path(td) / f"f{i:03d}.png"
            run(["ffmpeg", "-y", "-v", "error", "-ss", str(t), "-i", str(video),
                 "-frames:v", "1", "-vf", "scale=180:320", str(out)])
            if out.is_file():
                imgs.append(np.asarray(Image.open(out).convert("RGB"), dtype=np.float32))
    return [float(np.mean(np.abs(imgs[i + 1] - imgs[i]))) for i in range(len(imgs) - 1)]


def grade_reel(video: Path, ep_dir: Path | None) -> dict:
    probe = json.loads(
        run(["ffprobe", "-v", "error", "-show_streams", "-show_format", "-of", "json", str(video)]).stdout or "{}"
    )
    dur = float(probe.get("format", {}).get("duration", 0.0))
    deltas = sample_frame_deltas(video, dur, step=0.4)

    # 1. TRAVEL (0-10): active visual motion across the timeline
    mean_delta = sum(deltas) / max(1, len(deltas))
    travel = round(min(10.0, max(0.0, (mean_delta / 18.0) * 10.0)), 2)

    # 2. SMOOTH (0-10): GSAP ease variety + non-stiff transitions
    html_txt = (ep_dir / "index.html").read_text(encoding="utf-8") if (ep_dir and (ep_dir / "index.html").is_file()) else ""
    eases = set(re.findall(r'ease:\s*"([^"]+)"', html_txt))
    tweens = len(re.findall(r"\btl\.(?:from|to|fromTo)\(", html_txt))
    smooth = round(min(10.0, 4.0 + len(eases) * 1.2 + min(3.0, tweens / 45.0)), 2)

    # 3. FLAT (0-10, 10 = zero dead/flat windows): fraction of 0.4s steps with motion delta > 0.8
    active = sum(1 for d in deltas if d > 0.8)
    flat = round(min(10.0, (active / max(1, len(deltas))) * 10.0), 2)

    # 4. CLUTTER (0-10, 10 = clean scannable cards): check words per headline + card balance
    headlines = re.findall(r'<h1[^>]*>(.*?)</h1>', html_txt, flags=re.S)
    clean_lens = [len(re.sub(r"<[^>]+>", " ", h).split()) for h in headlines]
    overlong = sum(1 for n in clean_lens if n > 9)
    clutter = round(max(0.0, 10.0 - overlong * 1.5), 2)

    # 5. SLIDE (0-10): surface & layout diversity across beats
    surfaces = re.findall(r'class="beat (surf-[a-z]+)', html_txt)
    switches = sum(1 for i in range(1, len(surfaces)) if surfaces[i] != surfaces[i - 1])
    switch_ratio = switches / max(1, len(surfaces) - 1) if surfaces else 0.0
    has_wipe = "halftoneWipe" in html_txt
    slide = round(min(10.0, switch_ratio * 8.5 + (1.5 if has_wipe else 0.5)), 2)

    avg_grade = round((travel + smooth + flat + clutter + slide) / 5.0, 2)
    return {
        "video": str(video),
        "duration_s": round(dur, 2),
        "motion_grade": {
            "TRAVEL": travel,
            "SMOOTH": smooth,
            "FLAT": flat,
            "CLUTTER": clutter,
            "SLIDE": slide,
            "OVERALL": avg_grade,
            "status": "PASS" if avg_grade >= 7.5 else "NEEDS_POLISH",
        },
        "signals": {
            "mean_frame_delta": round(mean_delta, 2),
            "distinct_eases": sorted(eases),
            "gsap_tweens": tweens,
            "has_halftone_wipe": has_wipe,
            "surface_switch_ratio": round(switch_ratio, 2),
        },
    }


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("video", type=Path, help="Rendered MP4 path")
    ap.add_argument("--episode", type=Path, default=None, help="Episode directory")
    ap.add_argument("--out", type=Path, default=None, help="Optional JSON output path")
    args = ap.parse_args()
    if not args.video.is_file():
        print(f"error: video not found: {args.video}", file=sys.stderr)
        return 2
    res = grade_reel(args.video, args.episode)
    txt = json.dumps(res, indent=2)
    if args.out:
        args.out.parent.mkdir(parents=True, exist_ok=True)
        args.out.write_text(txt + "\n", encoding="utf-8")
    print(txt)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
