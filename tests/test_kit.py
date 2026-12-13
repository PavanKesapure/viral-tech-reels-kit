#!/usr/bin/env python3
"""Contract & hygiene tests for viral-tech-reels-kit."""
from __future__ import annotations

import json
import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


class TestViralReelsKit(unittest.TestCase):
    def test_agent_entry_files_and_skill_exist(self) -> None:
        for fname in ("AGENTS.md", "GEMINI.md", "CLAUDE.md", "README.md"):
            self.assertTrue((ROOT / fname).is_file(), f"missing {fname}")
        skill = ROOT / ".agents" / "skills" / "viral-tech-reels" / "SKILL.md"
        self.assertTrue(skill.is_file())
        text = skill.read_text(encoding="utf-8")
        self.assertIn("WordBoundary", text)
        self.assertIn("3_DgSYV3TGbEE", text)

    def test_character_poses_and_assets_exist(self) -> None:
        poses = ROOT / "assets" / "character" / "poses"
        for name in ("point_up.png", "shocked.png", "thinking.png", "explain.png", "celebrate.png", "avatar.png"):
            self.assertTrue((poses / name).is_file(), f"missing pose {name}")
        for sfx in ("pop.wav", "click.wav", "whoosh.wav", "thump.wav"):
            self.assertTrue((ROOT / "assets" / "sfx" / sfx).is_file(), f"missing sfx {sfx}")
        self.assertTrue((ROOT / "assets" / "music" / "lofi_tech_bed.wav").is_file())
        self.assertTrue((ROOT / "assets" / "vendor" / "gsap.min.js").is_file())

    def test_context_mode_builds_valid_composition(self) -> None:
        ep = ROOT / "episodes" / "context-mode"
        r = subprocess.run([sys.executable, str(ep / "build.py")], capture_output=True, text=True)
        self.assertEqual(r.returncode, 0, r.stderr)
        html = (ep / "index.html").read_text(encoding="utf-8")
        tl = json.loads((ep / "timeline.json").read_text(encoding="utf-8"))
        self.assertEqual(len(tl["beats"]), 15)
        self.assertIn('class="beat ', html)
        self.assertIn("window.__timelines[\"main\"] = tl", html)
        self.assertIn("immediateRender: false", html)
        self.assertIn("@pvntypo", html)
        self.assertIn("assets/character/point_up.png", html)
        self.assertTrue((ep / "assets" / "captions.srt").is_file())
        self.assertTrue((ep / "assets" / "voice.wav").is_file())
        for helper in ("voice_timeline.py", "prep_character_sprites.py", "reel_shell.py", "finalize_reel.py", "video_qa.py", "make_sheet.py", "new_episode.py"):
            self.assertTrue((ROOT / "scripts" / helper).is_file(), f"missing script {helper}")


if __name__ == "__main__":
    unittest.main()
