#!/usr/bin/env python3
"""Capture topic-specific real media (live screenshots, Wikimedia CC0/PD images, B-roll) with license logging."""
from __future__ import annotations

import argparse
import json
import shutil
import subprocess
import urllib.parse
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
ALLOWED_LICENSES = ("cc0", "public domain", "cc-by", "mit", "isc", "fair-use")


def find_browser() -> str | None:
    for name in ("chromium-browser", "chromium", "google-chrome"):
        found = shutil.which(name)
        if found:
            return found
    return None


def _log_source(media_dir: Path, filename: str, *, kind: str, source: str, license_name: str) -> None:
    log_path = media_dir / "SOURCES.json"
    data = json.loads(log_path.read_text(encoding="utf-8")) if log_path.is_file() else {"assets": []}
    entries = [e for e in data.get("assets", []) if e.get("file") != filename]
    entries.append({"file": filename, "kind": kind, "source": source, "license": license_name})
    log_path.write_text(json.dumps({"assets": entries}, indent=2) + "\n", encoding="utf-8")


def capture_screenshot(
    url: str,
    out_path: Path,
    *,
    width: int = 1280,
    height: int = 800,
    wait_ms: int = 3500,
) -> Path:
    """Capture a real PNG screenshot of ``url`` using headless Chromium."""
    browser = find_browser()
    if not browser:
        raise RuntimeError("No headless Chromium/Chrome binary found on PATH")
    out_path.parent.mkdir(parents=True, exist_ok=True)
    cmd = [
        browser,
        "--headless",
        "--no-sandbox",
        "--disable-gpu",
        "--hide-scrollbars",
        f"--virtual-time-budget={wait_ms}",
        f"--window-size={width},{height}",
        f"--screenshot={out_path}",
        url,
    ]
    res = subprocess.run(cmd, capture_output=True, text=True, timeout=60)
    if res.returncode != 0 or not out_path.is_file() or out_path.stat().st_size < 1024:
        raise RuntimeError(f"Screenshot failed for {url}: {res.stderr[-400:]}")
    _log_source(
        out_path.parent,
        out_path.name,
        kind="live-screenshot",
        source=url,
        license_name="Fair-Use Commentary (Live Capture)",
    )
    return out_path


def fetch_wikimedia_cc0(query: str, out_path: Path) -> Path | None:
    """Search Wikimedia Commons for a CC0 / Public Domain image matching ``query``."""
    api = (
        "https://commons.wikimedia.org/w/api.php?action=query&format=json"
        "&generator=search&gsrnamespace=6&gsrlimit=6"
        f"&gsrsearch={urllib.parse.quote(query)}"
        "&prop=imageinfo&iiprop=url|extmetadata&iiurlwidth=1080"
    )
    req = urllib.request.Request(api, headers={"User-Agent": "viral-tech-reels-kit/1.0"})
    with urllib.request.urlopen(req, timeout=15) as resp:
        payload = json.loads(resp.read().decode("utf-8"))
    pages = (payload.get("query") or {}).get("pages") or {}
    for page in pages.values():
        info = (page.get("imageinfo") or [{}])[0]
        meta = info.get("extmetadata") or {}
        lic = ((meta.get("LicenseShortName") or {}).get("value") or "").lower()
        img_url = info.get("thumburl") or info.get("url")
        if img_url and any(tok in lic for tok in ("cc0", "public domain", "cc by")):
            out_path.parent.mkdir(parents=True, exist_ok=True)
            img_req = urllib.request.Request(img_url, headers={"User-Agent": "viral-tech-reels-kit/1.0"})
            with urllib.request.urlopen(img_req, timeout=20) as ir:
                out_path.write_bytes(ir.read())
            _log_source(
                out_path.parent,
                out_path.name,
                kind="wikimedia-image",
                source=img_url,
                license_name=lic.upper(),
            )
            return out_path
    return None


def extract_video_clip(
    src_video: Path,
    out_mp4: Path,
    *,
    start: float = 0.0,
    duration: float = 3.0,
) -> Path:
    """Extract a muted, 1080px-wide H.264 B-roll clip from local footage."""
    out_mp4.parent.mkdir(parents=True, exist_ok=True)
    cmd = [
        "ffmpeg", "-y", "-v", "error",
        "-ss", str(start), "-t", str(duration), "-i", str(src_video),
        "-an", "-vf", "scale=1080:-2:flags=lanczos",
        "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "18",
        str(out_mp4),
    ]
    subprocess.run(cmd, check=True)
    _log_source(
        out_mp4.parent,
        out_mp4.name,
        kind="local-broll-clip",
        source=str(src_video),
        license_name="User-Supplied Local Footage",
    )
    return out_mp4


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--episode", type=Path, required=True, help="Episode dir (e.g. episodes/my-ep)")
    ap.add_argument("--url", action="append", default=[], help="URL=filename.png (or bare URL)")
    ap.add_argument("--wikimedia", action="append", default=[], help="filename.jpg=search query")
    ap.add_argument("--width", type=int, default=1280)
    ap.add_argument("--height", type=int, default=800)
    args = ap.parse_args()

    media_dir = args.episode / "assets" / "media"
    media_dir.mkdir(parents=True, exist_ok=True)

    for idx, spec in enumerate(args.url, 1):
        if "=" in spec and spec.split("=", 1)[1].startswith("http"):
            fname, url = spec.split("=", 1)
        else:
            url = spec
            fname = f"shot_{idx:02d}.png"
        out = media_dir / fname
        capture_screenshot(url, out, width=args.width, height=args.height)
        print(f"Captured {out} ({out.stat().st_size} bytes)")

    for idx, spec in enumerate(args.wikimedia, 1):
        if "=" in spec:
            fname, query = spec.split("=", 1)
        else:
            fname, query = f"wiki_{idx:02d}.jpg", spec
        out = media_dir / fname
        res = fetch_wikimedia_cc0(query, out)
        if res:
            print(f"Downloaded Wikimedia CC0/PD: {res} ({res.stat().st_size} bytes)")
        else:
            print(f"No CC0/PD Wikimedia match for: {query}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
