#!/usr/bin/env python3
"""Key solid-#00FF00 green-screen character poses into uniform 760x760 RGBA PNGs."""
from __future__ import annotations

import argparse
from collections import deque
from pathlib import Path

import numpy as np
from PIL import Image

ROOT = Path(__file__).resolve().parents[1]


def key_green_bg(im: Image.Image) -> Image.Image:
    rgb = np.array(im.convert("RGB"), dtype=np.float32)
    r, g, b = rgb[:, :, 0], rgb[:, :, 1], rgb[:, :, 2]
    h, w = r.shape

    green_excess = g - np.maximum(r, b)
    is_bg_seed = (green_excess > 45.0) & (g > 110.0)

    visited = np.zeros((h, w), dtype=bool)
    q: deque[tuple[int, int]] = deque()
    for x in range(w):
        for y in (0, h - 1):
            if is_bg_seed[y, x] and not visited[y, x]:
                visited[y, x] = True
                q.append((y, x))
    for y in range(h):
        for x in (0, w - 1):
            if is_bg_seed[y, x] and not visited[y, x]:
                visited[y, x] = True
                q.append((y, x))

    while q:
        cy, cx = q.popleft()
        for ny, nx in ((cy - 1, cx), (cy + 1, cx), (cy, cx - 1), (cy, cx + 1)):
            if 0 <= ny < h and 0 <= nx < w and not visited[ny, nx] and is_bg_seed[ny, nx]:
                visited[ny, nx] = True
                q.append((ny, nx))

    visited = visited | ((green_excess > 55.0) & (g > 130.0))

    band = visited.copy()
    for _ in range(3):
        up = np.pad(band[:-1, :], ((1, 0), (0, 0)), constant_values=False)
        dn = np.pad(band[1:, :], ((0, 1), (0, 0)), constant_values=False)
        lf = np.pad(band[:, :-1], ((0, 0), (1, 0)), constant_values=False)
        rt = np.pad(band[:, 1:], ((0, 0), (0, 1)), constant_values=False)
        band = band | up | dn | lf | rt

    alpha = np.ones((h, w), dtype=np.float32)
    alpha[visited] = 0.0
    edge = band & (~visited) & (green_excess > 8.0)
    alpha[edge] = np.clip(1.0 - (green_excess[edge] - 8.0) / 38.0, 0.0, 1.0)

    despill = band & (~visited) & (g > np.maximum(r, b))
    rgb[:, :, 1][despill] = np.maximum(r, b)[despill]

    rgba = np.dstack([
        np.clip(rgb[:, :, 0], 0, 255).astype(np.uint8),
        np.clip(rgb[:, :, 1], 0, 255).astype(np.uint8),
        np.clip(rgb[:, :, 2], 0, 255).astype(np.uint8),
        np.clip(alpha * 255.0, 0, 255).astype(np.uint8),
    ])
    return Image.fromarray(rgba, mode="RGBA")


def normalize_pose(rgba: Image.Image, target_w: int = 760, target_h: int = 760) -> Image.Image:
    arr = np.array(rgba)
    ys, xs = np.where(arr[:, :, 3] > 20)
    y0, x0, x1 = int(ys.min()), int(xs.min()), int(xs.max()) + 1
    cropped = rgba.crop((x0, max(0, y0 - 8), x1, rgba.height))

    scale = min((target_w - 40) / cropped.width, (target_h - 16) / cropped.height)
    nw = max(1, int(round(cropped.width * scale)))
    nh = max(1, int(round(cropped.height * scale)))
    resized = cropped.resize((nw, nh), Image.Resampling.LANCZOS)

    canvas = Image.new("RGBA", (target_w, target_h), (0, 0, 0, 0))
    canvas.paste(resized, ((target_w - nw) // 2, target_h - nh), resized)
    return canvas


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--point-up", required=True, type=Path)
    ap.add_argument("--shocked", required=True, type=Path)
    ap.add_argument("--thinking", required=True, type=Path)
    ap.add_argument("--explain", required=True, type=Path)
    ap.add_argument("--celebrate", required=True, type=Path)
    ap.add_argument("--out-dir", type=Path, default=ROOT / "assets" / "character" / "poses")
    ap.add_argument("--qa-out", type=Path, default=ROOT / "work" / "character_key_qa.png")
    args = ap.parse_args()

    sources = {
        "point_up": args.point_up,
        "shocked": args.shocked,
        "thinking": args.thinking,
        "explain": args.explain,
        "celebrate": args.celebrate,
    }
    args.out_dir.mkdir(parents=True, exist_ok=True)
    previews = []
    for name, src in sources.items():
        norm = normalize_pose(key_green_bg(Image.open(src)))
        norm.save(args.out_dir / f"{name}.png")
        previews.append(norm)

    # Headshot avatar from point_up
    pt = previews[0]
    arr = np.array(pt)
    ys, xs = np.where(arr[:, :, 3] > 20)
    top_y = int(ys.min())
    cx = int(np.median(xs[ys < top_y + 180]))
    box = 280
    head = pt.crop((max(0, cx - box // 2), max(0, top_y - 10), max(0, cx - box // 2) + box, max(0, top_y - 10) + box))
    head = head.resize((180, 180), Image.Resampling.LANCZOS)
    ava = Image.new("RGBA", (180, 180), (27, 27, 35, 255))
    ava.paste(head, (0, 0), head)
    ava.save(args.out_dir / "avatar.png")

    bgs = [(217, 104, 75, 255), (244, 241, 234, 255), (20, 20, 20, 255)]
    sheet = Image.new("RGBA", (len(previews) * 380, 380), (20, 20, 20, 255))
    for i, pose in enumerate(previews):
        tile = Image.new("RGBA", (380, 380), bgs[i % 3])
        tile.paste(pose.resize((380, 380), Image.Resampling.LANCZOS), (0, 0))
        sheet.paste(tile, (i * 380, 0))
    args.qa_out.parent.mkdir(parents=True, exist_ok=True)
    sheet.convert("RGB").save(args.qa_out)
    print(f"Saved {len(previews)} poses + avatar to {args.out_dir}; QA sheet -> {args.qa_out}")


if __name__ == "__main__":
    main()
