#!/usr/bin/env python3
"""Run automated video-qa checks and build a 5x3 contact sheet for a rendered reel."""
from __future__ import annotations

import argparse
import json
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def run(cmd: list[str]) -> subprocess.CompletedProcess:
    return subprocess.run(cmd, capture_output=True, text=True)


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("video", type=Path, help="Rendered MP4 path")
    ap.add_argument("--expect-width", type=int, default=1080)
    ap.add_argument("--expect-height", type=int, default=1920)
    ap.add_argument("--expect-fps", type=float, default=30.0)
    ap.add_argument("--max-mb", type=float, default=50.0)
    args = ap.parse_args()

    if not args.video.is_file():
        print(f"error: video not found: {args.video}", file=sys.stderr)
        return 2

    probe_out = json.loads(
        run(["ffprobe", "-v", "error", "-show_streams", "-show_format", "-of", "json", str(args.video)]).stdout or "{}"
    )
    streams = probe_out.get("streams", [])
    v = next((s for s in streams if s.get("codec_type") == "video"), None)
    a = next((s for s in streams if s.get("codec_type") == "audio"), None)
    dur = float(probe_out.get("format", {}).get("duration", 0.0))
    size_mb = args.video.stat().st_size / (1024 * 1024)

    problems = []
    if not v:
        problems.append("missing video stream")
    else:
        if v.get("width") != args.expect_width or v.get("height") != args.expect_height:
            problems.append(f"dim {v.get('width')}x{v.get('height')} != {args.expect_width}x{args.expect_height}")
        if v.get("pix_fmt") != "yuv420p":
            problems.append(f"pix_fmt={v.get('pix_fmt')} != yuv420p")
        num, den = v.get("r_frame_rate", "0/1").split("/")
        fps = float(num) / float(den)
        if abs(fps - args.expect_fps) > 0.1:
            problems.append(f"fps={fps} != {args.expect_fps}")

    if not a:
        problems.append("missing audio stream")
    if size_mb > args.max_mb:
        problems.append(f"size {size_mb:.1f} MB > {args.max_mb} MB")

    blk = run(["ffmpeg", "-i", str(args.video), "-vf", "blackdetect=d=0.5:pix_th=0.10", "-an", "-f", "null", "-"]).stderr
    if "blackdetect" in blk:
        problems.append("black frames detected")

    sil = run(["ffmpeg", "-i", str(args.video), "-af", "silencedetect=noise=-40dB:d=1.5", "-vn", "-f", "null", "-"]).stderr
    if "silence_" in sil:
        problems.append("unexpected >1.5s silence detected")

    frz = run(["ffmpeg", "-i", str(args.video), "-vf", "freezedetect=n=-60dB:d=2.0", "-an", "-f", "null", "-"]).stderr
    if "freeze_" in frz:
        problems.append("frozen >2.0s video detected")

    eb = run(["ffmpeg", "-i", str(args.video), "-af", "ebur128=peak=true", "-vn", "-f", "null", "-"]).stderr
    lufs_vals = re.findall(r"I:\s+(-?\d+(?:\.\d+)?) LUFS", eb)
    lufs = float(lufs_vals[-1]) if lufs_vals else None
    if lufs is None or not (-16.0 <= lufs <= -12.5):
        problems.append(f"loudness {lufs} LUFS outside [-16, -12.5]")

    sheet = ROOT / "work" / "contact-sheets" / f"{args.video.stem}_qa.jpg"
    sheet.parent.mkdir(parents=True, exist_ok=True)
    step = max(0.5, dur / 15.0)
    run(["ffmpeg", "-y", "-v", "error", "-i", str(args.video),
         "-vf", f"fps=1/{step:.3f},scale=360:-1,tile=5x3", "-frames:v", "1", str(sheet)])

    print(json.dumps({
        "file": str(args.video),
        "duration_s": round(dur, 2),
        "size_mb": round(size_mb, 2),
        "loudness_lufs": lufs,
        "contact_sheet": str(sheet),
        "qa_passed": len(problems) == 0,
        "problems": problems,
    }, indent=2))
    return 0 if not problems else 1


if __name__ == "__main__":
    raise SystemExit(main())
