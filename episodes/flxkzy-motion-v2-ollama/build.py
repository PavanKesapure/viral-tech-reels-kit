#!/usr/bin/env python3
"""@itsflxkzy Motion V2 Showcase: Local AI Free on Your Laptop (Ollama) — 60fps 3D camera rig."""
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
        "API BILL", color="#ef4444", label_color="#FFFDF8", width=118,
        cls="b1-folder prop-3d", style="position:absolute;top:-18px;left:16px;z-index:4;",
    )
    b1_cable = prop_assets.cable_connector(
        color="#22c55e", width=170, height=44,
        cls="flow-cable", style="position:absolute;top:20px;left:128px;z-index:3;",
    )
    b1_stamp = prop_assets.stamp_badge(
        "$0 / MO", color="#22c55e", tilt_deg=-8,
        cls="b1-stamp", style="position:absolute;bottom:-18px;right:20px;z-index:5;font-size:32px;",
    )
    b3_mac = prop_assets.macbook_frame(
        """
        <div class="d-hdr"><img class="lg-ico prop-logo-light" src="assets/logos/ollama.svg" alt=""/><span>ollama run llama3.2</span><span class="tag-org">LOCAL</span></div>
        <div class="term-l" style="margin-top:12px;">&gt;&gt;&gt; pulling manifest... 100% &middot; 82 tok/s</div>
        <div class="b1-meter" style="margin-top:12px;"><div class="b1-fill" id="b3fill"></div></div>
        """,
        cls="prop-3d", style="z-index:20;",
    )
    b4_stamp = prop_assets.stamp_badge(
        "0 KEYS", color="#16a34a", tilt_deg=-9,
        cls="b4-stamp", style="position:absolute;top:-22px;right:20px;z-index:5;font-size:30px;",
    )
    b5_folder = prop_assets.folder_prop(
        "WEIGHTS", color="#38bdf8", label_color="#E4E4E7", width=124,
        cls="prop-3d",
    )
    b6_browser = prop_assets.browser_window(
        "http://localhost:11434/api/chat",
        """
        <div class="row-top"><img class="lg-ico" src="assets/logos/ollama.svg" alt=""/><span>Local Inference Server</span><span class="tag-org">OFFLINE OK</span></div>
        <div class="d-step light" style="margin-top:14px;"><img class="ico-g" src="assets/icons/globe.svg" alt=""/>Airplane mode &middot; Still responds in 18ms</div>
        """,
        cls="prop-3d",
    )
    b6_cursor = prop_assets.cursor_pointer(
        cls="b6-cursor", style="bottom:24px;right:48px;z-index:6;",
    )
    b7_cable = prop_assets.cable_connector(
        color="#38bdf8", width=190, height=48, cls="flow-cable",
    )
    b9_gauge = prop_assets.analog_gauge(
        96, label="SPEED", accent="#4ADE80", label_color="#111827", width=164,
    )
    b10_stamp = prop_assets.stamp_badge(
        "UNLIMITED", color="#22c55e", tilt_deg=8,
        style="position:absolute;top:-22px;right:18px;z-index:5;font-size:28px;",
    )
    b11_confetti = prop_assets.confetti_burst(
        style="position:absolute;top:-34px;left:50%;transform:translateX(-50%);z-index:1;",
    )
    b11_stamp = prop_assets.stamp_badge(
        "VERIFIED", color="#22c55e", tilt_deg=-10,
        style="position:absolute;top:-22px;right:18px;z-index:25;font-size:30px;",
    )

    specs = [
        # 01: Stop paying two hundred monthly.
        (
            "surf-coral",
            "shocked",
            '<span class="k-setup">Stop paying</span><span class="k-stamp hl">$200 / MO.</span>',
            f"""
            <div class="b1-stage">
              <div class="pulse-orb" style="top:-20px;right:-30px;"></div>
              <div class="b1-hero prop-3d" id="b1hero">
                <div class="b1-top"><img class="ico-w" src="assets/logos/ollama.svg" alt=""/><span>Local AI &middot; <b>Zero Cloud Bill</b></span><span class="b1-tag">SAVE $2,400/YR</span></div>
                <div class="b1-cmd"><span style="text-decoration:line-through;color:#f87171;">$200/mo</span> &rarr; <b>$0/mo</b></div>
                <div class="b1-meter"><div class="b1-fill" id="b1fill"></div></div>
                <div class="b1-sub"><img class="ico-g" src="assets/icons/zap.svg" alt=""/><span>Runs free on your own CPU / GPU</span></div>
              </div>
              <div id="b1fold" data-layout-allow-overlap>{b1_folder}</div>
              <div id="b1cable" data-layout-allow-overlap>{b1_cable}</div>
              <div id="b1stamp" data-layout-allow-overlap>{b1_stamp}</div>
            </div>""",
        ),
        # 02: One tiny terminal command
        (
            "surf-cream",
            "point_up",
            '<span class="k-setup">One tiny</span><span class="k-stamp hl">COMMAND</span>',
            """
            <div class="ui-card tall-card prop-3d" id="b2card">
              <div class="row-top"><img class="lg-ico" src="assets/logos/ollama.svg" alt=""/><span>Terminal</span><span class="tag-blk">1 LINE</span></div>
              <div class="term-light" style="font-size:30px;font-weight:800;">$ ollama run llama3.2</div>
              <div class="d-step light"><img class="ico-g" src="assets/icons/circle-check.svg" alt=""/>Downloads &amp; boots in seconds</div>
            </div>""",
        ),
        # 03: runs Llama on your laptop. (Halftone Wipe -> Studio Dark + Spotlight + MacBook)
        (
            "surf-dark",
            "celebrate",
            '<span class="k-setup">runs Llama</span><span class="k-stamp hl">ON LAPTOP.</span>',
            f"""
            <div class="spotlight"></div>
            <div class="pulse-orb cool" style="top:0;left:40px;"></div>
            <div id="b3card" style="width:888px;z-index:20;">{b3_mac}</div>""",
        ),
        # 04: Zero cloud API keys.
        (
            "surf-cream",
            "explain",
            '<span class="k-setup">Zero cloud</span><span class="k-stamp hl">API KEYS.</span>',
            f"""
            <div class="ui-card tall-card prop-3d" id="b4card" style="position:relative;">
              <div id="b4stamp" data-layout-allow-overlap>{b4_stamp}</div>
              <div class="cmp bad"><img class="ico-r" src="assets/icons/circle-x.svg" alt=""/><div><b>Cloud APIs</b><span>Billing tokens &middot; Rate limits &middot; Keys</span></div></div>
              <div class="cmp good"><img class="ico-g" src="assets/icons/rocket.svg" alt=""/><div><b>Ollama Local</b><span>No keys &middot; No credit card needed</span></div></div>
            </div>""",
        ),
        # 05: Zero data leaves home.
        (
            "surf-dark",
            "thinking",
            '<span class="k-setup">Zero data</span><span class="k-stamp hl">LEAVES HOME.</span>',
            f"""
            <div class="dark-card tall-card prop-3d" id="b5card">
              <div class="b5-row">
                <div style="flex:1;display:flex;flex-direction:column;gap:14px;">
                  <div class="d-hdr"><img class="ico-g" src="assets/icons/shield-check.svg" alt=""/><span>100% On-Device</span></div>
                  <div class="d-step"><img class="ico-o" src="assets/icons/lock.svg" alt=""/>Prompts &amp; code stay on SSD</div>
                </div>
                <div id="b5fold" style="flex:none;">{b5_folder}</div>
              </div>
            </div>""",
        ),
        # 06: Works completely offline too. (Halftone Wipe -> Coral + Browser + Cursor)
        (
            "surf-coral",
            "shocked",
            '<span class="k-setup">Works</span><span class="k-stamp hl">OFFLINE TOO.</span>',
            f"""
            <div id="b6card" style="width:888px;position:relative;">
              {b6_browser}
              <div id="b6cursor" data-layout-allow-overlap>{b6_cursor}</div>
            </div>""",
        ),
        # 07: Connects VS Code and LangChain,
        (
            "surf-dark",
            "explain",
            '<span class="k-setup">Connects</span><span class="k-stamp hl">VS CODE,</span>',
            f"""
            <div class="spotlight"></div>
            <div class="dark-card tall-card prop-3d" id="b7card" style="z-index:20;">
              <div class="b7-flow">
                <div class="node-box"><img class="prop-logo-light" src="assets/logos/vscode.svg" alt=""/><b>VS Code</b></div>
                <div id="b7cable">{b7_cable}</div>
                <div class="node-box"><img class="prop-logo-light" src="assets/logos/langchain.svg" alt=""/><b>LangChain</b></div>
              </div>
              <div class="term-ok" style="justify-content:center;"><img class="ico-g" src="assets/icons/check.svg" alt=""/>OpenAI-compatible localhost endpoint</div>
            </div>""",
        ),
        # 08: n8n and HuggingFace,
        (
            "surf-cream",
            "point_up",
            '<span class="k-setup">n8n &amp;</span><span class="k-stamp hl">HUGGINGFACE,</span>',
            """
            <div class="m-grid3">
              <div class="ui-card m-box3 prop-3d"><img src="assets/logos/n8n.svg" alt=""/><b>n8n</b><span>Workflows</span></div>
              <div class="ui-card m-box3 prop-3d"><img src="assets/logos/huggingface.svg" alt=""/><b>HuggingFace</b><span>GGUF Hub</span></div>
              <div class="ui-card m-box3 prop-3d"><img src="assets/logos/ollama.svg" alt=""/><b>Ollama</b><span>Runtime</span></div>
            </div>""",
        ),
        # 09: in under sixty seconds.
        (
            "surf-coral",
            "celebrate",
            '<span class="k-setup">in under</span><span class="k-stamp hl">60 SECONDS.</span>',
            f"""
            <div class="ui-card tall-card center-card prop-3d" id="b9card">
              <div id="b9gauge">{b9_gauge}</div>
              <div class="sub-grid"><div><img class="ico-d" src="assets/icons/zap.svg" alt=""/>brew install ollama &amp;&amp; ollama run llama3.2</div></div>
            </div>""",
        ),
        # 10: Same speed, zero rate limits. (Halftone Wipe -> Cream + UNLIMITED stamp)
        (
            "surf-cream",
            "shocked",
            '<span class="k-setup">Zero</span><span class="k-stamp hl">RATE LIMITS.</span>',
            f"""
            <div class="ui-card tall-card center-card prop-3d" id="b10card" style="position:relative;">
              <div id="b10stamp" data-layout-allow-overlap>{b10_stamp}</div>
              <div class="big-stat"><img class="stat-ico" src="assets/icons/zap.svg" alt=""/><span>0ms Net</span></div>
              <div class="sub-grid"><div><img class="ico-d" src="assets/icons/check.svg" alt=""/>No 429 errors &middot; No token caps</div></div>
            </div>""",
        ),
        # 11: Full privacy on your machine. (Studio Dark + Cabinet + Confetti + VERIFIED)
        (
            "surf-dark",
            "celebrate",
            '<span class="k-setup">Full privacy</span><span class="k-stamp hl">ON MACHINE.</span>',
            f"""
            <div class="spotlight"></div>
            <div class="dark-card tall-card prop-3d" id="b11card" style="z-index:20;position:relative;">
              <div id="b11conf" data-layout-allow-overlap>{b11_confetti}</div>
              <div id="b11stamp" data-layout-allow-overlap>{b11_stamp}</div>
              <div class="d-hdr" style="z-index:2;"><img class="lg-ico prop-logo-light" src="assets/logos/apple.svg" alt=""/><span>Ready on Mac, Linux &amp; Windows</span></div>
              <div class="cab-row" style="z-index:2;">
                <div class="cab-box"><b>PRIVACY</b><span>100%</span></div>
                <div class="cab-box"><b>COST</b><span>$0</span></div>
                <div class="cab-box"><b>SETUP</b><span>60s</span></div>
              </div>
            </div>""",
        ),
        # 12: Comment LOCAL — I'll DM the setup.
        (
            "surf-dark",
            "celebrate",
            '<span class="k-setup">Comment</span><span class="k-stamp hl">&ldquo;LOCAL&rdquo;</span>',
            reel_shell.ios_dm_cta_html(
                msg="here&rsquo;s the Ollama local AI setup",
                link_title="Local AI + Ollama Kit",
                link_sub="github.com/PavanKesapure/viral-tech-reels-kit",
                keyword="LOCAL",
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
      .b1-tag { margin-left: auto; padding: 6px 14px; border-radius: 999px; background: #D9684B; color: #FFFDF8; font-size: 19px; font-weight: 800; }
      .b1-cmd { font-family: "Mono", monospace; font-size: 36px; font-weight: 800; color: #4ADE80; }
      .b1-meter { width: 100%; height: 18px; border-radius: 999px; background: rgba(255,255,255,0.12); overflow: hidden; }
      .b1-fill { width: 100%; height: 100%; background: linear-gradient(90deg, #D9684B, #FBBF24, #4ADE80); transform-origin: left center; }
      .b1-sub { display: flex; align-items: center; gap: 12px; font-size: 25px; color: #E4E4E7; font-weight: 600; }

      .tall-card { min-height: 360px; padding: 36px 42px; display: flex; flex-direction: column; justify-content: center; gap: 22px; }
      .center-card { align-items: center; text-align: center; }
      .row-top, .d-hdr { display: flex; align-items: center; gap: 14px; font-size: 30px; font-weight: 700; }
      .lg-ico { width: 42px; height: 42px; }
      .tag-blk { margin-left: auto; padding: 8px 18px; border-radius: 999px; background: #141414; color: #FFFDF8; font-size: 20px; font-weight: 800; }
      .tag-org { margin-left: auto; padding: 8px 18px; border-radius: 999px; background: #22C55E; color: #141414; font-size: 20px; font-weight: 800; }
      .big-stat { display: flex; align-items: center; gap: 20px; font-family: "Condensed", sans-serif; font-size: 88px; font-weight: 800; line-height: 1; }
      .stat-ico { width: 64px; height: 64px; filter: invert(53%) sepia(56%) saturate(1352%) hue-rotate(334deg) brightness(91%) contrast(91%); }
      .sub-grid { display: flex; gap: 16px; flex-wrap: wrap; justify-content: center; }
      .sub-grid div { display: inline-flex; align-items: center; gap: 10px; padding: 12px 22px; border-radius: 999px; background: #F4EFE4; font-size: 23px; font-weight: 700; }

      .cmp { display: flex; align-items: center; gap: 20px; padding: 24px 28px; border-radius: 22px; }
      .cmp.bad { background: #FEF2F2; border: 2px solid #FECACA; }
      .cmp.good { background: #ECFDF5; border: 2px solid #A7F3D0; }
      .cmp b { display: block; font-size: 30px; color: #141414; }
      .cmp span { font-size: 23px; color: #52525B; }

      .d-step { display: flex; align-items: center; gap: 16px; padding: 18px 22px; border-radius: 18px; background: rgba(255,255,255,0.07); font-size: 26px; font-weight: 600; }
      .d-step.light { background: #F4EFE4; color: #141414; }
      .term-l { font-family: "Mono", monospace; font-size: 24px; color: #E4E4E7; padding: 18px 22px; background: rgba(255,255,255,0.06); border-radius: 14px; }
      .term-light { font-family: "Mono", monospace; font-size: 24px; color: #141414; padding: 18px 22px; background: #F4EFE4; border-radius: 14px; }
      .term-ok { display: flex; align-items: center; gap: 12px; font-size: 26px; font-weight: 800; color: #4ADE80; }

      .b5-row { display: flex; align-items: center; gap: 22px; }
      .b7-flow { display: flex; align-items: center; justify-content: space-between; gap: 12px; }
      .node-box { flex: 1; background: rgba(255,255,255,0.08); border: 1.5px solid rgba(255,255,255,0.16); border-radius: 20px; padding: 22px 14px; display: flex; flex-direction: column; align-items: center; gap: 10px; }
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
{rig_js}
      tl.fromTo("#b1hero", {{ y: 48, rotationX: -12, scale: 0.88, opacity: 0.75 }}, {{ y: 0, rotationX: 0, scale: 1, opacity: 1, duration: 0.38, ease: "back.out(1.6)" }}, 0.02);
      tl.fromTo("#b1fill", {{ scaleX: 0.05 }}, {{ scaleX: 1, duration: 1.1, ease: "power2.inOut" }}, 0.04);
      tl.fromTo("#b1fold", {{ x: -45, rotation: -6 }}, {{ x: 0, rotation: 0, duration: 0.6, ease: "power2.out" }}, 0.06);
      tl.fromTo("#b1stamp", {{ scale: 1.6, opacity: 0 }}, {{ scale: 1, opacity: 1, duration: 0.24, ease: "back.out(2)" }}, 0.32);

      tl.fromTo("#b2card", {{ rotationY: -10, y: 26, opacity: 0.85 }}, {{ rotationY: 0, y: 0, opacity: 1, duration: 0.26, ease: "power3.out" }}, {s[1]});
      tl.fromTo("#b3card", {{ rotationX: 10, scale: 0.92, opacity: 0.85 }}, {{ rotationX: 0, scale: 1, opacity: 1, duration: 0.28, ease: "back.out(1.5)" }}, {s[2]});
      tl.fromTo("#b3fill", {{ scaleX: 0.08 }}, {{ scaleX: 1, duration: 0.95, ease: "power2.inOut" }}, {s[2] + 0.06});
      tl.fromTo("#b4card", {{ rotationY: 10, y: 24, opacity: 0.85 }}, {{ rotationY: 0, y: 0, opacity: 1, duration: 0.26, ease: "power3.out" }}, {s[3]});
      tl.fromTo("#b4stamp", {{ scale: 1.6, opacity: 0 }}, {{ scale: 1, opacity: 1, duration: 0.24, ease: "back.out(2)" }}, {s[3] + 0.16});
      tl.fromTo("#b5card", {{ y: 26, rotationX: -8, opacity: 0.85 }}, {{ y: 0, rotationX: 0, opacity: 1, duration: 0.26, ease: "power3.out" }}, {s[4]});
      tl.fromTo("#b5fold", {{ scale: 0.8, rotation: -8 }}, {{ scale: 1, rotation: 0, duration: 0.3, ease: "back.out(1.6)" }}, {s[4] + 0.08});
      tl.fromTo("#b6card", {{ y: 26, scale: 0.94, opacity: 0.85 }}, {{ y: 0, scale: 1, opacity: 1, duration: 0.26, ease: "back.out(1.5)" }}, {s[5]});
      tl.fromTo("#b6cursor", {{ x: 46, y: 40, opacity: 0 }}, {{ x: -16, y: -12, opacity: 1, duration: 0.42, ease: "power2.out" }}, {s[5] + 0.14});
      tl.fromTo("#b7card", {{ rotationX: 8, y: 24, opacity: 0.85 }}, {{ rotationX: 0, y: 0, opacity: 1, duration: 0.26, ease: "power3.out" }}, {s[6]});
      tl.fromTo(".m-box3", {{ rotationY: -16, y: 28, scale: 0.9, opacity: 0.8 }}, {{ rotationY: 0, y: 0, scale: 1, opacity: 1, duration: 0.24, stagger: 0.08, ease: "back.out(1.5)" }}, {s[7]});
      tl.fromTo("#b9card", {{ y: 24, scale: 0.92, opacity: 0.85 }}, {{ y: 0, scale: 1, opacity: 1, duration: 0.24 }}, {s[8]});
      tl.fromTo("#b9gauge", {{ scale: 0.78, opacity: 0 }}, {{ scale: 1, opacity: 1, duration: 0.28, ease: "back.out(1.6)" }}, {s[8] + 0.08});
      tl.fromTo("#b10card", {{ rotationY: -8, scale: 0.93, opacity: 0.85 }}, {{ rotationY: 0, scale: 1, opacity: 1, duration: 0.24 }}, {s[9]});
      tl.fromTo("#b10stamp", {{ scale: 1.6, opacity: 0 }}, {{ scale: 1, opacity: 1, duration: 0.24, ease: "back.out(2)" }}, {s[9] + 0.14});
      tl.fromTo("#b11card", {{ rotationX: 8, scale: 0.94, opacity: 0.85 }}, {{ rotationX: 0, scale: 1, opacity: 1, duration: 0.24 }}, {s[10]});
      tl.fromTo(".cab-box", {{ y: 18, scale: 0.88 }}, {{ y: 0, scale: 1, duration: 0.24, stagger: 0.07, ease: "back.out(1.6)" }}, {s[10] + 0.06});
      tl.fromTo("#b11conf", {{ scale: 0.4, opacity: 0 }}, {{ scale: 1.1, opacity: 1, duration: 0.34, ease: "back.out(1.6)" }}, {s[10] + 0.08});
      tl.fromTo("#b11stamp", {{ scale: 1.6, opacity: 0 }}, {{ scale: 1, opacity: 1, duration: 0.24, ease: "back.out(2)" }}, {s[10] + 0.16});
      tl.fromTo("#b15phone", {{ y: 38, scale: 0.93, opacity: 0.85 }}, {{ y: 0, scale: 1, opacity: 1, duration: 0.28, ease: "back.out(1.5)" }}, {s[11]});
      tl.fromTo("#b15cta", {{ scale: 0.88, opacity: 0.85 }}, {{ scale: 1, opacity: 1, duration: 0.22, ease: "back.out(2)" }}, {s[11] + 0.14});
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
