#!/usr/bin/env python3
"""Day 4 Reel 2 (R11): Mem0 (mem0ai/mem0) — 13-beat high-motion reel."""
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
        # 01: Your AI forgets everything
        (
            "surf-coral",
            "point_up",
            'Your AI <span class="hl">forgets everything</span>',
            """
            <div class="b1-stage">
              <div class="b1-ring" id="b1ring"></div>
              <div class="b1-hero" id="b1hero">
                <div class="b1-top"><img class="ico-w" src="assets/icons/database.svg" alt=""/><span>mem0ai / <b>mem0</b></span><span class="b1-tag">MEMORY LAYER</span></div>
                <div class="b1-cmd">m.add("User prefers dark mode + Rust", user_id="pavan")</div>
                <div class="b1-meter"><div class="b1-fill" id="b1fill"></div></div>
                <div class="b1-sub"><img class="ico-g" src="assets/icons/zap.svg" alt=""/><span>Long-term memory across every session</span></div>
              </div>
              <div class="chip cl" id="b1c1" data-layout-allow-overlap><img src="assets/icons/sparkles.svg" alt=""/>-90% Tokens</div>
              <div class="chip cr" id="b1c2" data-layout-allow-overlap><img src="assets/logos/python.svg" alt=""/>3 Lines</div>
            </div>""",
        ),
        # 02: when you close the tab.
        (
            "surf-dark",
            "shocked",
            'when you <span class="hl">close the tab.</span>',
            """
            <div class="dark-card tall-card" id="b2card">
              <div class="d-hdr"><img class="ico-r" src="assets/icons/circle-x.svg" alt=""/><span>Stateless LLM Problem</span></div>
              <div class="d-step"><img class="ico-r" src="assets/icons/bug.svg" alt=""/>New session = total amnesia</div>
              <div class="d-step"><img class="ico-r" src="assets/icons/flame.svg" alt=""/>Users repeat their stack &amp; rules every day</div>
            </div>""",
        ),
        # 03: Meet Mem0.
        (
            "surf-cream",
            "shocked",
            'Meet <span class="hl">Mem0.</span>',
            """
            <div class="ui-card tall-card" id="b3card">
              <div class="row-top"><img class="lg-ico" src="assets/logos/github_light.svg" alt=""/><span>mem0ai / <b>mem0</b></span><span class="tag-blk">APACHE-2.0</span></div>
              <div class="big-stat"><img class="stat-ico" src="assets/icons/star.svg" alt=""/><span>30,000+ Stars</span></div>
              <div class="sub-grid"><div><img class="ico-d" src="assets/icons/database.svg" alt=""/>Universal AI Memory Layer</div></div>
            </div>""",
        ),
        # 04: Persistent AI memory
        (
            "surf-dark",
            "explain",
            'Persistent <span class="hl">AI memory</span>',
            """
            <div class="dark-card tall-card" id="b4card">
              <div class="d-hdr"><img class="ico-o" src="assets/icons/layers.svg" alt=""/><span>Graph + Vector Hybrid</span></div>
              <div class="d-step"><img class="ico-g" src="assets/icons/check.svg" alt=""/>User, Session &amp; Agent memory tiers</div>
              <div class="d-step"><img class="ico-g" src="assets/icons/check.svg" alt=""/>Resolves contradictions &amp; updates facts</div>
            </div>""",
        ),
        # 05: that learns every chat.
        (
            "surf-cream",
            "point_up",
            'that <span class="hl">learns</span> every chat.',
            """
            <div class="ui-card tall-card" id="b5card">
              <div class="row-top"><img class="lg-ico" src="assets/icons/message-circle.svg" alt=""/><span>Auto-Extracted Facts</span></div>
              <div class="d-step light"><img class="ico-g" src="assets/icons/check.svg" alt=""/>&ldquo;Building SaaS in Next.js + Supabase&rdquo;</div>
              <div class="d-step light"><img class="ico-g" src="assets/icons/check.svg" alt=""/>&ldquo;Allergic to peanuts &middot; Lives in Austin&rdquo;</div>
            </div>""",
        ),
        # 06: Stop stuffing huge histories.
        (
            "surf-coral",
            "thinking",
            'Stop stuffing <span class="hl">huge histories.</span>',
            """
            <div class="ui-card tall-card" id="b6card">
              <div class="row-top"><img class="lg-ico" src="assets/icons/chart-bar.svg" alt=""/><span>Prompt Context Size</span></div>
              <div class="bar-row light"><span>Full Chat</span><div class="bar-trk light"><div class="bar-f red" style="width:94%">18,000 tok</div></div></div>
              <div class="bar-row light"><span>Mem0</span><div class="bar-trk light"><div class="bar-f grn" id="b6bar" style="width:24%">1,400 tok</div></div></div>
            </div>""",
        ),
        # 07: Stores only key facts
        (
            "surf-dark",
            "explain",
            'Stores only <span class="hl">key facts</span>',
            """
            <div class="dark-card tall-card" id="b7card">
              <div class="d-hdr"><img class="ico-g" src="assets/icons/database.svg" alt=""/><span>m.search(query, user_id="pavan")</span></div>
              <div class="term-l">[{"memory": "Uses pnpm + Termux", "score": 0.94}]</div>
              <div class="term-ok"><img class="ico-g" src="assets/icons/zap.svg" alt=""/>Sub-50ms semantic retrieval</div>
            </div>""",
        ),
        # 08: and recalls them fast.
        (
            "surf-cream",
            "celebrate",
            'and recalls them <span class="hl">fast.</span>',
            """
            <div class="ui-card tall-card center-card" id="b8card">
              <div class="big-stat"><img class="stat-ico" src="assets/icons/clock.svg" alt=""/><span>&lt; 50 ms</span></div>
              <div class="sub-grid"><div><img class="ico-d" src="assets/icons/rocket.svg" alt=""/>Zero context bloat across 1,000+ chats</div></div>
            </div>""",
        ),
        # 09: 90% lower token costs.
        (
            "surf-dark",
            "shocked",
            '<span class="hl">90% lower</span> token costs.',
            """
            <div class="dark-card tall-card center-card" id="b9card">
              <div class="big-stat"><img class="stat-ico" src="assets/icons/trending-up.svg" alt=""/><span>-90% Cost</span></div>
              <div class="d-step"><img class="ico-g" src="assets/icons/circle-check.svg" alt=""/>Measured on LOCOMO benchmark</div>
            </div>""",
        ),
        # 10: 26% higher accuracy.
        (
            "surf-coral",
            "celebrate",
            '<span class="hl">26% higher</span> accuracy.',
            """
            <div class="ui-card tall-card center-card" id="b10card">
              <div class="big-stat"><img class="stat-ico" src="assets/icons/shield-check.svg" alt=""/><span>+26% Acc</span></div>
              <div class="sub-grid"><div><img class="ico-d" src="assets/icons/sparkles.svg" alt=""/>Beats raw OpenAI memory on recall</div></div>
            </div>""",
        ),
        # 11: Plug into OpenAI,
        (
            "surf-dark",
            "point_up",
            'Plug into <span class="hl">OpenAI,</span>',
            """
            <div class="dark-card tall-card" id="b11card">
              <div class="d-hdr"><img class="lg-ico" src="assets/logos/openai_dark.svg" alt=""/><span>Drop-In SDK</span></div>
              <div class="term-l">$ pip install mem0ai</div>
              <div class="term-ok"><img class="ico-g" src="assets/icons/check.svg" alt=""/>Works with OpenAI &amp; Claude</div>
            </div>""",
        ),
        # 11b: or LangGraph in 3 lines.
        (
            "surf-cream",
            "explain",
            'or <span class="hl">LangGraph</span> in 3 lines.',
            """
            <div class="ui-card tall-card" id="b11bcard">
              <div class="row-top"><img class="lg-ico" src="assets/logos/python.svg" alt=""/><span>Framework Ready</span></div>
              <div class="d-step light"><img class="ico-g" src="assets/icons/check.svg" alt=""/>LangGraph, CrewAI &amp; AutoGen</div>
              <div class="d-step light"><img class="ico-g" src="assets/icons/zap.svg" alt=""/>Self-host with Qdrant / Chroma</div>
            </div>""",
        ),
        # 12: Free. Open source.
        (
            "surf-coral",
            "celebrate",
            'Free. <span class="hl">Open source.</span>',
            """
            <div class="ui-card tall-card center-card" id="b12card">
              <img class="gh-big" src="assets/logos/github_light.svg" alt=""/>
              <div class="gh-name">mem0ai / mem0</div>
              <div class="sub-grid">
                <div><img class="ico-d" src="assets/icons/star.svg" alt=""/>30K+ Stars</div>
                <div><img class="ico-d" src="assets/icons/shield-check.svg" alt=""/>Apache-2.0</div>
              </div>
            </div>""",
        ),
        # 13: Comment MEM0 — I'll DM the repo.
        (
            "surf-dark",
            "celebrate",
            'Comment <span class="hl">&ldquo;MEM0&rdquo;</span>',
            reel_shell.ios_dm_cta_html(
                msg="here&rsquo;s the Mem0 GitHub link",
                link_title="mem0ai / mem0",
                link_sub="github.com/mem0ai/mem0 &middot; Memory layer for AI apps",
                keyword="MEM0",
            ),
        ),
    ]

    extra_css = """
      .ico-w { width: 28px; height: 28px; filter: brightness(0) invert(1); flex: none; }
      .ico-d { width: 26px; height: 26px; flex: none; }
      .ico-o { width: 28px; height: 28px; filter: invert(53%) sepia(56%) saturate(1352%) hue-rotate(334deg) brightness(91%) contrast(91%); flex: none; }
      .ico-g { width: 28px; height: 28px; filter: invert(64%) sepia(52%) saturate(585%) hue-rotate(96deg) brightness(92%) contrast(92%); flex: none; }
      .ico-r { width: 28px; height: 28px; filter: invert(32%) sepia(93%) saturate(3012%) hue-rotate(347deg) brightness(90%) contrast(96%); flex: none; }

      .b1-stage { position: relative; width: 888px; height: 470px; display: flex; align-items: center; justify-content: center; }
      .b1-ring { position: absolute; width: 450px; height: 450px; border-radius: 50%; border: 4px dashed rgba(255,253,248,0.42); }
      .b1-hero { width: 800px; background: #141418; border-radius: 30px; padding: 36px 40px; color: #FFFDF8; box-shadow: 0 30px 64px rgba(0,0,0,0.3); border: 2px solid rgba(255,255,255,0.14); display: flex; flex-direction: column; gap: 22px; z-index: 2; }
      .b1-top { display: flex; align-items: center; gap: 12px; font-size: 26px; color: #D4D4D8; }
      .b1-tag { margin-left: auto; padding: 6px 14px; border-radius: 999px; background: #D9684B; color: #FFFDF8; font-size: 19px; font-weight: 800; }
      .b1-cmd { font-family: "Mono", monospace; font-size: 24px; font-weight: 700; color: #4ADE80; }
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
      .tag-blk { margin-left: auto; padding: 8px 18px; border-radius: 999px; background: #141414; color: #FFFDF8; font-size: 20px; font-weight: 800; }
      .big-stat { display: flex; align-items: center; gap: 20px; font-family: "Condensed", sans-serif; font-size: 88px; font-weight: 800; line-height: 1; }
      .stat-ico { width: 64px; height: 64px; filter: invert(53%) sepia(56%) saturate(1352%) hue-rotate(334deg) brightness(91%) contrast(91%); }
      .sub-grid { display: flex; gap: 16px; flex-wrap: wrap; justify-content: center; }
      .sub-grid div { display: inline-flex; align-items: center; gap: 10px; padding: 12px 22px; border-radius: 999px; background: #F4EFE4; font-size: 25px; font-weight: 700; }

      .d-step { display: flex; align-items: center; gap: 16px; padding: 20px 24px; border-radius: 18px; background: rgba(255,255,255,0.07); font-size: 27px; font-weight: 600; }
      .d-step.light { background: #F4EFE4; color: #141414; }
      .term-l { font-family: "Mono", monospace; font-size: 23px; color: #E4E4E7; padding: 18px 22px; background: rgba(255,255,255,0.06); border-radius: 14px; }
      .term-ok { display: flex; align-items: center; gap: 12px; font-size: 27px; font-weight: 800; color: #4ADE80; }

      .bar-row { display: flex; align-items: center; gap: 18px; font-size: 25px; font-weight: 700; }
      .bar-row > span { width: 150px; flex: none; }
      .bar-trk.light { flex: 1; height: 48px; border-radius: 14px; background: #F4EFE4; overflow: hidden; padding: 4px; }
      .bar-f { height: 100%; border-radius: 10px; display: flex; align-items: center; justify-content: flex-end; padding-right: 14px; font-weight: 800; color: #FFFDF8; }
      .bar-f.red { background: #EF4444; }
      .bar-f.grn { background: #22C55E; }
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
      tl.fromTo("#b3card", {{ y: 24, scale: 0.94, opacity: 0.85 }}, {{ y: 0, scale: 1, opacity: 1, duration: 0.22 }}, {s[2]});
      tl.fromTo("#b4card", {{ y: 24, opacity: 0.85 }}, {{ y: 0, opacity: 1, duration: 0.22 }}, {s[3]});
      tl.fromTo("#b5card", {{ y: 24, opacity: 0.85 }}, {{ y: 0, opacity: 1, duration: 0.22 }}, {s[4]});
      tl.fromTo("#b6card", {{ y: 24, opacity: 0.85 }}, {{ y: 0, opacity: 1, duration: 0.22 }}, {s[5]});
      tl.fromTo("#b6bar", {{ scaleX: 1.8, transformOrigin: "left center" }}, {{ scaleX: 1, duration: 0.45 }}, {s[5] + 0.1});
      tl.fromTo("#b7card", {{ y: 24, opacity: 0.85 }}, {{ y: 0, opacity: 1, duration: 0.22 }}, {s[6]});
      tl.fromTo("#b8card", {{ y: 24, scale: 0.94, opacity: 0.85 }}, {{ y: 0, scale: 1, opacity: 1, duration: 0.22 }}, {s[7]});
      tl.fromTo("#b9card", {{ y: 24, scale: 0.94, opacity: 0.85 }}, {{ y: 0, scale: 1, opacity: 1, duration: 0.22 }}, {s[8]});
      tl.fromTo("#b10card", {{ y: 24, scale: 0.94, opacity: 0.85 }}, {{ y: 0, scale: 1, opacity: 1, duration: 0.22 }}, {s[9]});
      tl.fromTo("#b11card", {{ y: 24, opacity: 0.85 }}, {{ y: 0, opacity: 1, duration: 0.22 }}, {s[10]});
      tl.fromTo("#b11bcard", {{ y: 24, opacity: 0.85 }}, {{ y: 0, opacity: 1, duration: 0.22 }}, {s[11]});
      tl.fromTo("#b12card", {{ y: 24, scale: 0.94, opacity: 0.85 }}, {{ y: 0, scale: 1, opacity: 1, duration: 0.22 }}, {s[12]});
      tl.fromTo("#b15phone", {{ y: 38, scale: 0.93, opacity: 0.85 }}, {{ y: 0, scale: 1, opacity: 1, duration: 0.28, ease: "back.out(1.5)" }}, {s[13]});
      tl.fromTo("#b15cta", {{ scale: 0.88, opacity: 0.85 }}, {{ scale: 1, opacity: 1, duration: 0.22, ease: "back.out(2)" }}, {s[13] + 0.14});
    """

    sfx_events = [
        ("sfx1", "assets/sfx/whoosh-fast-soft.wav", 0.03, 0.32),
        ("sfx2", "assets/sfx/notification-error-soft.wav", s[1], 0.30),
        ("sfx3", "assets/sfx/impact-deep-firm.wav", s[2], 0.30),
        ("sfx4", "assets/sfx/click-button-firm.wav", s[3], 0.28),
        ("sfx5", "assets/sfx/pop-small-in.wav", s[4], 0.28),
        ("sfx6", "assets/sfx/pop-medium-in.wav", s[5], 0.30),
        ("sfx7", "assets/sfx/keyboard-return-firm.wav", s[6], 0.28),
        ("sfx8", "assets/sfx/swish-soft.wav", s[7], 0.28),
        ("sfx9", "assets/sfx/impact-deep-firm.wav", s[8], 0.30),
        ("sfx10", "assets/sfx/pop-medium-in.wav", s[9], 0.30),
        ("sfx11", "assets/sfx/keyboard-letter-soft.wav", s[10], 0.28),
        ("sfx12", "assets/sfx/pop-small-in.wav", s[11], 0.28),
        ("sfx13", "assets/sfx/riser-1s-soft.wav", s[12], 0.26),
        ("sfx14", "assets/sfx/notification-attention-soft.wav", s[13], 0.34),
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
