#!/usr/bin/env python3
"""Scaffold a new episode folder under episodes/<slug>/ ready for agent customization."""
from __future__ import annotations

import argparse
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("slug", help="Episode folder name under episodes/ (e.g. openai-crypto-flaw)")
    args = ap.parse_args()

    ep_dir = ROOT / "episodes" / args.slug
    if ep_dir.exists():
        raise SystemExit(f"Episode already exists: {ep_dir}")
    (ep_dir / "assets").mkdir(parents=True, exist_ok=True)

    (ep_dir / "PLAN.md").write_text(
        f"# Plan — {args.slug} (9:16, 30 fps)\n\n"
        "## Brief & Verified Sources\n- Source URLs & verified metrics here.\n\n"
        "## 12–16 Beat Storyboard\n"
        "| # | Anchor Word | Surface | Pose | Headline | Bespoke UI Card |\n"
        "|---|---|---|---|---|---|\n",
        encoding="utf-8",
    )

    (ep_dir / "script.json").write_text(
        '{\n'
        '  "voice": "en-US-AndrewNeural",\n'
        '  "rate": "+12%",\n'
        '  "gap": 0.12,\n'
        '  "tail_pad": 0.45,\n'
        '  "sentences": [\n'
        '    {\n'
        '      "text": "Replace with your hook sentence.",\n'
        '      "anchors": [\n'
        '        { "word": "Replace", "occ": 0, "caption": "Replace with hook" }\n'
        '      ]\n'
        '    }\n'
        '  ]\n'
        '}\n',
        encoding="utf-8",
    )

    (ep_dir / "build.py").write_text(
        '#!/usr/bin/env python3\n'
        '"""Build episode index.html using scripts/reel_shell.py."""\n'
        'import json\n'
        'import sys\n'
        'from pathlib import Path\n\n'
        'ROOT = Path(__file__).resolve().parents[2]\n'
        'sys.path.insert(0, str(ROOT / "scripts"))\n'
        'import reel_shell\n\n'
        'EP_DIR = Path(__file__).resolve().parent\n\n\n'
        'def build() -> None:\n'
        '    tl = json.loads((EP_DIR / "timeline.json").read_text(encoding="utf-8"))\n'
        '    s = [float(b["start"]) for b in tl["beats"]]\n'
        '    # Define 12-16 bespoke (surface, pose, headline_html, stage_html) beats\n'
        '    specs = []\n'
        '    sfx_events = []\n'
        '    extra_css = ""\n'
        '    custom_js = ""\n'
        '    out = reel_shell.render_composition(EP_DIR, specs, sfx_events, extra_css, custom_js)\n'
        '    print(f"Built {out}")\n\n\n'
        'if __name__ == "__main__":\n'
        '    build()\n',
        encoding="utf-8",
    )
    print(f"Scaffolded {ep_dir}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
