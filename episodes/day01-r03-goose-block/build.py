#!/usr/bin/env python3
"""Day 1 Reel 3: Goose (block/goose) — 15-beat high-motion reel."""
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
        # 01: Block open-sourced their AI agent.
        (
            "surf-coral",
            "point_up",
            'Block open-sourced their <span class="hl">AI agent.</span>',
            """
            <div class="b1-stage">
              <div class="b1-ring" id="b1ring"></div>
              <div class="b1-hero" id="b1hero">
                <div class="b1-top"><img class="ico-w" src="assets/icons/terminal.svg" alt=""/><span>block / <b>goose</b></span><span class="b1-tag">APACHE-2.0</span></div>
                <div class="b1-cmd" id="b1cmd">$ goose session start</div>
                <div class="b1-meter"><div class="b1-fill" id="b1fill"></div></div>
                <div class="b1-sub"><img class="ico-g" src="assets/icons/sparkles.svg" alt=""/><span>Local-first extensible agent</span></div>
              </div>
              <div class="chip cl" id="b1c1" data-layout-allow-overlap><img src="assets/logos/github_light.svg" alt=""/>25K+ ★</div>
              <div class="chip cr" id="b1c2" data-layout-allow-overlap><img src="assets/logos/claude-ai-icon.svg" alt=""/>MCP Ready</div>
            </div>""",
        ),
        # 02: Meet Goose.
        (
            "surf-coral",
            "shocked",
            'Meet <span class="hl">Goose.</span>',
            """
            <div class="ui-card tall-card" id="b2card">
              <div class="row-top"><img class="lg-ico" src="assets/logos/github_light.svg" alt=""/><span>block / <b>goose</b></span><span class="tag-blk">BY BLOCK</span></div>
              <div class="big-stat"><img class="stat-ico" src="assets/icons/rocket.svg" alt=""/><span>On-Device AI</span></div>
              <div class="sub-grid">
                <div><img class="ico-d" src="assets/icons/terminal.svg" alt=""/>CLI + Desktop</div>
                <div><img class="ico-d" src="assets/icons/layers.svg" alt=""/>MCP Native</div>
              </div>
            </div>""",
        ),
        # 03: Runs in your terminal,
        (
            "surf-dark",
            "explain",
            'Runs in your <span class="hl">terminal,</span>',
            """
            <div class="dark-card tall-card" id="b3card">
              <div class="d-hdr"><img class="ico-g" src="assets/icons/terminal.svg" alt=""/><span>goose &gt; interactive shell</span></div>
              <div class="term-l">&gt; Migrate Flask API to FastAPI + pytest</div>
              <div class="term-ok"><img class="ico-g" src="assets/icons/zap.svg" alt=""/>Scanning 19 files &amp; dependencies...</div>
            </div>""",
        ),
        # 04: connects to MCP tools,
        (
            "surf-cream",
            "point_up",
            'connects to <span class="hl">MCP tools,</span>',
            """
            <div class="ui-card tall-card" id="b4card">
              <div class="row-top"><img class="lg-ico" src="assets/icons/sliders-horizontal.svg" alt=""/><span>MCP Extension Hub</span></div>
              <div class="d-step light"><img class="ico-g" src="assets/icons/check.svg" alt=""/>Developer Tools (Read / Write / Shell)</div>
              <div class="d-step light"><img class="ico-g" src="assets/icons/check.svg" alt=""/>GitHub + Jira + Slack Connectors</div>
            </div>""",
        ),
        # 05: writes real code,
        (
            "surf-dark",
            "explain",
            'writes <span class="hl">real code,</span>',
            """
            <div class="dark-card tall-card" id="b5card">
              <div class="d-hdr"><img class="ico-o" src="assets/icons/file-code.svg" alt=""/><span>app/main.py</span></div>
              <div class="diff-row"><img class="ico-g" src="assets/icons/circle-check.svg" alt=""/><span>+ app = FastAPI(title="Billing")</span></div>
              <div class="diff-row"><img class="ico-g" src="assets/icons/circle-check.svg" alt=""/><span>+ async def health() -&gt; dict:</span></div>
            </div>""",
        ),
        # 06: and runs full workflows.
        (
            "surf-cream",
            "celebrate",
            'and runs <span class="hl">full workflows.</span>',
            """
            <div class="ui-card tall-card" id="b6card">
              <div class="row-top"><img class="lg-ico" src="assets/icons/refresh-cw.svg" alt=""/><span>Autonomous Loop</span></div>
              <div class="d-step light"><img class="ico-g" src="assets/icons/check.svg" alt=""/>1. Edit code &rarr; 2. Run pytest &rarr; 3. Commit</div>
              <div class="d-step light"><img class="ico-g" src="assets/icons/shield-check.svg" alt=""/>Zero manual copy-paste</div>
            </div>""",
        ),
        # 07: Zero cloud lock-in.
        (
            "surf-coral",
            "shocked",
            'Zero <span class="hl">cloud lock-in.</span>',
            """
            <div class="ui-card tall-card" id="b7card">
              <div class="cmp bad"><img class="ico-r" src="assets/icons/lock.svg" alt=""/><div><b>Closed Assistants</b><span>Locked to one vendor &amp; pricing tier</span></div></div>
              <div class="cmp good"><img class="ico-g" src="assets/icons/sparkles.svg" alt=""/><div><b>Goose Open Agent</b><span>Swap any model provider in 1 config</span></div></div>
            </div>""",
        ),
        # 08: Use Claude, OpenAI,
        (
            "surf-dark",
            "point_up",
            'Use <span class="hl">Claude, OpenAI,</span>',
            """
            <div class="m-grid2">
              <div class="dark-card m-box2"><img src="assets/logos/claude-ai-icon.svg" alt=""/><b>Claude 3.7</b><span>Best tool use</span></div>
              <div class="dark-card m-box2"><img src="assets/logos/openai_dark.svg" alt=""/><b>OpenAI o3</b><span>Deep reasoning</span></div>
            </div>""",
        ),
        # 09: or local Ollama offline.
        (
            "surf-cream",
            "thinking",
            'or <span class="hl">local Ollama</span> offline.',
            """
            <div class="ui-card tall-card" id="b9card">
              <div class="row-top"><img class="lg-ico" src="assets/icons/cpu.svg" alt=""/><span>100% Offline Mode</span></div>
              <div class="d-step light"><img class="ico-g" src="assets/icons/lock.svg" alt=""/>Your code never leaves your laptop</div>
              <div class="d-step light"><img class="ico-g" src="assets/icons/zap.svg" alt=""/>$0 API cost with Qwen / Llama</div>
            </div>""",
        ),
        # 10: Plug in GitHub,
        (
            "surf-dark",
            "explain",
            'Plug in <span class="hl">GitHub,</span>',
            """
            <div class="dark-card tall-card" id="b10card">
              <div class="d-hdr"><img class="lg-ico" src="assets/logos/github_dark.svg" alt=""/><span>GitHub Extension</span></div>
              <div class="diff-row"><img class="ico-g" src="assets/icons/git-pull-request.svg" alt=""/><span>Auto-open PRs &amp; review diffs</span></div>
              <div class="diff-row"><img class="ico-g" src="assets/icons/git-merge.svg" alt=""/><span>Triage issues &amp; CI failures</span></div>
            </div>""",
        ),
        # 11: Docker, and Postgres
        (
            "surf-cream",
            "point_up",
            '<span class="hl">Docker,</span> and Postgres',
            """
            <div class="m-grid2">
              <div class="ui-card m-box2 light"><img src="assets/logos/docker.svg" alt=""/><b>Docker</b><span>Spin containers</span></div>
              <div class="ui-card m-box2 light"><img src="assets/icons/database.svg" alt=""/><b>Postgres</b><span>Query &amp; migrate</span></div>
            </div>""",
        ),
        # 12: in seconds.
        (
            "surf-coral",
            "shocked",
            'in <span class="hl">seconds.</span>',
            """
            <div class="ui-card tall-card center-card" id="b12card">
              <div class="big-stat"><img class="stat-ico" src="assets/icons/clock.svg" alt=""/><span>&lt; 15 sec</span></div>
              <div class="sub-grid"><div><img class="ico-d" src="assets/icons/sliders-horizontal.svg" alt=""/>goose configure</div></div>
            </div>""",
        ),
        # 13: One curl install.
        (
            "surf-dark",
            "explain",
            'One <span class="hl">curl install.</span>',
            """
            <div class="dark-card tall-card" id="b13card">
              <div class="d-hdr"><img class="ico-g" src="assets/icons/terminal.svg" alt=""/><span>Quickstart</span></div>
              <div class="term-l">$ curl -fsSL https://block.github.io/goose/install.sh | bash</div>
              <div class="term-ok"><img class="ico-g" src="assets/icons/circle-check.svg" alt=""/>CLI + Desktop GUI ready</div>
            </div>""",
        ),
        # 14: Free. Open source.
        (
            "surf-cream",
            "celebrate",
            'Free. <span class="hl">Open source.</span>',
            """
            <div class="ui-card tall-card center-card" id="b14card">
              <img class="gh-big" src="assets/logos/github_light.svg" alt=""/>
              <div class="gh-name">block / goose</div>
              <div class="sub-grid">
                <div><img class="ico-d" src="assets/icons/star.svg" alt=""/>25K+ Stars</div>
                <div><img class="ico-d" src="assets/icons/shield-check.svg" alt=""/>Apache-2.0</div>
              </div>
            </div>""",
        ),
        # 15: Comment GOOSE — I'll DM you the repo.
        (
            "surf-dark",
            "celebrate",
            'Comment <span class="hl">&ldquo;GOOSE&rdquo;</span>',
            reel_shell.ios_dm_cta_html(
                msg="here&rsquo;s the Goose GitHub link",
                link_title="block / goose",
                link_sub="github.com/block/goose &middot; Open-source local AI agent",
                keyword="GOOSE",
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
      .b1-cmd { font-family: "Mono", monospace; font-size: 38px; font-weight: 700; color: #4ADE80; }
      .b1-meter { width: 100%; height: 18px; border-radius: 999px; background: rgba(255,255,255,0.12); overflow: hidden; }
      .b1-fill { width: 100%; height: 100%; background: linear-gradient(90deg, #D9684B, #FBBF24, #4ADE80); transform-origin: left center; }
      .b1-sub { display: flex; align-items: center; gap: 12px; font-size: 25px; color: #E4E4E7; font-weight: 600; }
      .chip { position: absolute; display: flex; align-items: center; gap: 10px; padding: 12px 24px; border-radius: 999px; background: #FFFDF8; color: #141414; font-size: 25px; font-weight: 800; box-shadow: 0 14px 30px rgba(0,0,0,0.22); z-index: 3; }
      .chip img { width: 28px; height: 28px; }
      .cl { top: 14px; left: 24px; }
      .cr { bottom: 14px; right: 24px; }

      .tall-card { min-height: 380px; padding: 38px 42px; display: flex; flex-direction: column; justify-content: center; gap: 22px; }
      .center-card { align-items: center; text-align: center; }
      .row-top { display: flex; align-items: center; gap: 14px; font-size: 32px; }
      .lg-ico { width: 42px; height: 42px; }
      .tag-blk { margin-left: auto; padding: 8px 18px; border-radius: 999px; background: #141414; color: #FFFDF8; font-size: 20px; font-weight: 800; }
      .big-stat { display: flex; align-items: center; gap: 20px; font-family: "Condensed", sans-serif; font-size: 92px; font-weight: 800; line-height: 1; }
      .stat-ico { width: 64px; height: 64px; filter: invert(53%) sepia(56%) saturate(1352%) hue-rotate(334deg) brightness(91%) contrast(91%); }
      .sub-grid { display: flex; gap: 16px; flex-wrap: wrap; justify-content: center; }
      .sub-grid div { display: inline-flex; align-items: center; gap: 10px; padding: 12px 22px; border-radius: 999px; background: #F4EFE4; font-size: 25px; font-weight: 700; }

      .cmp { display: flex; align-items: center; gap: 20px; padding: 26px 28px; border-radius: 22px; }
      .cmp.bad { background: #FEF2F2; border: 2px solid #FECACA; }
      .cmp.good { background: #ECFDF5; border: 2px solid #A7F3D0; }
      .cmp b { display: block; font-size: 32px; color: #141414; }
      .cmp span { font-size: 24px; color: #52525B; }

      .d-hdr { display: flex; align-items: center; gap: 14px; font-size: 28px; font-weight: 700; color: #E4E4E7; }
      .d-step { display: flex; align-items: center; gap: 16px; padding: 20px 24px; border-radius: 18px; background: rgba(255,255,255,0.07); font-size: 27px; font-weight: 600; }
      .d-step.light { background: #F4EFE4; color: #141414; }
      .diff-row { display: flex; align-items: center; gap: 14px; padding: 20px 24px; border-radius: 18px; background: rgba(255,255,255,0.07); font-family: "Mono", monospace; font-size: 26px; color: #4ADE80; }
      .term-l { font-family: "Mono", monospace; font-size: 27px; color: #E4E4E7; padding: 16px 20px; background: rgba(255,255,255,0.06); border-radius: 14px; word-break: break-all; }
      .term-ok { display: flex; align-items: center; gap: 12px; font-size: 28px; font-weight: 800; color: #4ADE80; }

      .m-grid2 { width: 888px; display: grid; grid-template-columns: repeat(2, 1fr); gap: 22px; }
      .m-box2 { width: auto; min-height: 360px; padding: 40px 28px; display: flex; flex-direction: column; align-items: center; justify-content: center; gap: 16px; text-align: center; }
      .m-box2 img { width: 76px; height: 76px; }
      .m-box2 b { font-size: 38px; }
      .m-box2 span { font-size: 26px; opacity: 0.78; font-weight: 600; }
      .gh-big { width: 78px; height: 78px; }
      .gh-name { font-size: 48px; font-weight: 800; }
    """

    custom_js = f"""
      tl.fromTo("#b1hero", {{ y: 50, scale: 0.86, opacity: 0.7 }}, {{ y: 0, scale: 1, opacity: 1, duration: 0.42, ease: "back.out(1.6)" }}, 0.02);
      tl.fromTo("#b1fill", {{ scaleX: 0.05 }}, {{ scaleX: 1, duration: 1.4, ease: "power2.inOut" }}, 0.04);
      tl.fromTo("#b1ring", {{ scale: 0.7, rotation: 0 }}, {{ scale: 1.15, rotation: 180, duration: 1.45, ease: "power1.inOut" }}, 0.02);
      tl.fromTo("#b1c1", {{ x: -60, y: 20 }}, {{ x: 0, y: -12, duration: 0.9, ease: "sine.inOut" }}, 0.1);
      tl.fromTo("#b1c2", {{ x: 60, y: -20 }}, {{ x: 0, y: 12, duration: 0.9, ease: "sine.inOut" }}, 0.2);

      tl.fromTo("#b2card", {{ y: 24, scale: 0.94, opacity: 0.85 }}, {{ y: 0, scale: 1, opacity: 1, duration: 0.22 }}, {s[1]});
      tl.fromTo("#b3card", {{ y: 24, opacity: 0.85 }}, {{ y: 0, opacity: 1, duration: 0.22 }}, {s[2]});
      tl.fromTo("#b4card", {{ y: 24, opacity: 0.85 }}, {{ y: 0, opacity: 1, duration: 0.22 }}, {s[3]});
      tl.fromTo("#b5card", {{ y: 24, opacity: 0.85 }}, {{ y: 0, opacity: 1, duration: 0.22 }}, {s[4]});
      tl.fromTo("#b6card", {{ y: 24, opacity: 0.85 }}, {{ y: 0, opacity: 1, duration: 0.22 }}, {s[5]});
      tl.fromTo("#b7card", {{ y: 24, opacity: 0.85 }}, {{ y: 0, opacity: 1, duration: 0.22 }}, {s[6]});
      tl.fromTo(".m-box2", {{ y: 24, scale: 0.94, opacity: 0.85 }}, {{ y: 0, scale: 1, opacity: 1, duration: 0.24, stagger: 0.08 }}, {s[7]});
      tl.fromTo("#b9card", {{ y: 24, opacity: 0.85 }}, {{ y: 0, opacity: 1, duration: 0.22 }}, {s[8]});
      tl.fromTo("#b10card", {{ y: 24, opacity: 0.85 }}, {{ y: 0, opacity: 1, duration: 0.22 }}, {s[9]});
      tl.fromTo("#b12card", {{ y: 24, scale: 0.94, opacity: 0.85 }}, {{ y: 0, scale: 1, opacity: 1, duration: 0.22 }}, {s[11]});
      tl.fromTo("#b13card", {{ y: 24, opacity: 0.85 }}, {{ y: 0, opacity: 1, duration: 0.22 }}, {s[12]});
      tl.fromTo("#b14card", {{ y: 24, scale: 0.94, opacity: 0.85 }}, {{ y: 0, scale: 1, opacity: 1, duration: 0.22 }}, {s[13]});
      tl.fromTo("#b15phone", {{ y: 38, scale: 0.93, opacity: 0.85 }}, {{ y: 0, scale: 1, opacity: 1, duration: 0.28, ease: "back.out(1.5)" }}, {s[14]});
      tl.fromTo("#b15cta", {{ scale: 0.88, opacity: 0.85 }}, {{ scale: 1, opacity: 1, duration: 0.22, ease: "back.out(2)" }}, {s[14] + 0.14});
    """

    sfx_events = [
        ("sfx1", "assets/sfx/whoosh-fast-soft.wav", 0.03, 0.32),
        ("sfx2", "assets/sfx/pop-medium-in.wav", s[1], 0.32),
        ("sfx3", "assets/sfx/click-button-firm.wav", s[2], 0.28),
        ("sfx4", "assets/sfx/pop-small-in.wav", s[3], 0.28),
        ("sfx5", "assets/sfx/keyboard-return-firm.wav", s[4], 0.30),
        ("sfx6", "assets/sfx/pop-medium-in.wav", s[5], 0.30),
        ("sfx7", "assets/sfx/impact-deep-firm.wav", s[6], 0.32),
        ("sfx8", "assets/sfx/swish-soft.wav", s[7], 0.28),
        ("sfx9", "assets/sfx/pop-small-in.wav", s[8], 0.28),
        ("sfx10", "assets/sfx/click-button-soft.wav", s[9], 0.28),
        ("sfx11", "assets/sfx/pop-medium-in.wav", s[10], 0.28),
        ("sfx12", "assets/sfx/notification-alert-soft.wav", s[11], 0.30),
        ("sfx13", "assets/sfx/keyboard-letter-soft.wav", s[12], 0.28),
        ("sfx14", "assets/sfx/riser-1s-soft.wav", s[13], 0.26),
        ("sfx15", "assets/sfx/notification-attention-soft.wav", s[14], 0.34),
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
