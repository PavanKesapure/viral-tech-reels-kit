#!/usr/bin/env python3
"""Simple 1-command character replacement for non-tech users and coding agents.

Supports:
  1. --auto (default): scans assets/character/incoming/ for 5 named poses or 1 single image
  2. --from-dir <dir>: uses 5 poses (point_up, shocked, thinking, explain, celebrate) in <dir>
  3. --single <img_path>: uses 1 photo/avatar/PNG (auto-keys transparent, green, or light solid bg)

Also updates assets/character/character.json (name/handle/sheet) and generates work/character_key_qa.png.
"""
from __future__ import annotations

import argparse
import json
import shutil
from collections import deque
from pathlib import Path

import numpy as np
from PIL import Image, ImageOps

from prep_character_sprites import key_green_bg, normalize_pose

ROOT = Path(__file__).resolve().parents[1]
CHAR_DIR = ROOT / "assets" / "character"
INCOMING_DIR = CHAR_DIR / "incoming"
POSES_DIR = CHAR_DIR / "poses"
META_PATH = CHAR_DIR / "character.json"
POSES = ("point_up", "shocked", "thinking", "explain", "celebrate")
IMG_EXTS = {".png", ".jpg", ".jpeg", ".webp"}


def _smart_key(im: Image.Image) -> Image.Image:
    """Auto-detect already-transparent RGBA, #00FF00 green-screen, or uniform corner background."""
    if im.mode == "RGBA":
        arr = np.array(im)
        if (arr[:, :, 3] < 20).mean() > 0.05:
            return im

    rgb = np.array(im.convert("RGB"), dtype=np.float32)
    r, g, b = rgb[:, :, 0], rgb[:, :, 1], rgb[:, :, 2]
    h, w = r.shape

    # Sample 4 corners to guess background type
    corners = np.array([rgb[0, 0], rgb[0, w - 1], rgb[h - 1, 0], rgb[h - 1, w - 1]])
    mean_c = corners.mean(axis=0)

    # Green screen check
    if mean_c[1] - max(mean_c[0], mean_c[2]) > 40 and mean_c[1] > 100:
        return key_green_bg(im)

    # Uniform solid background (e.g. white/cream/dark studio) -> flood-fill by Euclidean color distance
    if corners.std(axis=0).max() < 22:
        dist = np.linalg.norm(rgb - mean_c, axis=2)
        is_bg = dist < 28.0
        visited = np.zeros((h, w), dtype=bool)
        q: deque[tuple[int, int]] = deque()
        for x in range(w):
            for y in (0, h - 1):
                if is_bg[y, x] and not visited[y, x]:
                    visited[y, x] = True
                    q.append((y, x))
        for y in range(h):
            for x in (0, w - 1):
                if is_bg[y, x] and not visited[y, x]:
                    visited[y, x] = True
                    q.append((y, x))
        while q:
            cy, cx = q.popleft()
            for ny, nx in ((cy - 1, cx), (cy + 1, cx), (cy, cx - 1), (cy, cx + 1)):
                if 0 <= ny < h and 0 <= nx < w and not visited[ny, nx] and is_bg[ny, nx]:
                    visited[ny, nx] = True
                    q.append((ny, nx))
        alpha = np.where(visited, 0.0, 255.0).astype(np.uint8)
        rgba = np.dstack([rgb.astype(np.uint8), alpha])
        return Image.fromarray(rgba, mode="RGBA")

    # Photo with busy background -> clean rounded/feathered portrait bust cutout
    return im.convert("RGBA")


def _find_pose_files(folder: Path) -> dict[str, Path]:
    found = {}
    for p in sorted(folder.iterdir()):
        if p.is_file() and p.suffix.lower() in IMG_EXTS:
            stem = p.stem.lower().replace("-", "_")
            for pose in POSES:
                if pose in stem and pose not in found:
                    found[pose] = p
    return found


def _save_poses_and_qa(pose_imgs: dict[str, Image.Image], qa_out: Path) -> None:
    POSES_DIR.mkdir(parents=True, exist_ok=True)
    previews = []
    for name in POSES:
        norm = normalize_pose(pose_imgs[name], 760, 760)
        norm.save(POSES_DIR / f"{name}.png")
        previews.append(norm)

    # Avatar crop from point_up head region
    pt = previews[0]
    arr = np.array(pt)
    ys, xs = np.where(arr[:, :, 3] > 20)
    top_y = int(ys.min())
    cx = int(np.median(xs[ys < top_y + 180]))
    box = 280
    x0 = max(0, min(pt.width - box, cx - box // 2))
    y0 = max(0, top_y - 10)
    head = pt.crop((x0, y0, x0 + box, y0 + box)).resize((180, 180), Image.Resampling.LANCZOS)
    ava = Image.new("RGBA", (180, 180), (27, 27, 35, 255))
    ava.paste(head, (0, 0), head)
    ava.save(POSES_DIR / "avatar.png")

    bgs = [(217, 104, 75, 255), (244, 241, 234, 255), (20, 20, 20, 255)]
    sheet = Image.new("RGBA", (len(previews) * 380, 380), (20, 20, 20, 255))
    for i, pose in enumerate(previews):
        tile = Image.new("RGBA", (380, 380), bgs[i % 3])
        tile.paste(pose.resize((380, 380), Image.Resampling.LANCZOS), (0, 0))
        sheet.paste(tile, (i * 380, 0))
    qa_out.parent.mkdir(parents=True, exist_ok=True)
    sheet.convert("RGB").save(qa_out)


def _single_to_five_poses(src: Path) -> dict[str, Image.Image]:
    """Create 5 subtle framing variants from a single character image so any agent can swap immediately."""
    base = _smart_key(Image.open(src))
    norm = normalize_pose(base, 760, 760)
    mirrored = ImageOps.mirror(norm)
    return {
        "point_up": norm,
        "shocked": norm.resize((800, 800), Image.Resampling.LANCZOS).crop((20, 20, 780, 780)),
        "thinking": mirrored,
        "explain": norm,
        "celebrate": norm.resize((790, 790), Image.Resampling.LANCZOS).crop((15, 30, 775, 790)),
    }


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--single", type=Path, help="Single image/photo/PNG to swap in across all 5 poses")
    ap.add_argument("--from-dir", type=Path, help="Folder containing 5 pose files (point_up, shocked, thinking, explain, celebrate)")
    ap.add_argument("--auto", action="store_true", help="Auto-detect files inside assets/character/incoming/")
    ap.add_argument("--name", default=None, help="Creator name (e.g. Riya)")
    ap.add_argument("--handle", default=None, help="Social handle (e.g. @riyatech)")
    ap.add_argument("--sheet", type=Path, default=None, help="Optional character sheet image to archive in assets/character/")
    ap.add_argument("--qa-out", type=Path, default=ROOT / "work" / "character_key_qa.png")
    args = ap.parse_args()

    pose_imgs: dict[str, Image.Image] = {}
    if args.from_dir:
        found = _find_pose_files(args.from_dir)
        missing = [p for p in POSES if p not in found]
        if missing:
            raise SystemExit(f"Missing poses in {args.from_dir}: {missing}")
        pose_imgs = {k: _smart_key(Image.open(v)) for k, v in found.items()}
    elif args.single:
        pose_imgs = _single_to_five_poses(args.single)
    else:
        INCOMING_DIR.mkdir(parents=True, exist_ok=True)
        found = _find_pose_files(INCOMING_DIR)
        if len(found) == 5:
            pose_imgs = {k: _smart_key(Image.open(v)) for k, v in found.items()}
        else:
            imgs = [p for p in sorted(INCOMING_DIR.iterdir()) if p.is_file() and p.suffix.lower() in IMG_EXTS]
            if not imgs:
                raise SystemExit(f"No character images found in {INCOMING_DIR}. Pass --single <path> or drop an image in incoming/.")
            pose_imgs = _single_to_five_poses(imgs[0])

    _save_poses_and_qa(pose_imgs, args.qa_out)

    meta = json.loads(META_PATH.read_text(encoding="utf-8")) if META_PATH.is_file() else {}
    if args.name:
        meta["name"] = args.name
    if args.handle:
        meta["handle"] = args.handle if args.handle.startswith("@") else f"@{args.handle}"
    if args.sheet and args.sheet.is_file():
        dst_sheet = CHAR_DIR / f"character-sheet{args.sheet.suffix.lower()}"
        if args.sheet.resolve() != dst_sheet.resolve():
            shutil.copy2(args.sheet, dst_sheet)
        meta["sheet"] = f"assets/character/{dst_sheet.name}"
    META_PATH.write_text(json.dumps(meta, indent=2) + "\n", encoding="utf-8")

    print(f"Swapped character poses in {POSES_DIR} | handle={meta.get('handle')} | QA={args.qa_out}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
