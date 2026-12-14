#!/usr/bin/env python3
"""Day 7 Reel 3 (R21): LangGraph (langchain-ai/langgraph) — 12-beat high-motion reel."""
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
        # 01: Linear AI chains break.
        (
            "surf-coral",
            "point_up",
            'Linear AI chains <span class="hl">break.</span>',
            """
            <div class="b1-stage">
              <div class="b1-ring" id="b1ring"></div>
              <div class="b1-hero" id="b1hero">
                <div class="b1-top"><img class="ico-w" src="assets/icons/share-2.svg" alt=""/><span>langchain-ai / <b>langgraph</b></span><span class="b1-tag">STATEFUL</span></div>
                <div class="b1-cmd">[Plan] &rarr; [Act] &rarr; [Verify] &circlearrowleft;</div>
                <div class="b1-meter"><div class="b1-fill" id="b1fill"></div></div>
                <div class="b1-sub"><img class="ico-g" src="assets/icons/zap.svg" alt=""/><span>Cyclic multi-agent graphs &middot; Checkpoints</span></div>
              </div>
              <div class="chip cl" id="b1c1" data-layout-allow-overlap><img src="assets/icons/refresh-cw.svg" alt=""/>Cyclic Loops</div>
              <div class="chip cr" id="b1c2" data-layout-allow-overlap><img src="assets/icons/pause.svg" alt=""/>Human Gate</div>
            </div>""",
        ),
        # 02: Meet LangGraph.
        (
            "surf-dark",
            "shocked",
            'Meet <span class="hl">LangGraph.</span>',
            """
            <div class="dark-card tall-card" id="b2card">
              <div class="d-hdr"><img class="lg-ico" src="assets/logos/github_dark.svg" alt=""/><span>langchain-ai / <b>langgraph</b></span><span class="tag-org">MIT</span></div>
              <div class="big-stat"><img class="stat-ico" src="assets/icons/star.svg" alt=""/><span>12,000+ Stars</span></div>
              <div class="d-step"><img class="ico-g" src="assets/icons/trending-up.svg" alt=""/>Production agent orchestration engine</div>
            </div>""",
        ),
        # 03: Stateful multi-agent loops
        (
            "surf-cream",
            "explain",
            'Stateful <span class="hl">multi-agent</span> loops',
            """
            <div class="ui-card tall-card" id="b3card">
              <div class="row-top"><img class="lg-ico" src="assets/icons/layers.svg" alt=""/><span>Shared Graph State</span></div>
              <div class="d-step light"><img class="ico-g" src="assets/icons/check.svg" alt=""/>Researcher &rarr; Coder &rarr; Reviewer nodes</div>
              <div class="d-step light"><img class="ico-g" src="assets/icons/check.svg" alt=""/>Every node reads &amp; updates typed state</div>
            </div>""",
        ),
        # 04: with full control.
        (
            "surf-dark",
            "point_up",
            'with <span class="hl">full control.</span>',
            """
            <div class="dark-card tall-card" id="b4card">
              <div class="d-hdr"><img class="ico-o" src="assets/icons/sliders-horizontal.svg" alt=""/><span>Zero Black-Box Magic</span></div>
              <div class="term-l">graph.add_conditional_edges("agent", router)</div>
              <div class="term-ok"><img class="ico-g" src="assets/icons/circle-check.svg" alt=""/>Explicit deterministic routing</div>
            </div>""",
        ),
        # 05: Retry, branch & loop
        (
            "surf-cream",
            "point_up",
            '<span class="hl">Retry, branch</span> &amp; loop',
            """
            <div class="ui-card tall-card" id="b5card">
              <div class="row-top"><img class="lg-ico" src="assets/icons/refresh-cw.svg" alt=""/><span>Self-Correcting Flows</span></div>
              <div class="d-step light"><img class="ico-g" src="assets/icons/bug.svg" alt=""/>If tests fail &rarr; route back to Coder node</div>
              <div class="d-step light"><img class="ico-g" src="assets/icons/check.svg" alt=""/>If tests pass &rarr; ship PR &amp; exit</div>
            </div>""",
        ),
        # 06: in cyclic state graphs.
        (
            "surf-coral",
            "celebrate",
            'in <span class="hl">cyclic</span> state graphs.',
            """
            <div class="ui-card tall-card center-card" id="b6card">
              <div class="big-stat"><img class="stat-ico" src="assets/icons/share-2.svg" alt=""/><span>Nodes + Edges</span></div>
              <div class="sub-grid"><div><img class="ico-d" src="assets/icons/zap.svg" alt=""/>Visual LangGraph Studio debugger included</div></div>
            </div>""",
        ),
        # 07: Pause for human approval.
        (
            "surf-dark",
            "thinking",
            '<span class="hl">Pause</span> for human approval.',
            """
            <div class="dark-card tall-card" id="b7card">
              <div class="d-hdr"><img class="ico-o" src="assets/icons/pause.svg" alt=""/><span>interrupt_before=["deploy"]</span></div>
              <div class="d-step"><img class="ico-g" src="assets/icons/lock.svg" alt=""/>Freeze agent state in Postgres / SQLite</div>
              <div class="d-step"><img class="ico-g" src="assets/icons/check.svg" alt=""/>Resume hours later after human review</div>
            </div>""",
        ),
        # 08: Time-travel checkpoints.
        (
            "surf-cream",
            "shocked",
            '<span class="hl">Time-travel</span> checkpoints.',
            """
            <div class="ui-card tall-card center-card" id="b8card">
              <div class="big-stat"><img class="stat-ico" src="assets/icons/clock.svg" alt=""/><span>Replay Any Step</span></div>
              <div class="sub-grid"><div><img class="ico-d" src="assets/icons/refresh-cw.svg" alt=""/>Edit past state &amp; fork a new branch</div></div>
            </div>""",
        ),
        # 09: Python & TypeScript.
        (
            "surf-dark",
            "point_up",
            '<span class="hl">Python</span> &amp; TypeScript.',
            """
            <div class="m-grid2">
              <div class="dark-card m-box2"><img src="assets/logos/python.svg" alt=""/><b>Python</b><span>pip install langgraph</span></div>
              <div class="dark-card m-box2"><img src="assets/logos/nodejs.svg" alt=""/><b>TypeScript</b><span>@langchain/langgraph</span></div>
            </div>""",
        ),
        # 10: Token streaming built in.
        (
            "surf-coral",
            "explain",
            '<span class="hl">Token streaming</span> built in.',
            """
            <div class="ui-card tall-card" id="b10card">
              <div class="row-top"><img class="lg-ico" src="assets/icons/zap.svg" alt=""/><span>Real-Time UX</span></div>
              <div class="d-step light"><img class="ico-g" src="assets/icons/check.svg" alt=""/>Stream intermediate node steps &amp; tokens</div>
              <div class="d-step light"><img class="ico-g" src="assets/icons/check.svg" alt=""/>Works with any LLM provider or local Ollama</div>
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
              <div class="gh-name">langchain-ai / langgraph</div>
              <div class="sub-grid">
                <div><img class="ico-d" src="assets/icons/star.svg" alt=""/>12K+ Stars</div>
                <div><img class="ico-d" src="assets/icons/shield-check.svg" alt=""/>MIT License</div>
              </div>
            </div>""",
        ),
        # 12: Comment LANGGRAPH — I'll DM it.
        (
            "surf-dark",
            "celebrate",
            'Comment <span class="hl">&ldquo;LANGGRAPH&rdquo;</span>',
            reel_shell.ios_dm_cta_html(
                msg="here&rsquo;s the LangGraph GitHub link",
                link_title="langchain-ai / langgraph",
                link_sub="github.com/langchain-ai/langgraph &middot; Stateful AI agents",
                keyword="LANGGRAPH",
            ),
        ),
    ]

    extra_css = """
      .ico-w { width: 28px; height: 28px; filter: brightness(0) invert(1); flex: none; }
      .ico-d { width: 26px; height: 26px; flex: none; }
      .ico-o { width: 28px; height: 28px; filter: invert(53%) sepia(56%) saturate(1352%) hue-rotate(334deg) brightness(91%) contrast(91%); flex: none; }
      .ico-g { width: 28px; height: 28px; filter: invert(64%) sepia(52%) saturate(585%) hue-rotate(96deg) brightness(92%) contrast(92%); flex: none; }

      .b1-stage { position: relative; width: 888px; height: 470px; display: flex; align-items: center; justify-content: center; }
      .b1-ring { position: absolute; width: 450px; height: 450px; border-radius: 50%; border: 4px dashed rgba(255,253,248,0.42); }
      .b1-hero { width: 800px; background: #141418; border-radius: 30px; padding: 36px 40px; color: #FFFDF8; box-shadow: 0 30px 64px rgba(0,0,0,0.3); border: 2px solid rgba(255,255,255,0.14); display: flex; flex-direction: column; gap: 22px; z-index: 2; }
      .b1-top { display: flex; align-items: center; gap: 12px; font-size: 26px; color: #D4D4D8; }
      .b1-tag { margin-left: auto; padding: 6px 14px; border-radius: 999px; background: #D9684B; color: #FFFDF8; font-size: 19px; font-weight: 800; }
      .b1-cmd { font-family: "Mono", monospace; font-size: 32px; font-weight: 700; color: #4ADE80; }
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

      .m-grid2 { width: 888px; display: grid; grid-template-columns: repeat(2, 1fr); gap: 22px; }
      .m-box2 { width: auto; min-height: 360px; padding: 40px 28px; display: flex; flex-direction: column; align-items: center; justify-content: center; gap: 16px; text-align: center; }
      .m-box2 img { width: 76px; height: 76px; }
      .m-box2 b { font-size: 36px; }
      .m-box2 span { font-size: 25px; color: #A1A1AA; font-weight: 600; }
      .gh-big { width: 78px; height: 78px; }
      .gh-name { font-size: 42px; font-weight: 800; }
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
      tl.fromTo("#b5card", {{ y: 24, opacity: 0.85 }}, {{ y: 0, opacity: 1, duration: 0.22 }}, {s[4]});
      tl.fromTo("#b6card", {{ y: 24, scale: 0.94, opacity: 0.85 }}, {{ y: 0, scale: 1, opacity: 1, duration: 0.22 }}, {s[5]});
      tl.fromTo("#b7card", {{ y: 24, opacity: 0.85 }}, {{ y: 0, opacity: 1, duration: 0.22 }}, {s[6]});
      tl.fromTo("#b8card", {{ y: 24, scale: 0.94, opacity: 0.85 }}, {{ y: 0, scale: 1, opacity: 1, duration: 0.22 }}, {s[7]});
      tl.fromTo(".m-box2", {{ y: 24, scale: 0.94, opacity: 0.85 }}, {{ y: 0, scale: 1, opacity: 1, duration: 0.22, stagger: 0.08 }}, {s[8]});
      tl.fromTo("#b10card", {{ y: 24, opacity: 0.85 }}, {{ y: 0, opacity: 1, duration: 0.22 }}, {s[9]});
      tl.fromTo("#b11card", {{ y: 24, scale: 0.94, opacity: 0.85 }}, {{ y: 0, scale: 1, opacity: 1, duration: 0.22 }}, {s[10]});
      tl.fromTo("#b15phone", {{ y: 38, scale: 0.93, opacity: 0.85 }}, {{ y: 0, scale: 1, opacity: 1, duration: 0.28, ease: "back.out(1.5)" }}, {s[11]});
      tl.fromTo("#b15cta", {{ scale: 0.88, opacity: 0.85 }}, {{ scale: 1, opacity: 1, duration: 0.22, ease: "back.out(2)" }}, {s[11] + 0.14});
    """

    sfx_events = [
        ("sfx1", "assets/sfx/whoosh-fast-soft.wav", 0.03, 0.32),
        ("sfx2", "assets/sfx/impact-deep-firm.wav", s[1], 0.30),
        ("sfx3", "assets/sfx/swish-soft.wav", s[2], 0.28),
        ("sfx4", "assets/sfx/click-button-firm.wav", s[3], 0.28),
        ("sfx5", "assets/sfx/pop-small-in.wav", s[4], 0.28),
        ("sfx6", "assets/sfx/pop-medium-in.wav", s[5], 0.30),
        ("sfx7", "assets/sfx/notification-alert-soft.wav", s[6], 0.28),
        ("sfx8", "assets/sfx/pop-medium-in.wav", s[7], 0.28),
        ("sfx9", "assets/sfx/pop-small-in.wav", s[8], 0.28),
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
