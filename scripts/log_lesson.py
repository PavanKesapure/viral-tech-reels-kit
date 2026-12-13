#!/usr/bin/env python3
"""Record a mistake, fix, and reusable rule into LEARNINGS.md and episode RETRO.md."""
from __future__ import annotations

import argparse
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
LEARNINGS = ROOT / "LEARNINGS.md"


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--episode", required=True, help="Episode slug (e.g. context-mode)")
    ap.add_argument("--title", required=True, help="Short 4-8 word lesson title")
    ap.add_argument("--mistake", required=True, help="What went wrong or felt off")
    ap.add_argument("--fix", required=True, help="How it was fixed in code/assets/copy")
    ap.add_argument("--rule", required=True, help="Permanent rule future episodes must follow")
    args = ap.parse_args()

    day = datetime.now(timezone.utc).strftime("%Y-%m-%d")
    entry = (
        f"\n### [{day}] ({args.episode}) {args.title}\n"
        f"- **Mistake**: {args.mistake}\n"
        f"- **Fix**: {args.fix}\n"
        f"- **Rule**: {args.rule}\n"
    )

    if LEARNINGS.is_file():
        LEARNINGS.write_text(LEARNINGS.read_text(encoding="utf-8") + entry, encoding="utf-8")
    else:
        LEARNINGS.write_text("# Kit Learnings\n" + entry, encoding="utf-8")

    ep_dir = ROOT / "episodes" / args.episode
    if ep_dir.is_dir():
        retro = ep_dir / "RETRO.md"
        header = "" if retro.is_file() else f"# Retrospective — {args.episode}\n"
        prev = retro.read_text(encoding="utf-8") if retro.is_file() else header
        retro.write_text(prev + entry, encoding="utf-8")

    print(f"Logged lesson to {LEARNINGS}" + (f" and {ep_dir / 'RETRO.md'}" if ep_dir.is_dir() else ""))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
