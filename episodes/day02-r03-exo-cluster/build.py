#!/usr/bin/env python3
"""Day 2 Reel 3 (R06): Exo (exo-explore/exo) — 16-beat high-motion reel."""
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
        # 01: Turn old laptops & phones
        (
            "surf-coral",
            "point_up",
            'Turn old <span class="hl">laptops &amp; phones</span>',
            """
            <div class="b1-stage">
              <div class="b1-ring" id="b1ring"></div>
              <div class="b1-hero" id="b1hero">
                <div class="b1-top"><img class="ico-w" src="assets/icons/cpu.svg" alt=""/><span>exo-explore / <b>exo</b></span><span class="b1-tag">CLUSTER</span></div>
                <div class="b1-cmd">$ exo --models-dir ~/llms</div>
                <div class="b1-meter"><div class="b1-fill" id="b1fill"></div></div>
                <div class="b1-sub"><img class="ico-g" src="assets/icons/zap.svg" alt=""/><span>3 devices linked &middot; 64 GB unified RAM</span></div>
              </div>
              <div class="chip cl" id="b1c1" data-layout-allow-overlap><img src="assets/icons/laptop.svg" alt=""/>MacBook</div>
              <div class="chip cr" id="b1c2" data-layout-allow-overlap><img src="assets/icons/smartphone.svg" alt=""/>Phone</div>
            </div>""",
        ),
        # 02: into one AI cluster.
        (
            "surf-dark",
            "shocked",
            'into <span class="hl">one AI cluster.</span>',
            """
            <div class="m-grid3">
              <div class="dark-card m-box3"><img class="ico-o" src="assets/icons/laptop.svg" alt=""/><b>MacBook</b><span>24 GB</span></div>
              <div class="dark-card m-box3"><img class="ico-g" src="assets/logos/linux.svg" alt=""/><b>Linux PC</b><span>32 GB</span></div>
              <div class="dark-card m-box3"><img class="ico-w" src="assets/icons/smartphone.svg" alt=""/><b>Phone</b><span>8 GB</span></div>
            </div>""",
        ),
        # 03: Meet Exo.
        (
            "surf-cream",
            "shocked",
            'Meet <span class="hl">Exo.</span>',
            """
            <div class="ui-card tall-card" id="b3card">
              <div class="row-top"><img class="lg-ico" src="assets/logos/github_light.svg" alt=""/><span>exo-explore / <b>exo</b></span><span class="tag-blk">GPL-3.0</span></div>
              <div class="big-stat"><img class="stat-ico" src="assets/icons/star.svg" alt=""/><span>27,000+ Stars</span></div>
              <div class="sub-grid"><div><img class="ico-d" src="assets/icons/globe.svg" alt=""/>Home AI Supercomputer</div></div>
            </div>""",
        ),
        # 04: Links Mac, Linux & phones
        (
            "surf-dark",
            "explain",
            'Links <span class="hl">Mac, Linux</span> &amp; phones',
            """
            <div class="dark-card tall-card" id="b4card">
              <div class="d-hdr"><img class="ico-o" src="assets/icons/layers.svg" alt=""/><span>Heterogeneous Mesh</span></div>
              <div class="d-step"><img class="ico-g" src="assets/icons/check.svg" alt=""/>Apple Silicon MLX + Tinygrad + PyTorch</div>
              <div class="d-step"><img class="ico-g" src="assets/icons/check.svg" alt=""/>Mix macOS, Ubuntu, and iOS nodes</div>
            </div>""",
        ),
        # 05: over home Wi-Fi
        (
            "surf-cream",
            "point_up",
            'over <span class="hl">home Wi-Fi</span>',
            """
            <div class="ui-card tall-card center-card" id="b5card">
              <div class="big-stat"><img class="stat-ico" src="assets/icons/globe.svg" alt=""/><span>Local LAN</span></div>
              <div class="sub-grid"><div><img class="ico-d" src="assets/icons/zap.svg" alt=""/>Zero cloud upload &middot; Zero cables</div></div>
            </div>""",
        ),
        # 06: into one memory pool.
        (
            "surf-coral",
            "celebrate",
            'into <span class="hl">one memory pool.</span>',
            """
            <div class="ui-card tall-card" id="b6card">
              <div class="row-top"><img class="lg-ico" src="assets/icons/cpu.svg" alt=""/><span>Unified VRAM / RAM</span></div>
              <div class="bar-row light"><span>Combined</span><div class="bar-trk light"><div class="bar-f grn" id="b6bar" style="width:94%">64 GB Pool</div></div></div>
              <div class="d-step light"><img class="ico-g" src="assets/icons/circle-check.svg" alt=""/>Fits models too big for any single device</div>
            </div>""",
        ),
        # 07: Skip $10,000 GPUs.
        (
            "surf-dark",
            "shocked",
            'Skip <span class="hl">$10,000 GPUs.</span>',
            """
            <div class="dark-card tall-card center-card" id="b7card">
              <div class="big-stat"><img class="stat-ico" src="assets/icons/flame.svg" alt=""/><span>$0 Hardware</span></div>
              <div class="d-step"><img class="ico-g" src="assets/icons/check.svg" alt=""/>Reuse hardware you already own</div>
            </div>""",
        ),
        # 08: Exo auto-shards
        (
            "surf-cream",
            "explain",
            'Exo <span class="hl">auto-shards</span>',
            """
            <div class="ui-card tall-card" id="b8card">
              <div class="row-top"><img class="lg-ico" src="assets/icons/sliders-horizontal.svg" alt=""/><span>Ring Memory Partitioning</span></div>
              <div class="d-step light"><img class="ico-d" src="assets/icons/layers.svg" alt=""/>Splits transformer layers by device RAM</div>
              <div class="d-step light"><img class="ico-d" src="assets/icons/zap.svg" alt=""/>Balances compute automatically</div>
            </div>""",
        ),
        # 09: 70B+ models
        (
            "surf-dark",
            "point_up",
            '<span class="hl">70B+</span> models',
            """
            <div class="dark-card tall-card center-card" id="b9card">
              <div class="big-stat"><img class="stat-ico" src="assets/icons/sparkles.svg" alt=""/><span>Llama 70B</span></div>
              <div class="d-step"><img class="ico-g" src="assets/icons/circle-check.svg" alt=""/>Run DeepSeek &amp; Qwen 72B at home</div>
            </div>""",
        ),
        # 10: across every device.
        (
            "surf-coral",
            "explain",
            'across <span class="hl">every device.</span>',
            """
            <div class="ui-card tall-card" id="b10card">
              <div class="row-top"><img class="lg-ico" src="assets/icons/share-2.svg" alt=""/><span>Live Layer Split</span></div>
              <div class="d-step light"><img class="ico-g" src="assets/icons/laptop.svg" alt=""/>Layers 0&ndash;39 &rarr; MacBook + Linux</div>
              <div class="d-step light"><img class="ico-g" src="assets/icons/smartphone.svg" alt=""/>Layers 40&ndash;79 &rarr; Secondary nodes</div>
            </div>""",
        ),
        # 11: Zero master node.
        (
            "surf-dark",
            "thinking",
            'Zero <span class="hl">master node.</span>',
            """
            <div class="dark-card tall-card" id="b11card">
              <div class="d-hdr"><img class="ico-o" src="assets/icons/shield-check.svg" alt=""/><span>True Peer-to-Peer</span></div>
              <div class="d-step"><img class="ico-g" src="assets/icons/check.svg" alt=""/>No central coordinator required</div>
              <div class="d-step"><img class="ico-g" src="assets/icons/check.svg" alt=""/>Drop a device in or out anytime</div>
            </div>""",
        ),
        # 12: Auto peer discovery.
        (
            "surf-cream",
            "point_up",
            'Auto <span class="hl">peer discovery.</span>',
            """
            <div class="ui-card tall-card" id="b12card">
              <div class="row-top"><img class="lg-ico" src="assets/icons/search.svg" alt=""/><span>Zero Config Networking</span></div>
              <div class="d-step light"><img class="ico-g" src="assets/icons/circle-check.svg" alt=""/>Finds neighbors on LAN automatically</div>
              <div class="d-step light"><img class="ico-g" src="assets/icons/zap.svg" alt=""/>No manual IP tables or SSH tunnels</div>
            </div>""",
        ),
        # 13: Local OpenAI API.
        (
            "surf-dark",
            "explain",
            'Local <span class="hl">OpenAI API.</span>',
            """
            <div class="dark-card tall-card" id="b13card">
              <div class="d-hdr"><img class="lg-ico" src="assets/logos/openai_dark.svg" alt=""/><span>Drop-in Endpoint</span></div>
              <div class="term-l">http://localhost:52415/v1/chat/completions</div>
              <div class="term-ok"><img class="ico-g" src="assets/icons/check.svg" alt=""/>Includes built-in ChatGPT-style Web UI</div>
            </div>""",
        ),
        # 14: One command to launch.
        (
            "surf-coral",
            "point_up",
            'One <span class="hl">command</span> to launch.',
            """
            <div class="dark-card tall-card" id="b14card">
              <div class="d-hdr"><img class="ico-g" src="assets/icons/terminal.svg" alt=""/><span>Quickstart</span></div>
              <div class="term-l">$ git clone exo-explore/exo && exo</div>
              <div class="term-ok"><img class="ico-g" src="assets/icons/rocket.svg" alt=""/>Cluster online in seconds</div>
            </div>""",
        ),
        # 15: Free. Open source.
        (
            "surf-cream",
            "celebrate",
            'Free. <span class="hl">Open source.</span>',
            """
            <div class="ui-card tall-card center-card" id="b15card">
              <img class="gh-big" src="assets/logos/github_light.svg" alt=""/>
              <div class="gh-name">exo-explore / exo</div>
              <div class="sub-grid">
                <div><img class="ico-d" src="assets/icons/star.svg" alt=""/>27K+ Stars</div>
                <div><img class="ico-d" src="assets/icons/shield-check.svg" alt=""/>Open Source</div>
              </div>
            </div>""",
        ),
        # 16: Comment EXO — I'll DM the repo.
        (
            "surf-dark",
            "celebrate",
            'Comment <span class="hl">&ldquo;EXO&rdquo;</span>',
            reel_shell.ios_dm_cta_html(
                msg="here&rsquo;s the Exo GitHub link",
                link_title="exo-explore / exo",
                link_sub="github.com/exo-explore/exo &middot; Home AI cluster",
                keyword="EXO",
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
      .b1-cmd { font-family: "Mono", monospace; font-size: 36px; font-weight: 700; color: #4ADE80; }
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
      .term-l { font-family: "Mono", monospace; font-size: 26px; color: #E4E4E7; padding: 18px 22px; background: rgba(255,255,255,0.06); border-radius: 14px; word-break: break-all; }
      .term-ok { display: flex; align-items: center; gap: 12px; font-size: 27px; font-weight: 800; color: #4ADE80; }

      .bar-row { display: flex; align-items: center; gap: 18px; font-size: 26px; font-weight: 700; }
      .bar-row > span { width: 150px; flex: none; }
      .bar-trk.light { flex: 1; height: 48px; border-radius: 14px; background: #F4EFE4; overflow: hidden; padding: 4px; }
      .bar-f.grn { height: 100%; border-radius: 10px; background: #22C55E; display: flex; align-items: center; justify-content: flex-end; padding-right: 16px; font-weight: 800; color: #FFFDF8; }

      .m-grid3 { width: 888px; display: grid; grid-template-columns: repeat(3, 1fr); gap: 18px; }
      .m-box3 { width: auto; min-height: 330px; padding: 34px 18px; display: flex; flex-direction: column; align-items: center; justify-content: center; gap: 14px; text-align: center; }
      .m-box3 img { width: 58px; height: 58px; }
      .m-box3 b { font-size: 30px; }
      .m-box3 span { font-size: 23px; color: #A1A1AA; font-weight: 600; }
      .gh-big { width: 78px; height: 78px; }
      .gh-name { font-size: 48px; font-weight: 800; }
    """

    custom_js = f"""
      tl.fromTo("#b1hero", {{ y: 55, scale: 0.85, opacity: 0.7 }}, {{ y: 0, scale: 1, opacity: 1, duration: 0.44, ease: "back.out(1.6)" }}, 0.02);
      tl.fromTo("#b1fill", {{ scaleX: 0.05 }}, {{ scaleX: 1, duration: 1.4, ease: "power2.inOut" }}, 0.04);
      tl.fromTo("#b1ring", {{ scale: 0.65, rotation: 0 }}, {{ scale: 1.18, rotation: 180, duration: 1.45, ease: "power1.inOut" }}, 0.02);
      tl.fromTo("#b1c1", {{ x: -60, y: 20 }}, {{ x: 0, y: -12, duration: 0.9, ease: "sine.inOut" }}, 0.1);
      tl.fromTo("#b1c2", {{ x: 60, y: -20 }}, {{ x: 0, y: 12, duration: 0.9, ease: "sine.inOut" }}, 0.2);

      tl.fromTo(".m-box3", {{ y: 24, scale: 0.94, opacity: 0.85 }}, {{ y: 0, scale: 1, opacity: 1, duration: 0.22, stagger: 0.08 }}, {s[1]});
      tl.fromTo("#b3card", {{ y: 24, opacity: 0.85 }}, {{ y: 0, opacity: 1, duration: 0.22 }}, {s[2]});
      tl.fromTo("#b4card", {{ y: 24, opacity: 0.85 }}, {{ y: 0, opacity: 1, duration: 0.22 }}, {s[3]});
      tl.fromTo("#b5card", {{ y: 24, opacity: 0.85 }}, {{ y: 0, opacity: 1, duration: 0.22 }}, {s[4]});
      tl.fromTo("#b6card", {{ y: 24, opacity: 0.85 }}, {{ y: 0, opacity: 1, duration: 0.22 }}, {s[5]});
      tl.fromTo("#b6bar", {{ scaleX: 0.2, transformOrigin: "left center" }}, {{ scaleX: 1, duration: 0.45 }}, {s[5] + 0.1});
      tl.fromTo("#b7card", {{ y: 24, opacity: 0.85 }}, {{ y: 0, opacity: 1, duration: 0.22 }}, {s[6]});
      tl.fromTo("#b8card", {{ y: 24, opacity: 0.85 }}, {{ y: 0, opacity: 1, duration: 0.22 }}, {s[7]});
      tl.fromTo("#b9card", {{ y: 24, opacity: 0.85 }}, {{ y: 0, opacity: 1, duration: 0.22 }}, {s[8]});
      tl.fromTo("#b10card", {{ y: 24, opacity: 0.85 }}, {{ y: 0, opacity: 1, duration: 0.22 }}, {s[9]});
      tl.fromTo("#b11card", {{ y: 24, opacity: 0.85 }}, {{ y: 0, opacity: 1, duration: 0.22 }}, {s[10]});
      tl.fromTo("#b12card", {{ y: 24, opacity: 0.85 }}, {{ y: 0, opacity: 1, duration: 0.22 }}, {s[11]});
      tl.fromTo("#b13card", {{ y: 24, opacity: 0.85 }}, {{ y: 0, opacity: 1, duration: 0.22 }}, {s[12]});
      tl.fromTo("#b14card", {{ y: 24, opacity: 0.85 }}, {{ y: 0, opacity: 1, duration: 0.22 }}, {s[13]});
      tl.fromTo("#b15card", {{ y: 24, scale: 0.94, opacity: 0.85 }}, {{ y: 0, scale: 1, opacity: 1, duration: 0.22 }}, {s[14]});
      tl.fromTo("#b15phone", {{ y: 38, scale: 0.93, opacity: 0.85 }}, {{ y: 0, scale: 1, opacity: 1, duration: 0.28, ease: "back.out(1.5)" }}, {s[15]});
      tl.fromTo("#b15cta", {{ scale: 0.88, opacity: 0.85 }}, {{ scale: 1, opacity: 1, duration: 0.22, ease: "back.out(2)" }}, {s[15] + 0.14});
    """

    sfx_events = [
        ("sfx1", "assets/sfx/whoosh-fast-soft.wav", 0.03, 0.32),
        ("sfx2", "assets/sfx/pop-small-in.wav", s[1], 0.28),
        ("sfx3", "assets/sfx/impact-deep-firm.wav", s[2], 0.30),
        ("sfx4", "assets/sfx/click-button-firm.wav", s[3], 0.28),
        ("sfx5", "assets/sfx/swish-soft.wav", s[4], 0.28),
        ("sfx6", "assets/sfx/pop-medium-in.wav", s[5], 0.30),
        ("sfx7", "assets/sfx/impact-deep-firm.wav", s[6], 0.30),
        ("sfx8", "assets/sfx/click-button-soft.wav", s[7], 0.28),
        ("sfx9", "assets/sfx/pop-medium-in.wav", s[8], 0.28),
        ("sfx10", "assets/sfx/swish-medium.wav", s[9], 0.28),
        ("sfx11", "assets/sfx/notification-alert-soft.wav", s[10], 0.28),
        ("sfx12", "assets/sfx/pop-small-in.wav", s[11], 0.28),
        ("sfx13", "assets/sfx/keyboard-return-firm.wav", s[12], 0.28),
        ("sfx14", "assets/sfx/keyboard-letter-soft.wav", s[13], 0.28),
        ("sfx15", "assets/sfx/riser-1s-soft.wav", s[14], 0.26),
        ("sfx16", "assets/sfx/notification-attention-soft.wav", s[15], 0.34),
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
