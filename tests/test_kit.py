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
        for sfx in ("pop.wav", "click.wav", "whoosh.wav", "thump.wav", "whoosh-fast-soft.wav", "riser-1s-soft.wav", "impact-deep-firm.wav"):
            self.assertTrue((ROOT / "assets" / "sfx" / sfx).is_file(), f"missing sfx {sfx}")
        for logo in ("claude-ai-icon.svg", "github_dark.svg", "cursor_dark.svg", "gemini.svg", "python.svg"):
            self.assertTrue((ROOT / "assets" / "logos" / logo).is_file(), f"missing logo {logo}")
        for icon in ("terminal.svg", "database.svg", "shield-check.svg", "sparkles.svg"):
            self.assertTrue((ROOT / "assets" / "icons" / icon).is_file(), f"missing icon {icon}")
        for font in ("InstrumentSerif-Regular.ttf", "BarlowCondensed-Bold.ttf"):
            self.assertTrue((ROOT / "assets" / "fonts" / font).is_file(), f"missing font {font}")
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
        for helper in ("voice_timeline.py", "prep_character_sprites.py", "swap_character.py", "log_lesson.py", "reel_shell.py", "finalize_reel.py", "video_qa.py", "make_sheet.py", "new_episode.py"):
            self.assertTrue((ROOT / "scripts" / helper).is_file(), f"missing script {helper}")
        self.assertTrue((ROOT / "LEARNINGS.md").is_file())
        self.assertTrue((ROOT / "assets" / "character" / "character.json").is_file())
        self.assertTrue((ROOT / "assets" / "character" / "incoming" / "DROP_YOUR_CHARACTER_HERE.md").is_file())

    def test_shannon_pentester_builds_valid_composition(self) -> None:
        ep = ROOT / "episodes" / "shannon-pentester"
        r = subprocess.run([sys.executable, str(ep / "build.py")], capture_output=True, text=True)
        self.assertEqual(r.returncode, 0, r.stderr)
        html = (ep / "index.html").read_text(encoding="utf-8")
        tl = json.loads((ep / "timeline.json").read_text(encoding="utf-8"))
        self.assertEqual(len(tl["beats"]), 15)
        self.assertIn("assets/logos/claude-ai-icon.svg", html)
        self.assertIn("assets/icons/shield-check.svg", html)
        self.assertIn("InstrumentSerif", html)

    def test_swap_character_single_mode_in_memory(self) -> None:
        sys.path.insert(0, str(ROOT / "scripts"))
        import reel_shell
        import swap_character
        from PIL import Image
        import tempfile

        self.assertEqual(reel_shell.default_handle(), "@pvntypo")
        with tempfile.TemporaryDirectory() as td:
            img_path = Path(td) / "avatar.png"
            im = Image.new("RGB", (200, 200), (0, 255, 0))
            for x in range(60, 140):
                for y in range(40, 200):
                    im.putpixel((x, y), (220, 140, 90))
            im.save(img_path)
            poses = swap_character._single_to_five_poses(img_path)
            self.assertEqual(set(poses.keys()), {"point_up", "shocked", "thinking", "explain", "celebrate"})
            for p in poses.values():
                self.assertEqual(p.size, (760, 760))
                self.assertEqual(p.mode, "RGBA")

    def test_reel_analyzer_module_and_cli(self) -> None:
        self.assertTrue((ROOT / "scripts" / "reel_analyzer.py").is_file())
        r = subprocess.run([sys.executable, str(ROOT / "scripts" / "reel_analyzer.py"), "--help"], capture_output=True, text=True)
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertIn("Score a rendered reel", r.stdout)

    def test_motion_grade_and_flxkzy_shell_primitives(self) -> None:
        self.assertTrue((ROOT / "scripts" / "motion_grade.py").is_file())
        r = subprocess.run([sys.executable, str(ROOT / "scripts" / "motion_grade.py"), "--help"], capture_output=True, text=True)
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertIn("TRAVEL", r.stdout)
        sys.path.insert(0, str(ROOT / "scripts"))
        import reel_shell
        for tok in (".handle-pill", ".part-pill", ".k-setup", ".k-stamp", ".halftone-wipe", ".spotlight"):
            self.assertIn(tok, reel_shell.BASE_CSS)

    def test_prop_assets_and_new_logos_exist(self) -> None:
        sys.path.insert(0, str(ROOT / "scripts"))
        import prop_assets
        self.assertIn(".prop-macbook", prop_assets.PROP_CSS)
        self.assertIn("prop-macbook", prop_assets.macbook_frame("<div>hi</div>"))
        self.assertIn("prop-browser", prop_assets.browser_window("https://example.com", "<p>ok</p>"))
        self.assertIn("prop-folder", prop_assets.folder_prop("DOCS"))
        self.assertIn("VERIFIED", prop_assets.stamp_badge("VERIFIED"))
        self.assertIn("<svg", prop_assets.cable_connector())
        self.assertIn("85%", prop_assets.analog_gauge(85))
        self.assertIn("prop-cursor", prop_assets.cursor_pointer())
        self.assertIn("prop-confetti", prop_assets.confetti_burst())
        new_logos = [
            "ollama.svg", "huggingface.svg", "vercel.svg", "supabase.svg",
            "tailwindcss.svg", "postgresql.svg", "stripe.svg", "vscode.svg",
            "n8n.svg", "langchain.svg", "apple.svg", "anthropic_icon.svg",
        ]
        for name in new_logos:
            p = ROOT / "assets" / "logos" / name
            self.assertTrue(p.is_file(), f"Missing logo: {name}")
            self.assertIn("<svg", p.read_text(encoding="utf-8", errors="ignore"))


if __name__ == "__main__":
    unittest.main()
