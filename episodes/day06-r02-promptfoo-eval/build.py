#!/usr/bin/env python3
"""Day 6 Reel 2 (R17): Promptfoo (promptfoo/promptfoo) — 12-beat high-motion reel."""
from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "scripts"))

import reel_shell  # noqa: E402

EP_DIR = Path(__file__).resolve().parent


def build() -> None:
    tl = json.loads((EP_DIR / "timeline.json").read_text(encoding="utf-8"))
    beats = tl["beats"]
    s = [float(b["start"]) for b in beats]

    specs = [
        # 01: Stop guessing if prompts work.
        (
            "surf-coral",
            "point_up",
            'Stop <span class="hl">guessing</span> if prompts work.',
            """
            <div class="b1-stage">
              <div class="b1-ring" id="b1ring"></div>
              <div class="b1-hero" id="b1hero">
                <div class="b1-top"><img class="ico-w" src="assets/icons/shield-check.svg" alt=""/><span>promptfoo / <b>promptfoo</b></span><span class="b1-tag">EVAL + REDTEAM</span></div>
                <div class="b1-cmd">$ npx promptfoo@latest eval</div>
                <div class="b1-meter"><div class="b1-fill" id="b1fill"></div></div>
                <div class="b1-sub"><img class="ico-g" src="assets/icons/check.svg" alt=""/><span>48/50 assertions passed &middot; 0 leaks</span></div>
              </div>
              <div class="chip cl" id="b1c1" data-layout-allow-overlap><img src="assets/icons/bug.svg" alt=""/>Red-Team</div>
              <div class="chip cr" id="b1c2" data-layout-allow-overlap><img src="assets/icons/chart-bar.svg" alt=""/>CI Matrix</div>
            </div>""",
        ),
        # 02: Meet Promptfoo.
        (
            "surf-dark",
            "shocked",
            'Meet <span class="hl">Promptfoo.</span>',
            """
            <div class="dark-card tall-card" id="b2card">
              <div class="d-hdr"><img class="lg-ico" src="assets/logos/github_dark.svg" alt=""/><span>promptfoo / <b>promptfoo</b></span><span class="tag-org">MIT</span></div>
              <div class="big-stat"><img class="stat-ico" src="assets/icons/star.svg" alt=""/><span>100,000+ Devs</span></div>
              <div class="d-step"><img class="ico-g" src="assets/icons/shield-check.svg" alt=""/>Automated LLM evals &amp; security testing</div>
            </div>""",
        ),
        # 03: Test & red-team LLMs
        (
            "surf-cream",
            "explain",
            'Test &amp; <span class="hl">red-team</span> LLMs',
            """
            <div class="ui-card tall-card" id="b3card">
              <div class="row-top"><img class="lg-ico" src="assets/icons/sliders-horizontal.svg" alt=""/><span>Declarative YAML Suite</span></div>
              <div class="d-step light"><img class="ico-g" src="assets/icons/check.svg" alt=""/>Catch prompt regressions in GitHub CI</div>
              <div class="d-step light"><img class="ico-g" src="assets/icons/check.svg" alt=""/>Score accuracy, latency &amp; token cost</div>
            </div>""",
        ),
        # 04: right in your terminal.
        (
            "surf-dark",
            "point_up",
            'right in <span class="hl">your terminal.</span>',
            """
            <div class="dark-card tall-card" id="b4card">
              <div class="d-hdr"><img class="ico-g" src="assets/icons/terminal.svg" alt=""/><span>Live Matrix View</span></div>
              <div class="term-l">assert: contains-json &middot; llm-rubric &middot; cost &lt; $0.01</div>
              <div class="term-ok"><img class="ico-g" src="assets/icons/circle-check.svg" alt=""/>Local web dashboard included</div>
            </div>""",
        ),
        # 05: Compare Claude & Ollama
        (
            "surf-cream",
            "point_up",
            'Compare <span class="hl">Claude &amp; Ollama</span>',
            """
            <div class="m-grid3">
              <div class="ui-card m-box3"><img src="assets/logos/claude-ai-icon.svg" alt=""/><b>Claude 3.7</b><span>98% Pass</span></div>
              <div class="ui-card m-box3"><img src="assets/logos/openai.svg" alt=""/><b>GPT-4o</b><span>94% Pass</span></div>
              <div class="ui-card m-box3"><img class="ico-d" src="assets/icons/cpu.svg" alt=""/><b>Qwen 2.5</b><span>91% Pass</span></div>
            </div>""",
        ),
        # 06: on real test cases.
        (
            "surf-coral",
            "celebrate",
            'on <span class="hl">real test cases.</span>',
            """
            <div class="ui-card tall-card center-card" id="b6card">
              <div class="big-stat"><img class="stat-ico" src="assets/icons/chart-bar.svg" alt=""/><span>Side-by-Side</span></div>
              <div class="sub-grid"><div><img class="ico-d" src="assets/icons/check.svg" alt=""/>Pick the cheapest model that passes 100%</div></div>
            </div>""",
        ),
        # 07: Automated red-team scans
        (
            "surf-dark",
            "shocked",
            'Automated <span class="hl">red-team</span> scans',
            """
            <div class="dark-card tall-card" id="b7card">
              <div class="d-hdr"><img class="ico-r" src="assets/icons/bug.svg" alt=""/><span>Adversarial Probes</span></div>
              <div class="d-step"><img class="ico-r" src="assets/icons/flame.svg" alt=""/>Simulates 50+ attack vectors automatically</div>
              <div class="d-step"><img class="ico-g" src="assets/icons/shield-check.svg" alt=""/>OWASP LLM Top-10 coverage built in</div>
            </div>""",
        ),
        # 08: stop injection & leaks.
        (
            "surf-cream",
            "thinking",
            'stop <span class="hl">injection &amp; leaks.</span>',
            """
            <div class="ui-card tall-card" id="b8card">
              <div class="row-top"><img class="lg-ico" src="assets/icons/lock.svg" alt=""/><span>Zero Production Surprises</span></div>
              <div class="d-step light"><img class="ico-g" src="assets/icons/check.svg" alt=""/>Blocks system-prompt extraction &amp; PII leaks</div>
              <div class="d-step light"><img class="ico-g" src="assets/icons/check.svg" alt=""/>Tests RAG &amp; tool-calling agents end-to-end</div>
            </div>""",
        ),
        # 09: One npx command.
        (
            "surf-dark",
            "point_up",
            'One <span class="hl">npx</span> command.',
            """
            <div class="dark-card tall-card" id="b9card">
              <div class="d-hdr"><img class="ico-g" src="assets/icons/terminal.svg" alt=""/><span>Quickstart</span></div>
              <div class="term-l">$ npx promptfoo@latest init</div>
              <div class="term-ok"><img class="ico-g" src="assets/icons/rocket.svg" alt=""/>Zero Python or Docker setup needed</div>
            </div>""",
        ),
        # 10: Runs 100% locally.
        (
            "surf-coral",
            "explain",
            'Runs <span class="hl">100% locally.</span>',
            """
            <div class="ui-card tall-card center-card" id="b10card">
              <div class="big-stat"><img class="stat-ico" src="assets/icons/lock.svg" alt=""/><span>Private CLI</span></div>
              <div class="sub-grid"><div><img class="ico-d" src="assets/icons/check.svg" alt=""/>Your prompts &amp; test data never leave your repo</div></div>
            </div>""",
        ),
        # 11: Free. Open source.
        (
            "surf-cream",
            "celebrate",
            'Free. <span class="hl">Open source.</span>',
            """
            <div class="ui-card tall-card center-card" id="b11card">
              <img class="gh-big" src="assets/logos/github_light.svg" alt=""/>
              <div class="gh-name">promptfoo / promptfoo</div>
              <div class="sub-grid">
                <div><img class="ico-d" src="assets/icons/shield-check.svg" alt=""/>LLM Security</div>
                <div><img class="ico-d" src="assets/icons/star.svg" alt=""/>MIT License</div>
              </div>
            </div>""",
        ),
        # 12: Comment PROMPTFOO — I'll DM it.
        (
            "surf-dark",
            "celebrate",
            'Comment <span class="hl">&ldquo;PROMPTFOO&rdquo;</span>',
            reel_shell.ios_dm_cta_html(
                msg="here&rsquo;s the Promptfoo GitHub link",
                link_title="promptfoo / promptfoo",
                link_sub="github.com/promptfoo/promptfoo &middot; LLM evals &amp; red-teaming",
                keyword="PROMPTFOO",
            ),
        ),
    ]

    extra_css = """
      .ico-w { width: 28px; height: 28px; filter: brightness(0) invert(1); flex: none; }
      .ico-d { width: 26px; height: 26px; flex: none; }
      .ico-g { width: 28px; height: 28px; filter: invert(64%) sepia(52%) saturate(585%) hue-rotate(96deg) brightness(92%) contrast(92%); flex: none; }
      .ico-r { width: 28px; height: 28px; filter: invert(32%) sepia(93%) saturate(3012%) hue-rotate(347deg) brightness(90%) contrast(96%); flex: none; }

      .b1-stage { position: relative; width: 888px; height: 470px; display: flex; align-items: center; justify-content: center; }
      .b1-ring { position: absolute; width: 450px; height: 450px; border-radius: 50%; border: 4px dashed rgba(255,253,248,0.42); }
      .b1-hero { width: 800px; background: #141418; border-radius: 30px; padding: 36px 40px; color: #FFFDF8; box-shadow: 0 30px 64px rgba(0,0,0,0.3); border: 2px solid rgba(255,255,255,0.14); display: flex; flex-direction: column; gap: 22px; z-index: 2; }
      .b1-top { display: flex; align-items: center; gap: 12px; font-size: 26px; color: #D4D4D8; }
      .b1-tag { margin-left: auto; padding: 6px 14px; border-radius: 999px; background: #D9684B; color: #FFFDF8; font-size: 19px; font-weight: 800; }
      .b1-cmd { font-family: "Mono", monospace; font-size: 30px; font-weight: 700; color: #4ADE80; }
      .b1-meter { width: 100%; height: 18px; border-radius: 999px; background: rgba(255,255,255,0.12); overflow: hidden; }
      .b1-fill { width: 100%; height: 100%; background: linear-gradient(90deg, #D9684B, #FBBF24, #4ADE80); transform-origin: left center; }
      .b1-sub { display: flex; align-items: center; gap: 12px; font-size: 25px; color: #E4E4E7; font-weight: 600; }
      .chip { position: absolute; display: flex; align-items: center; gap: 10px; padding: 12px 24px; border-radius: 999px; background: #FFFDF8; color: #141414; font-size: 25px; font-weight: 800; box-shadow: 0 14px 30px rgba(0,0,0,0.22); z-index: 3; }
      .chip img { width: 26px; height: 26px; }
      .cl { top: 14px; left: 24px; }
      .cr { bottom: 14px; right: 24px; }

      .tall-card { min-height: 380px; padding: 38px 42px; display: flex; flex-direction: column; justify-content: center; gap: 22px; }
      .center-card { align-items: center; text-align: center; }
      .row-top, .d-hdr { display: flex; align-items: center; gap: 14px; font-size: 30px; font-weight: 700; }
      .lg-ico { width: 42px; height: 42px; }
      .tag-org { margin-left: auto; padding: 8px 18px; border-radius: 999px; background: #D9684B; color: #FFFDF8; font-size: 20px; font-weight: 800; }
      .big-stat { display: flex; align-items: center; gap: 20px; font-family: "Condensed", sans-serif; font-size: 88px; font-weight: 800; line-height: 1; }
      .stat-ico { width: 64px; height: 64px; filter: invert(53%) sepia(56%) saturate(1352%) hue-rotate(334deg) brightness(91%) contrast(91%); }
      .sub-grid { display: flex; gap: 16px; flex-wrap: wrap; justify-content: center; }
      .sub-grid div { display: inline-flex; align-items: center; gap: 10px; padding: 12px 22px; border-radius: 999px; background: #F4EFE4; font-size: 25px; font-weight: 700; }

      .d-step { display: flex; align-items: center; gap: 16px; padding: 20px 24px; border-radius: 18px; background: rgba(255,255,255,0.07); font-size: 27px; font-weight: 600; }
      .d-step.light { background: #F4EFE4; color: #141414; }
      .term-l { font-family: "Mono", monospace; font-size: 24px; color: #E4E4E7; padding: 18px 22px; background: rgba(255,255,255,0.06); border-radius: 14px; }
      .term-ok { display: flex; align-items: center; gap: 12px; font-size: 27px; font-weight: 800; color: #4ADE80; }

      .m-grid3 { width: 888px; display: grid; grid-template-columns: repeat(3, 1fr); gap: 18px; }
      .m-box3 { width: auto; min-height: 330px; padding: 34px 18px; display: flex; flex-direction: column; align-items: center; justify-content: center; gap: 14px; text-align: center; }
      .m-box3 img { width: 58px; height: 58px; }
      .m-box3 b { font-size: 30px; }
      .m-box3 span { font-size: 23px; color: #22C55E; font-weight: 800; }
      .gh-big { width: 78px; height: 78px; }
      .gh-name { font-size: 46px; font-weight: 800; }
    """

    custom_js = f"""
      tl.fromTo("#b1hero", {{ y: 55, scale: 0.85, opacity: 0.7 }}, {{ y: 0, scale: 1, opacity: 1, duration: 0.44, ease: "back.out(1.6)" }}, 0.02);
      tl.fromTo("#b1fill", {{ scaleX: 0.05 }}, {{ scaleX: 1, duration: 1.4, ease: "power2.inOut" }}, 0.04);
      tl.fromTo("#b1ring", {{ scale: 0.65, rotation: 0 }}, {{ scale: 1.18, rotation: 180, duration: 1.45, ease: "power1.inOut" }}, 0.02);
      tl.fromTo("#b1c1", {{ x: -60, y: 20 }}, {{ x: 0, y: -12, duration: 0.9, ease: "sine.inOut" }}, 0.1);
      tl.fromTo("#b1c2", {{ x: 60, y: -20 }}, {{ x: 0, y: 12, duration: 0.9, ease: "sine.inOut" }}, 0.2);

      tl.fromTo("#b2card", {{ y: 24, opacity: 0.85 }}, {{ y: 0, opacity: 1, duration: 0.22 }}, {s[1]});
      tl.fromTo("#b3card", {{ y: 24, opacity: 0.85 }}, {{ y: 0, opacity: 1, duration: 0.22 }}, {s[2]});
      tl.fromTo("#b4card", {{ y: 24, opacity: 0.85 }}, {{ y: 0, opacity: 1, duration: 0.22 }}, {s[3]});
      tl.fromTo(".m-box3", {{ y: 24, scale: 0.94, opacity: 0.85 }}, {{ y: 0, scale: 1, opacity: 1, duration: 0.22, stagger: 0.08 }}, {s[4]});
      tl.fromTo("#b6card", {{ y: 24, scale: 0.94, opacity: 0.85 }}, {{ y: 0, scale: 1, opacity: 1, duration: 0.22 }}, {s[5]});
      tl.fromTo("#b7card", {{ y: 24, opacity: 0.85 }}, {{ y: 0, opacity: 1, duration: 0.22 }}, {s[6]});
      tl.fromTo("#b8card", {{ y: 24, opacity: 0.85 }}, {{ y: 0, opacity: 1, duration: 0.22 }}, {s[7]});
      tl.fromTo("#b9card", {{ y: 24, opacity: 0.85 }}, {{ y: 0, opacity: 1, duration: 0.22 }}, {s[8]});
      tl.fromTo("#b10card", {{ y: 24, scale: 0.94, opacity: 0.85 }}, {{ y: 0, scale: 1, opacity: 1, duration: 0.22 }}, {s[9]});
      tl.fromTo("#b11card", {{ y: 24, scale: 0.94, opacity: 0.85 }}, {{ y: 0, scale: 1, opacity: 1, duration: 0.22 }}, {s[10]});
      tl.fromTo("#b15phone", {{ y: 38, scale: 0.93, opacity: 0.85 }}, {{ y: 0, scale: 1, opacity: 1, duration: 0.28, ease: "back.out(1.5)" }}, {s[11]});
      tl.fromTo("#b15cta", {{ scale: 0.88, opacity: 0.85 }}, {{ scale: 1, opacity: 1, duration: 0.22, ease: "back.out(2)" }}, {s[11] + 0.14});
    """

    sfx_events = [
        ("sfx1", "assets/sfx/whoosh-fast-soft.wav", 0.03, 0.32),
        ("sfx2", "assets/sfx/impact-deep-firm.wav", s[1], 0.30),
        ("sfx3", "assets/sfx/swish-soft.wav", s[2], 0.28),
        ("sfx4", "assets/sfx/keyboard-return-firm.wav", s[3], 0.28),
        ("sfx5", "assets/sfx/pop-small-in.wav", s[4], 0.28),
        ("sfx6", "assets/sfx/pop-medium-in.wav", s[5], 0.30),
        ("sfx7", "assets/sfx/notification-alert-soft.wav", s[6], 0.30),
        ("sfx8", "assets/sfx/click-button-firm.wav", s[7], 0.28),
        ("sfx9", "assets/sfx/keyboard-letter-soft.wav", s[8], 0.28),
        ("sfx10", "assets/sfx/swish-medium.wav", s[9], 0.28),
        ("sfx11", "assets/sfx/riser-1s-soft.wav", s[10], 0.26),
        ("sfx12", "assets/sfx/notification-attention-soft.wav", s[11], 0.34),
    ]

    out = reel_shell.render_composition(
        EP_DIR,
        specs=specs,
        sfx_events=sfx_events,
        extra_css=extra_css,
        custom_js=custom_js,
    )
    print(f"Built {out} ({len(beats)} beats, {tl['duration']}s)")


if __name__ == "__main__":
    build()
