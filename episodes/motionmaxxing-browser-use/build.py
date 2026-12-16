#!/usr/bin/env python3
"""MotionMaxxing + Real Screenshots + 10-Pose Showcase: Browser Use (60fps)."""
from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "scripts"))

import prop_assets  # noqa: E402
import reel_shell  # noqa: E402

EP_DIR = Path(__file__).resolve().parent


def build() -> None:
    tl = json.loads((EP_DIR / "timeline.json").read_text(encoding="utf-8"))
    beats = tl["beats"]
    s = [float(b["start"]) for b in beats]

    chapters = [
        "PART 1/4", "PART 1/4", "PART 1/4",
        "PART 2/4", "PART 2/4", "PART 2/4",
        "PART 3/4", "PART 3/4", "PART 3/4",
        "PART 4/4", "PART 4/4", "PART 4/4",
    ]

    b1_folder = prop_assets.folder_prop(
        "SELENIUM", color="#ef4444", label_color="#FFFDF8", width=116,
        cls="prop-3d", style="position:absolute;top:-18px;left:16px;z-index:4;",
    )
    b1_cable = prop_assets.cable_connector(
        color="#22c55e", width=170, height=44,
        cls="flow-cable", style="position:absolute;top:20px;left:128px;z-index:3;",
    )
    b1_stamp = prop_assets.stamp_badge(
        "RETIRED", color="#ef4444", tilt_deg=-9,
        style="position:absolute;bottom:-18px;right:20px;z-index:5;font-size:30px;",
    )
    b2_repo = prop_assets.screenshot_card(
        "assets/media/github_repo.png",
        "https://github.com/browser-use/browser-use",
        caption="Live GitHub Repo · MIT Open Source",
        cls="prop-3d",
    )
    b3_site = prop_assets.screenshot_card(
        "assets/media/site_home.png",
        "https://browser-use.com",
        caption="Autonomous Web Agent in Action",
        dark=True,
        cls="prop-3d",
    )
    b3_cursor = prop_assets.cursor_pointer(
        cls="b3-cursor", style="bottom:68px;right:64px;z-index:26;",
    )
    b4_mac = prop_assets.macbook_frame(
        """
        <div class="d-hdr"><img class="ico-o" src="assets/icons/globe.svg" alt=""/><span>Agent(task="Book cheapest flight")</span><span class="tag-org">RUNNING</span></div>
        <div class="term-l" style="margin-top:12px;">[Step 1] Vision + DOM parsed &rarr; Clicking Search...</div>
        <div class="b1-meter" style="margin-top:12px;"><div class="b1-fill" id="b4fill"></div></div>
        """,
        cls="prop-3d", style="z-index:20;",
    )
    b6_stamp = prop_assets.stamp_badge(
        "0 SELECTORS", color="#22c55e", tilt_deg=-8,
        style="position:absolute;top:-22px;right:18px;z-index:5;font-size:28px;",
    )
    b9_cable = prop_assets.cable_connector(
        color="#38bdf8", width=180, height=46, cls="flow-cable",
    )
    b10_gauge = prop_assets.analog_gauge(
        97, label="SUCCESS", accent="#4ADE80", label_color="#111827", width=164,
    )
    b11_confetti = prop_assets.confetti_burst(
        style="position:absolute;top:-34px;left:50%;transform:translateX(-50%);z-index:1;",
    )
    b11_stamp = prop_assets.stamp_badge(
        "60 SECONDS", color="#22c55e", tilt_deg=-9,
        style="position:absolute;top:-22px;right:18px;z-index:25;font-size:28px;",
    )

    specs = [
        # 01: Stop writing brittle browser scripts. (point_viewer)
        (
            "surf-coral",
            "point_viewer",
            '<span class="k-setup">Stop writing</span><span class="k-stamp hl">BRITTLE SCRIPTS.</span>',
            f"""
            <div class="b1-stage">
              <div class="pulse-orb" style="top:-20px;right:-30px;"></div>
              <div class="b1-hero prop-3d" id="b1hero">
                <div class="b1-top"><img class="ico-w" src="assets/icons/globe.svg" alt=""/><span>Old Scraper &middot; <b>Selector Hell</b></span><span class="b1-tag">BROKEN</span></div>
                <div class="b1-cmd">div.btn-v2 &gt; span:nth-child(4)</div>
                <div class="b1-meter"><div class="b1-fill" id="b1fill"></div></div>
                <div class="b1-sub"><img class="ico-r" src="assets/icons/circle-x.svg" alt=""/><span>One UI tweak &amp; your script crashes</span></div>
              </div>
              <div id="b1fold" data-layout-allow-overlap>{b1_folder}</div>
              <div id="b1cable" data-layout-allow-overlap>{b1_cable}</div>
              <div id="b1stamp" data-layout-allow-overlap>{b1_stamp}</div>
            </div>""",
        ),
        # 02: This free open-source agent (talking + REAL GitHub screenshot)
        (
            "surf-cream",
            "talking",
            '<span class="k-setup">This free</span><span class="k-stamp hl">AI AGENT</span>',
            f"""
            <div id="b2card" style="width:888px;">{b2_repo}</div>""",
        ),
        # 03: clicks websites like a human. (laptop + REAL site screenshot + cursor)
        (
            "surf-dark",
            "laptop",
            '<span class="k-setup">clicks sites</span><span class="k-stamp hl">LIKE A HUMAN.</span>',
            f"""
            <div class="spotlight"></div>
            <div class="pulse-orb cool" style="top:0;left:40px;"></div>
            <div id="b3card" style="width:888px;position:relative;z-index:20;">
              {b3_site}
              <div id="b3cursor" data-layout-allow-overlap>{b3_cursor}</div>
            </div>""",
        ),
        # 04: It is called Browser Use. (confident + MacBook)
        (
            "surf-cream",
            "confident",
            '<span class="k-setup">It&rsquo;s called</span><span class="k-stamp hl">BROWSER USE.</span>',
            f"""
            <div id="b4card" style="width:888px;">{b4_mac}</div>""",
        ),
        # 05: Reads live DOM and screenshots. (explain)
        (
            "surf-dark",
            "explain",
            '<span class="k-setup">Reads live</span><span class="k-stamp hl">DOM + VISION.</span>',
            """
            <div class="dark-card tall-card prop-3d" id="b5card">
              <div class="d-hdr"><img class="ico-g" src="assets/icons/eye.svg" alt=""/><span>Visual + Structural Understanding</span></div>
              <div class="d-step"><img class="ico-o" src="assets/icons/zap.svg" alt=""/>Sees buttons, modals &amp; tabs in real time</div>
              <div class="d-step"><img class="ico-g" src="assets/icons/check.svg" alt=""/>Recovers automatically from popups</div>
            </div>""",
        ),
        # 06: Zero CSS selectors needed. (shocked + 0 SELECTORS stamp)
        (
            "surf-coral",
            "shocked",
            '<span class="k-setup">Zero</span><span class="k-stamp hl">CSS SELECTORS.</span>',
            f"""
            <div class="ui-card tall-card prop-3d" id="b6card" style="position:relative;">
              <div id="b6stamp" data-layout-allow-overlap>{b6_stamp}</div>
              <div class="cmp bad"><img class="ico-r" src="assets/icons/circle-x.svg" alt=""/><div><b>Hardcoded XPath</b><span>Breaks every deploy</span></div></div>
              <div class="cmp good"><img class="ico-g" src="assets/icons/rocket.svg" alt=""/><div><b>Browser Use</b><span>Plain English goal &rarr; Done</span></div></div>
            </div>""",
        ),
        # 07: Books flights, fills web forms, (smartphone)
        (
            "surf-cream",
            "smartphone",
            '<span class="k-setup">Books flights,</span><span class="k-stamp hl">FILLS FORMS,</span>',
            """
            <div class="m-grid3">
              <div class="ui-card m-box3 prop-3d"><img class="ico-o" src="assets/icons/globe.svg" alt=""/><b>Travel</b><span>Flights</span></div>
              <div class="ui-card m-box3 prop-3d"><img class="ico-g" src="assets/icons/file-code.svg" alt=""/><b>Forms</b><span>Auto-Fill</span></div>
              <div class="ui-card m-box3 prop-3d"><img class="ico-d" src="assets/icons/database.svg" alt=""/><b>Extract</b><span>Clean JSON</span></div>
            </div>""",
        ),
        # 08: scrapes sites without breaking. (thinking)
        (
            "surf-dark",
            "thinking",
            '<span class="k-setup">scrapes sites</span><span class="k-stamp hl">UNBROKEN.</span>',
            """
            <div class="spotlight"></div>
            <div class="dark-card tall-card center-card prop-3d" id="b8card" style="z-index:20;">
              <div class="big-stat" style="color:#FFFDF8;"><img class="stat-ico" src="assets/icons/shield-check.svg" alt=""/><span>Self-Healing</span></div>
              <div class="term-ok"><img class="ico-g" src="assets/icons/check.svg" alt=""/>Adapts live when layouts change</div>
            </div>""",
        ),
        # 09: Works with Claude and Ollama. (point_up + flow cable)
        (
            "surf-cream",
            "point_up",
            '<span class="k-setup">Works with</span><span class="k-stamp hl">CLAUDE + OLLAMA.</span>',
            f"""
            <div class="ui-card tall-card prop-3d" id="b9card">
              <div class="b9-flow">
                <div class="node-box light"><img src="assets/logos/claude-ai-icon.svg" alt=""/><b>Claude</b></div>
                <div id="b9cable">{b9_cable}</div>
                <div class="node-box light"><img src="assets/logos/ollama.svg" alt=""/><b>Ollama</b></div>
              </div>
              <div class="sub-grid"><div><img class="ico-d" src="assets/icons/check.svg" alt=""/>Cloud or 100% local LLM</div></div>
            </div>""",
        ),
        # 10: Just pip install browser-use. (laptop + gauge)
        (
            "surf-coral",
            "laptop",
            '<span class="k-setup">Just</span><span class="k-stamp hl">PIP INSTALL.</span>',
            f"""
            <div class="ui-card tall-card center-card prop-3d" id="b10card">
              <div id="b10gauge">{b10_gauge}</div>
              <div class="term-light" style="font-size:28px;font-weight:800;">$ pip install browser-use</div>
            </div>""",
        ),
        # 11: Run it locally in sixty seconds. (celebrate + confetti + 60 SECONDS)
        (
            "surf-dark",
            "celebrate",
            '<span class="k-setup">Run locally in</span><span class="k-stamp hl">60 SECONDS.</span>',
            f"""
            <div class="spotlight"></div>
            <div class="dark-card tall-card prop-3d" id="b11card" style="z-index:20;position:relative;">
              <div id="b11conf" data-layout-allow-overlap>{b11_confetti}</div>
              <div id="b11stamp" data-layout-allow-overlap>{b11_stamp}</div>
              <div class="d-hdr" style="z-index:2;"><img class="lg-ico prop-logo-light" src="assets/logos/github_dark.svg" alt=""/><span>browser-use / browser-use</span></div>
              <div class="cab-row" style="z-index:2;">
                <div class="cab-box"><b>LICENSE</b><span>MIT</span></div>
                <div class="cab-box"><b>COST</b><span>$0</span></div>
                <div class="cab-box"><b>SETUP</b><span>60s</span></div>
              </div>
            </div>""",
        ),
        # 12: Comment AGENT, I'll DM the repo. (point_viewer + iOS DM CTA)
        (
            "surf-dark",
            "point_viewer",
            '<span class="k-setup">Comment</span><span class="k-stamp hl">&ldquo;AGENT&rdquo;</span>',
            reel_shell.ios_dm_cta_html(
                msg="here&rsquo;s the Browser Use GitHub repo",
                link_title="browser-use / browser-use",
                link_sub="github.com/browser-use/browser-use &middot; MIT",
                keyword="AGENT",
            ),
        ),
    ]

    extra_css = prop_assets.PROP_CSS + prop_assets.MOTION_V2_CSS + """
      .hl-title { top: 196px; }
      .stage { top: 430px; }
      .ico-w { width: 28px; height: 28px; filter: brightness(0) invert(1); flex: none; }
      .ico-d { width: 26px; height: 26px; flex: none; }
      .ico-o { width: 28px; height: 28px; filter: invert(53%) sepia(56%) saturate(1352%) hue-rotate(334deg) brightness(91%) contrast(91%); flex: none; }
      .ico-g { width: 28px; height: 28px; filter: invert(64%) sepia(52%) saturate(585%) hue-rotate(96deg) brightness(92%) contrast(92%); flex: none; }
      .ico-r { width: 28px; height: 28px; filter: invert(32%) sepia(93%) saturate(3012%) hue-rotate(347deg) brightness(90%) contrast(96%); flex: none; }

      .b1-stage { position: relative; width: 888px; height: 470px; display: flex; align-items: center; justify-content: center; }
      .b1-hero { width: 800px; background: #141418; border-radius: 30px; padding: 36px 40px; color: #FFFDF8; box-shadow: 0 30px 64px rgba(0,0,0,0.3); border: 2px solid rgba(255,255,255,0.14); display: flex; flex-direction: column; gap: 22px; z-index: 2; }
      .b1-top { display: flex; align-items: center; gap: 12px; font-size: 26px; color: #D4D4D8; }
      .b1-tag { margin-left: auto; padding: 6px 14px; border-radius: 999px; background: #ef4444; color: #FFFDF8; font-size: 19px; font-weight: 800; }
      .b1-cmd { font-family: "Mono", monospace; font-size: 32px; font-weight: 800; color: #f87171; }
      .b1-meter { width: 100%; height: 18px; border-radius: 999px; background: rgba(255,255,255,0.12); overflow: hidden; }
      .b1-fill { width: 100%; height: 100%; background: linear-gradient(90deg, #D9684B, #FBBF24, #4ADE80); transform-origin: left center; }
      .b1-sub { display: flex; align-items: center; gap: 12px; font-size: 25px; color: #E4E4E7; font-weight: 600; }

      .tall-card { min-height: 360px; padding: 36px 42px; display: flex; flex-direction: column; justify-content: center; gap: 22px; }
      .center-card { align-items: center; text-align: center; }
      .row-top, .d-hdr { display: flex; align-items: center; gap: 14px; font-size: 30px; font-weight: 700; }
      .lg-ico { width: 42px; height: 42px; }
      .tag-org { margin-left: auto; padding: 8px 18px; border-radius: 999px; background: #22C55E; color: #141414; font-size: 20px; font-weight: 800; }
      .big-stat { display: flex; align-items: center; gap: 20px; font-family: "Condensed", sans-serif; font-size: 84px; font-weight: 800; line-height: 1; }
      .stat-ico { width: 64px; height: 64px; filter: invert(53%) sepia(56%) saturate(1352%) hue-rotate(334deg) brightness(91%) contrast(91%); }
      .sub-grid { display: flex; gap: 16px; flex-wrap: wrap; justify-content: center; }
      .sub-grid div { display: inline-flex; align-items: center; gap: 10px; padding: 12px 22px; border-radius: 999px; background: #F4EFE4; font-size: 23px; font-weight: 700; }

      .cmp { display: flex; align-items: center; gap: 20px; padding: 24px 28px; border-radius: 22px; }
      .cmp.bad { background: #FEF2F2; border: 2px solid #FECACA; }
      .cmp.good { background: #ECFDF5; border: 2px solid #A7F3D0; }
      .cmp b { display: block; font-size: 30px; color: #141414; }
      .cmp span { font-size: 23px; color: #52525B; }

      .d-step { display: flex; align-items: center; gap: 16px; padding: 18px 22px; border-radius: 18px; background: rgba(255,255,255,0.07); font-size: 26px; font-weight: 600; }
      .term-l { font-family: "Mono", monospace; font-size: 23px; color: #E4E4E7; padding: 18px 22px; background: rgba(255,255,255,0.06); border-radius: 14px; }
      .term-light { font-family: "Mono", monospace; font-size: 24px; color: #141414; padding: 18px 22px; background: #F4EFE4; border-radius: 14px; }
      .term-ok { display: flex; align-items: center; gap: 12px; font-size: 26px; font-weight: 800; color: #4ADE80; }

      .b9-flow { display: flex; align-items: center; justify-content: space-between; gap: 12px; }
      .node-box { flex: 1; background: #F4EFE4; border: 1.5px solid #e5e7eb; border-radius: 20px; padding: 22px 14px; display: flex; flex-direction: column; align-items: center; gap: 10px; color: #141414; }
      .node-box img { width: 52px; height: 52px; }
      .node-box b { font-size: 25px; }

      .m-grid3 { width: 888px; display: grid; grid-template-columns: repeat(3, 1fr); gap: 18px; }
      .m-box3 { width: auto; min-height: 310px; padding: 30px 16px; display: flex; flex-direction: column; align-items: center; justify-content: center; gap: 14px; text-align: center; }
      .m-box3 img { width: 56px; height: 56px; }
      .m-box3 b { font-size: 29px; }
      .m-box3 span { font-size: 22px; color: #22C55E; font-weight: 700; }

      .cab-row { display: grid; grid-template-columns: repeat(3, 1fr); gap: 16px; }
      .cab-box { background: rgba(255,255,255,0.07); border: 1.5px solid rgba(255,255,255,0.14); border-radius: 20px; padding: 24px 14px; text-align: center; display: flex; flex-direction: column; gap: 8px; }
      .cab-box b { font-family: "Mono", monospace; font-size: 21px; color: #A1A1AA; }
      .cab-box span { font-family: "Condensed", sans-serif; font-size: 60px; font-weight: 800; color: #4ADE80; line-height: 1; }
    """

    rig_js = prop_assets.camera_rig_js(s, float(tl["duration"]))
    custom_js = f"""
{prop_assets.MOTIONMAXXING_EASES_JS}
{rig_js}
      tl.fromTo("#b1hero", {{ y: 48, rotationX: -12, scale: 0.88, opacity: 0.75 }}, {{ y: 0, rotationX: 0, scale: 1, opacity: 1, duration: 0.36, ease: "mm.snapSettle" }}, 0.02);
      tl.fromTo("#b1fill", {{ scaleX: 0.05 }}, {{ scaleX: 1, duration: 1.1, ease: "mm.softLand" }}, 0.04);
      tl.fromTo("#b1fold", {{ x: -45, rotation: -6 }}, {{ x: 0, rotation: 0, duration: 0.45, ease: "mm.whip" }}, 0.06);
      tl.fromTo("#b1stamp", {{ scale: 2.1, opacity: 0 }}, {{ scale: 1, opacity: 1, duration: 0.28, ease: "mm.crashIn" }}, 0.28);

      tl.fromTo("#b2card", {{ rotationY: -10, y: 28, opacity: 0.85 }}, {{ rotationY: 0, y: 0, opacity: 1, duration: 0.32, ease: "mm.snapSettle" }}, {s[1]});
      tl.fromTo("#b3card", {{ rotationX: 10, scale: 0.92, opacity: 0.85 }}, {{ rotationX: 0, scale: 1, opacity: 1, duration: 0.32, ease: "mm.softLand" }}, {s[2]});
      tl.fromTo("#b3cursor", {{ x: 60, y: 48, scale: 1.8, opacity: 0 }}, {{ x: -18, y: -14, scale: 1, opacity: 1, duration: 0.42, ease: "mm.snapSettle" }}, {s[2] + 0.12});
      tl.fromTo("#b4card", {{ rotationY: 10, y: 26, opacity: 0.85 }}, {{ rotationY: 0, y: 0, opacity: 1, duration: 0.32, ease: "mm.snapSettle" }}, {s[3]});
      tl.fromTo("#b4fill", {{ scaleX: 0.08 }}, {{ scaleX: 1, duration: 0.95, ease: "mm.softLand" }}, {s[3] + 0.06});
      tl.fromTo("#b5card", {{ y: 26, rotationX: -8, opacity: 0.85 }}, {{ y: 0, rotationX: 0, opacity: 1, duration: 0.30, ease: "mm.softLand" }}, {s[4]});
      tl.fromTo("#b6card", {{ y: 26, scale: 0.94, opacity: 0.85 }}, {{ y: 0, scale: 1, opacity: 1, duration: 0.30, ease: "mm.snapSettle" }}, {s[5]});
      tl.fromTo("#b6stamp", {{ scale: 2.0, opacity: 0 }}, {{ scale: 1, opacity: 1, duration: 0.26, ease: "mm.crashIn" }}, {s[5] + 0.14});
      tl.fromTo(".m-box3", {{ rotationY: -16, y: 28, scale: 0.9, opacity: 0.8 }}, {{ rotationY: 0, y: 0, scale: 1, opacity: 1, duration: 0.28, stagger: 0.08, ease: "mm.snapSettle" }}, {s[6]});
      tl.fromTo("#b8card", {{ rotationX: 8, y: 24, opacity: 0.85 }}, {{ rotationX: 0, y: 0, opacity: 1, duration: 0.30, ease: "mm.softLand" }}, {s[7]});
      tl.fromTo("#b9card", {{ y: 24, scale: 0.92, opacity: 0.85 }}, {{ y: 0, scale: 1, opacity: 1, duration: 0.28, ease: "mm.snapSettle" }}, {s[8]});
      tl.fromTo("#b10card", {{ rotationY: -8, scale: 0.93, opacity: 0.85 }}, {{ rotationY: 0, scale: 1, opacity: 1, duration: 0.28, ease: "mm.softLand" }}, {s[9]});
      tl.fromTo("#b10gauge", {{ scale: 1.5, opacity: 0 }}, {{ scale: 1, opacity: 1, duration: 0.30, ease: "mm.crashIn" }}, {s[9] + 0.08});
      tl.fromTo("#b11card", {{ rotationX: 8, scale: 0.94, opacity: 0.85 }}, {{ rotationX: 0, scale: 1, opacity: 1, duration: 0.28, ease: "mm.snapSettle" }}, {s[10]});
      tl.fromTo(".cab-box", {{ y: 18, scale: 0.88 }}, {{ y: 0, scale: 1, duration: 0.26, stagger: 0.07, ease: "mm.snapSettle" }}, {s[10] + 0.06});
      tl.fromTo("#b11conf", {{ scale: 0.4, opacity: 0 }}, {{ scale: 1.1, opacity: 1, duration: 0.34, ease: "mm.whip" }}, {s[10] + 0.08});
      tl.fromTo("#b11stamp", {{ scale: 2.0, opacity: 0 }}, {{ scale: 1, opacity: 1, duration: 0.26, ease: "mm.crashIn" }}, {s[10] + 0.16});
      tl.fromTo("#b15phone", {{ y: 38, scale: 0.93, opacity: 0.85 }}, {{ y: 0, scale: 1, opacity: 1, duration: 0.30, ease: "mm.snapSettle" }}, {s[11]});
      tl.fromTo("#b15cta", {{ scale: 0.88, opacity: 0.85 }}, {{ scale: 1, opacity: 1, duration: 0.24, ease: "mm.crashIn" }}, {s[11] + 0.14});
    """

    sfx_events = [
        ("sfx1", "assets/sfx/whoosh-fast-soft.wav", 0.03, 0.32),
        ("sfx2", "assets/sfx/pop-medium-in.wav", s[1], 0.30),
        ("sfx3", "assets/sfx/impact-deep-firm.wav", s[2], 0.32),
        ("sfx4", "assets/sfx/swish-soft.wav", s[3], 0.28),
        ("sfx5", "assets/sfx/click-button-firm.wav", s[4], 0.28),
        ("sfx6", "assets/sfx/whoosh-medium-soft.wav", s[5], 0.30),
        ("sfx7", "assets/sfx/pop-small-in.wav", s[6], 0.28),
        ("sfx8", "assets/sfx/pop-medium-in.wav", s[7], 0.30),
        ("sfx9", "assets/sfx/riser-1s-soft.wav", s[8], 0.26),
        ("sfx10", "assets/sfx/impact-deep-firm.wav", s[9], 0.32),
        ("sfx11", "assets/sfx/pop-medium-in.wav", s[10], 0.30),
        ("sfx12", "assets/sfx/notification-attention-soft.wav", s[11], 0.34),
    ]

    out = reel_shell.render_composition(
        EP_DIR,
        specs=specs,
        sfx_events=sfx_events,
        extra_css=extra_css,
        custom_js=custom_js,
        handle_pill=True,
        chapter_labels=chapters,
        halftone_at=[s[2], s[5], s[9]],
    )
    print(f"Built {out} ({len(beats)} beats, {tl['duration']}s)")


if __name__ == "__main__":
    build()
