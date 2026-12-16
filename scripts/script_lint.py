#!/usr/bin/env python3
"""Pre-render scriptwriting quality gate inspired by viral-hooks-skill & reel-script-kit."""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

BANNED_CLICHES = (
    "in this video",
    "let's dive in",
    "welcome back",
    "without further ado",
    "the future of",
    "game changer",
)


def lint_script(script_path: Path) -> dict:
    cfg = json.loads(script_path.read_text(encoding="utf-8"))
    sentences = cfg.get("sentences", [])
    issues: list[str] = []

    if not (8 <= len(sentences) <= 15):
        issues.append(f"beat_count={len(sentences)} outside ideal 8-15 range")

    if sentences:
        hook = sentences[0].get("text", "").strip()
        hook_words = len(hook.split())
        if hook_words > 9:
            issues.append(f"hook too long ({hook_words} words > 9): {hook!r}")
        if not any(
            tok in hook.lower()
            for tok in ("?", "what if", "stop", "nobody", "never", "free", "$", "why", "every")
        ):
            issues.append(f"hook lacks curiosity/contrarian/shock trigger: {hook!r}")

    for i, item in enumerate(sentences, 1):
        txt = item.get("text", "").strip()
        words = len(txt.split())
        if words > 10:
            issues.append(f"beat {i} too wordy ({words} words > 10): {txt!r}")
        low = txt.lower()
        for bad in BANNED_CLICHES:
            if bad in low:
                issues.append(f"beat {i} uses banned AI cliche {bad!r}")

    if sentences:
        cta = sentences[-1].get("text", "").lower()
        if "comment" not in cta and "dm" not in cta:
            issues.append("final beat should include a clear Comment/DM CTA")

    return {
        "script": str(script_path),
        "beats": len(sentences),
        "passed": len(issues) == 0,
        "issues": issues,
    }


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("script_json", type=Path, help="Path to episodes/<slug>/script.json")
    args = ap.parse_args()
    if not args.script_json.is_file():
        print(f"error: not found: {args.script_json}", file=sys.stderr)
        return 2
    res = lint_script(args.script_json)
    print(json.dumps(res, indent=2))
    return 0 if res["passed"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
