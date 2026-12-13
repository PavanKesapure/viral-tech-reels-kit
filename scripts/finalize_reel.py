#!/usr/bin/env python3
"""Finalize a raw HyperFrames render into a publish-ready -14 LUFS master."""
from __future__ import annotations

import argparse
import hashlib
import json
import re
import subprocess
import sys
from fractions import Fraction
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def run(cmd: list[str]) -> subprocess.CompletedProcess:
    return subprocess.run(cmd, capture_output=True, text=True)


def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def rel(path: Path) -> str:
    try:
        return str(path.resolve().relative_to(ROOT))
    except ValueError:
        return str(path)


def probe(path: Path) -> dict:
    out = run(["ffprobe", "-v", "error", "-show_streams", "-show_format", "-of", "json", str(path)])
    return json.loads(out.stdout or "{}")


def integrated_lufs(path: Path) -> float | None:
    r = run(["ffmpeg", "-hide_banner", "-i", str(path), "-af", "ebur128", "-f", "null", "-"])
    vals = re.findall(r"I:\s+(-?\d+(?:\.\d+)?) LUFS", r.stderr or "")
    return float(vals[-1]) if vals else None


def true_peak(path: Path) -> float | None:
    r = run(["ffmpeg", "-hide_banner", "-i", str(path), "-af", "astats=metadata=1:reset=0", "-f", "null", "-"])
    vals = [float(v) for v in re.findall(r"Peak level dB:\s+(-?\d+(?:\.\d+)?)", r.stderr or "")]
    return max(vals) if vals else None


def black_frames(path: Path) -> int:
    r = run(["ffmpeg", "-hide_banner", "-i", str(path), "-vf", "blackdetect=d=0.15:pix_th=0.05", "-an", "-f", "null", "-"])
    return sum(1 for line in (r.stderr or "").splitlines() if "blackdetect" in line)


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("raw", type=Path)
    ap.add_argument("final", type=Path)
    ap.add_argument("--composition", type=Path, default=None)
    ap.add_argument("--captions", type=Path, default=None)
    ap.add_argument("--poster-time", type=float, default=1.5)
    ap.add_argument("--expect-fps", type=float, default=30.0)
    ap.add_argument("--manifest", type=Path, default=ROOT / "output" / "manifest.json")
    args = ap.parse_args()

    if not args.raw.is_file():
        print(f"error: raw render not found: {args.raw}", file=sys.stderr)
        return 2
    args.final.parent.mkdir(parents=True, exist_ok=True)

    r = run([
        "ffmpeg", "-y", "-v", "error", "-i", str(args.raw), "-c:v", "copy",
        "-af", "loudnorm=I=-14:TP=-1.5:LRA=11", "-c:a", "aac", "-b:a", "192k",
        "-movflags", "+faststart", str(args.final),
    ])
    if r.returncode != 0:
        print(r.stderr[-2000:], file=sys.stderr)
        return 2

    poster = args.final.parent / (args.final.stem + ".poster.jpg")
    run(["ffmpeg", "-y", "-v", "error", "-ss", str(args.poster_time), "-i", str(args.final),
         "-frames:v", "1", "-q:v", "3", str(poster)])

    info = probe(args.final)
    streams = info.get("streams", [])
    v = next((s for s in streams if s.get("codec_type") == "video"), None)
    a = next((s for s in streams if s.get("codec_type") == "audio"), None)
    lufs = integrated_lufs(args.final)
    peak = true_peak(args.final)
    blacks = black_frames(args.final)

    problems = []
    if not v or (v.get("width"), v.get("height")) != (1080, 1920):
        problems.append("expected 1080x1920 video")
    if v:
        fps = float(Fraction(v.get("r_frame_rate", "0/1")))
        if abs(fps - args.expect_fps) > 0.1:
            problems.append(f"expected {args.expect_fps} fps, got {fps}")
    if not a:
        problems.append("missing audio stream")
    if lufs is None or not (-15.5 <= lufs <= -13.0):
        problems.append(f"loudness {lufs} LUFS out of range")
    if peak is not None and peak > -1.0:
        problems.append(f"true peak {peak} > -1.0 dBTP")
    if blacks:
        problems.append(f"{blacks} black frames detected")

    manifest = json.loads(args.manifest.read_text()) if args.manifest.is_file() else {"files": {}}
    manifest["files"][args.final.name] = {
        "file": args.final.name,
        "duration_s": round(float(info.get("format", {}).get("duration", 0.0)), 2),
        "size_bytes": args.final.stat().st_size,
        "sha256": sha256(args.final),
        "loudness_lufs": lufs,
        "true_peak_db": peak,
        "black_detect_events": blacks,
        "composition": rel(args.composition) if args.composition else None,
        "captions": rel(args.captions) if args.captions else None,
        "poster": rel(poster),
        "qa_passed": len(problems) == 0,
        "problems": problems,
    }
    args.manifest.parent.mkdir(parents=True, exist_ok=True)
    args.manifest.write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({"final": rel(args.final), "qa_passed": len(problems) == 0, "loudness_lufs": lufs, "true_peak_db": peak, "problems": problems}, indent=2))
    return 0 if not problems else 1


if __name__ == "__main__":
    raise SystemExit(main())
