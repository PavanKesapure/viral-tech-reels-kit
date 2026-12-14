#!/usr/bin/env python3
"""@itsflxkzy-style Showcase: Claude Code + MCP — 60fps, halftone wipes, kinetic stamps, spotlight rig."""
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

    chapters = [
        "PART 1/4", "PART 1/4", "PART 1/4",
        "PART 2/4", "PART 2/4", "PART 2/4",
        "PART 3/4", "PART 3/4", "PART 3/4",
        "PART 4/4", "PART 4/4", "PART 4/4",
    ]

    specs = [
        # 01: Why devs deleted API glue. (Story-First Hook + Two-Tier Kinetic Stamp)
        (
            "surf-coral",
            "point_up",
            '<span class="k-setup">Why are devs deleting</span><span class="k-stamp hl">API GLUE?</span>',
            """
            <div class="b1-stage">
              <div class="b1-ring" id="b1ring"></div>
              <div class="b1-hero" id="b1hero">
                <div class="b1-top"><img class="ico-w" src="assets/logos/claude-code.svg" alt=""/><span>~/claude-code/<b>mcp.json</b></span><span class="b1-tag">DELETED 500 LOC</span></div>
                <div class="b1-cmd">- custom_wrappers.py &rarr; + 1 JSON file</div>
                <div class="b1-meter"><div class="b1-fill" id="b1fill"></div></div>
                <div class="b1-sub"><img class="ico-g" src="assets/icons/zap.svg" alt=""/><span>Zero boilerplate &middot; Direct tool access</span></div>
              </div>
              <div class="folder-dock" id="b1fold" data-layout-allow-overlap>
                <img class="ico-o" src="assets/icons/folder.svg" alt=""/><span>mcp-kit</span>
              </div>
              <div class="chip cr" id="b1c2" data-layout-allow-overlap><img src="assets/logos/claude-ai-icon.svg" alt=""/>Claude</div>
            </div>""",
        ),
        # 02: One hidden config file.
        (
            "surf-cream",
            "shocked",
            '<span class="k-setup">One hidden</span><span class="k-stamp hl">CONFIG FILE.</span>',
            """
            <div class="ui-card tall-card" id="b2card">
              <div class="row-top"><img class="lg-ico" src="assets/icons/file-code.svg" alt=""/><span>~/.claude/mcp.json</span><span class="tag-blk">12 LINES</span></div>
              <div class="term-light">{ "mcpServers": { "github": {}, "postgres": {} } }</div>
              <div class="d-step light"><img class="ico-g" src="assets/icons/circle-check.svg" alt=""/>Connects every tool in one place</div>
            </div>""",
        ),
        # 03: Turns Claude autonomous. (Halftone Wipe enters Studio Dark + Spotlight)
        (
            "surf-dark",
            "celebrate",
            '<span class="k-setup">Turns Claude</span><span class="k-stamp hl">AUTONOMOUS.</span>',
            """
            <div class="spotlight"></div>
            <div class="dark-card tall-card" id="b3card" style="z-index:20;">
              <div class="d-hdr"><img class="lg-ico" src="assets/logos/claude-ai-icon.svg" alt=""/><span>Engineering Team Mode</span></div>
              <div class="d-step"><img class="ico-g" src="assets/icons/check.svg" alt=""/>Reads schema &rarr; writes code &rarr; verifies UI</div>
              <div class="d-step"><img class="ico-g" src="assets/icons/zap.svg" alt=""/>Zero manual tab switching</div>
            </div>""",
        ),
        # 04: No more copy-paste.
        (
            "surf-cream",
            "thinking",
            '<span class="k-setup">No more</span><span class="k-stamp hl">COPY-PASTE.</span>',
            """
            <div class="ui-card tall-card" id="b4card">
              <div class="cmp bad"><img class="ico-r" src="assets/icons/circle-x.svg" alt=""/><div><b>Old Way</b><span>Copy logs &rarr; paste in chat &rarr; copy diff</span></div></div>
              <div class="cmp good"><img class="ico-g" src="assets/icons/rocket.svg" alt=""/><div><b>MCP Way</b><span>Claude queries tools directly</span></div></div>
            </div>""",
        ),
        # 05: Reads live Postgres,
        (
            "surf-dark",
            "explain",
            '<span class="k-setup">Reads live</span><span class="k-stamp hl">POSTGRES,</span>',
            """
            <div class="dark-card tall-card" id="b5card">
              <div class="d-hdr"><img class="ico-o" src="assets/icons/database.svg" alt=""/><span>@mcp/server-postgres</span></div>
              <div class="term-l">SELECT table_name, rows FROM pg_stat_user_tables;</div>
              <div class="term-ok"><img class="ico-g" src="assets/icons/shield-check.svg" alt=""/>Read-only mode &middot; Zero hallucinated columns</div>
            </div>""",
        ),
        # 06: checks GitHub PRs,
        (
            "surf-cream",
            "point_up",
            '<span class="k-setup">checks</span><span class="k-stamp hl">GITHUB PRS,</span>',
            """
            <div class="ui-card tall-card" id="b6card">
              <div class="row-top"><img class="lg-ico" src="assets/logos/github_light.svg" alt=""/><span>@mcp/server-github</span></div>
              <div class="d-step light"><img class="ico-g" src="assets/icons/git-pull-request.svg" alt=""/>Reads diffs, CI logs &amp; review comments</div>
              <div class="d-step light"><img class="ico-g" src="assets/icons/git-merge.svg" alt=""/>Opens clean PRs with test results</div>
            </div>""",
        ),
        # 07: runs real browser tests. (Halftone Wipe)
        (
            "surf-coral",
            "shocked",
            '<span class="k-setup">runs real</span><span class="k-stamp hl">BROWSER TESTS.</span>',
            """
            <div class="ui-card tall-card" id="b7card">
              <div class="row-top"><img class="lg-ico" src="assets/icons/globe.svg" alt=""/><span>Playwright MCP</span></div>
              <div class="d-step light"><img class="ico-g" src="assets/icons/eye.svg" alt=""/>Clicks buttons &amp; inspects console errors</div>
              <div class="d-step light"><img class="ico-g" src="assets/icons/check.svg" alt=""/>Captures visual screenshots automatically</div>
            </div>""",
        ),
        # 08: USB-C for AI tools.
        (
            "surf-dark",
            "explain",
            '<span class="k-setup">One standard:</span><span class="k-stamp hl">USB-C FOR AI.</span>',
            """
            <div class="spotlight"></div>
            <div class="m-grid3" style="z-index:20;">
              <div class="dark-card m-box3"><img src="assets/logos/github_dark.svg" alt=""/><b>GitHub</b><span>Connected</span></div>
              <div class="dark-card m-box3"><img class="ico-g" src="assets/icons/database.svg" alt=""/><b>Postgres</b><span>Connected</span></div>
              <div class="dark-card m-box3"><img class="ico-o" src="assets/icons/globe.svg" alt=""/><b>Browser</b><span>Connected</span></div>
            </div>""",
        ),
        # 09: Zero backend glue code.
        (
            "surf-cream",
            "celebrate",
            '<span class="k-setup">Zero backend</span><span class="k-stamp hl">GLUE CODE.</span>',
            """
            <div class="ui-card tall-card center-card" id="b9card">
              <div class="big-stat"><img class="stat-ico" src="assets/icons/zap.svg" alt=""/><span>0 Lines</span></div>
              <div class="sub-grid"><div><img class="ico-d" src="assets/icons/check.svg" alt=""/>Works across Claude, Cursor &amp; Cline</div></div>
            </div>""",
        ),
        # 10: Grades its own diffs (Halftone Wipe into Studio Cabinet)
        (
            "surf-dark",
            "shocked",
            '<span class="k-setup">Grades its own</span><span class="k-stamp hl">DIFFS FIRST.</span>',
            """
            <div class="spotlight"></div>
            <div class="dark-card tall-card" id="b10card" style="z-index:20;">
              <div class="d-hdr"><img class="ico-o" src="assets/icons/sliders-horizontal.svg" alt=""/><span>Pre-Commit Quality Gate</span><span class="tag-org">PASS</span></div>
              <div class="cab-row">
                <div class="cab-box"><b>TESTS</b><span>100%</span></div>
                <div class="cab-box"><b>LINT</b><span>0 ERR</span></div>
                <div class="cab-box"><b>SECRETS</b><span>CLEAN</span></div>
              </div>
            </div>""",
        ),
        # 11: before you hit commit.
        (
            "surf-cream",
            "celebrate",
            '<span class="k-setup">before you</span><span class="k-stamp hl">HIT COMMIT.</span>',
            """
            <div class="ui-card tall-card center-card" id="b11card">
              <img class="gh-big" src="assets/logos/github_light.svg" alt=""/>
              <div class="gh-name">Ready to Ship</div>
              <div class="sub-grid">
                <div><img class="ico-d" src="assets/icons/shield-check.svg" alt=""/>Open Standard</div>
                <div><img class="ico-d" src="assets/icons/star.svg" alt=""/>Free Setup</div>
              </div>
            </div>""",
        ),
        # 12: Comment KIT — I'll DM the setup.
        (
            "surf-dark",
            "celebrate",
            '<span class="k-setup">Comment</span><span class="k-stamp hl">&ldquo;KIT&rdquo;</span>',
            reel_shell.ios_dm_cta_html(
                msg="here&rsquo;s the Claude + MCP setup kit",
                link_title="Claude Code + MCP Kit",
                link_sub="github.com/PavanKesapure/viral-tech-reels-kit",
                keyword="KIT",
            ),
        ),
    ]

    extra_css = """
      .hl-title { top: 196px; }
      .stage { top: 430px; }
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
      .b1-cmd { font-family: "Mono", monospace; font-size: 30px; font-weight: 700; color: #4ADE80; }
      .b1-meter { width: 100%; height: 18px; border-radius: 999px; background: rgba(255,255,255,0.12); overflow: hidden; }
      .b1-fill { width: 100%; height: 100%; background: linear-gradient(90deg, #D9684B, #FBBF24, #4ADE80); transform-origin: left center; }
      .b1-sub { display: flex; align-items: center; gap: 12px; font-size: 25px; color: #E4E4E7; font-weight: 600; }
      .folder-dock { position: absolute; top: 10px; left: 24px; display: inline-flex; align-items: center; gap: 10px; padding: 12px 24px; border-radius: 18px; background: #FFFDF8; color: #141414; font-family: "Mono", monospace; font-size: 24px; font-weight: 800; box-shadow: 0 14px 30px rgba(0,0,0,0.22); border-bottom: 4px solid #D9684B; z-index: 3; }
      .chip { position: absolute; display: flex; align-items: center; gap: 10px; padding: 12px 24px; border-radius: 999px; background: #FFFDF8; color: #141414; font-size: 25px; font-weight: 800; box-shadow: 0 14px 30px rgba(0,0,0,0.22); z-index: 3; }
      .chip img { width: 26px; height: 26px; }
      .cr { bottom: 14px; right: 24px; }

      .tall-card { min-height: 380px; padding: 38px 42px; display: flex; flex-direction: column; justify-content: center; gap: 22px; }
      .center-card { align-items: center; text-align: center; }
      .row-top, .d-hdr { display: flex; align-items: center; gap: 14px; font-size: 30px; font-weight: 700; }
      .lg-ico { width: 42px; height: 42px; }
      .tag-blk { margin-left: auto; padding: 8px 18px; border-radius: 999px; background: #141414; color: #FFFDF8; font-size: 20px; font-weight: 800; }
      .tag-org { margin-left: auto; padding: 8px 18px; border-radius: 999px; background: #22C55E; color: #141414; font-size: 20px; font-weight: 800; }
      .big-stat { display: flex; align-items: center; gap: 20px; font-family: "Condensed", sans-serif; font-size: 88px; font-weight: 800; line-height: 1; }
      .stat-ico { width: 64px; height: 64px; filter: invert(53%) sepia(56%) saturate(1352%) hue-rotate(334deg) brightness(91%) contrast(91%); }
      .sub-grid { display: flex; gap: 16px; flex-wrap: wrap; justify-content: center; }
      .sub-grid div { display: inline-flex; align-items: center; gap: 10px; padding: 12px 22px; border-radius: 999px; background: #F4EFE4; font-size: 25px; font-weight: 700; }

      .cmp { display: flex; align-items: center; gap: 20px; padding: 26px 28px; border-radius: 22px; }
      .cmp.bad { background: #FEF2F2; border: 2px solid #FECACA; }
      .cmp.good { background: #ECFDF5; border: 2px solid #A7F3D0; }
      .cmp b { display: block; font-size: 32px; color: #141414; }
      .cmp span { font-size: 24px; color: #52525B; }

      .d-step { display: flex; align-items: center; gap: 16px; padding: 20px 24px; border-radius: 18px; background: rgba(255,255,255,0.07); font-size: 27px; font-weight: 600; }
      .d-step.light { background: #F4EFE4; color: #141414; }
      .term-l { font-family: "Mono", monospace; font-size: 24px; color: #E4E4E7; padding: 18px 22px; background: rgba(255,255,255,0.06); border-radius: 14px; }
      .term-light { font-family: "Mono", monospace; font-size: 24px; color: #141414; padding: 18px 22px; background: #F4EFE4; border-radius: 14px; }
      .term-ok { display: flex; align-items: center; gap: 12px; font-size: 27px; font-weight: 800; color: #4ADE80; }

      .m-grid3 { width: 888px; display: grid; grid-template-columns: repeat(3, 1fr); gap: 18px; }
      .m-box3 { width: auto; min-height: 330px; padding: 34px 18px; display: flex; flex-direction: column; align-items: center; justify-content: center; gap: 14px; text-align: center; }
      .m-box3 img { width: 58px; height: 58px; }
      .m-box3 b { font-size: 30px; }
      .m-box3 span { font-size: 23px; color: #22C55E; font-weight: 700; }

      .cab-row { display: grid; grid-template-columns: repeat(3, 1fr); gap: 16px; }
      .cab-box { background: rgba(255,255,255,0.07); border: 1.5px solid rgba(255,255,255,0.14); border-radius: 20px; padding: 26px 16px; text-align: center; display: flex; flex-direction: column; gap: 8px; }
      .cab-box b { font-family: "Mono", monospace; font-size: 22px; color: #A1A1AA; }
      .cab-box span { font-family: "Condensed", sans-serif; font-size: 62px; font-weight: 800; color: #4ADE80; line-height: 1; }
      .gh-big { width: 78px; height: 78px; }
      .gh-name { font-size: 46px; font-weight: 800; }
    """

    custom_js = f"""
      tl.fromTo("#b1hero", {{ y: 55, scale: 0.85, opacity: 0.7 }}, {{ y: 0, scale: 1, opacity: 1, duration: 0.44, ease: "back.out(1.6)" }}, 0.02);
      tl.fromTo("#b1fill", {{ scaleX: 0.05 }}, {{ scaleX: 1, duration: 1.4, ease: "power2.inOut" }}, 0.04);
      tl.fromTo("#b1ring", {{ scale: 0.65, rotation: 0 }}, {{ scale: 1.18, rotation: 180, duration: 1.45, ease: "power1.inOut" }}, 0.02);
      tl.fromTo("#b1fold", {{ x: -60, y: 18 }}, {{ x: 0, y: -10, duration: 0.9, ease: "sine.inOut" }}, 0.1);
      tl.fromTo("#b1c2", {{ x: 60, y: -20 }}, {{ x: 0, y: 12, duration: 0.9, ease: "sine.inOut" }}, 0.2);

      tl.fromTo("#b2card", {{ y: 24, opacity: 0.85 }}, {{ y: 0, opacity: 1, duration: 0.22 }}, {s[1]});
      tl.fromTo("#b3card", {{ y: 24, scale: 0.94, opacity: 0.85 }}, {{ y: 0, scale: 1, opacity: 1, duration: 0.24, ease: "back.out(1.5)" }}, {s[2]});
      tl.fromTo("#b4card", {{ y: 24, opacity: 0.85 }}, {{ y: 0, opacity: 1, duration: 0.22 }}, {s[3]});
      tl.fromTo("#b5card", {{ y: 24, opacity: 0.85 }}, {{ y: 0, opacity: 1, duration: 0.22 }}, {s[4]});
      tl.fromTo("#b6card", {{ y: 24, opacity: 0.85 }}, {{ y: 0, opacity: 1, duration: 0.22 }}, {s[5]});
      tl.fromTo("#b7card", {{ y: 24, opacity: 0.85 }}, {{ y: 0, opacity: 1, duration: 0.22 }}, {s[6]});
      tl.fromTo(".m-box3", {{ y: 24, scale: 0.94, opacity: 0.85 }}, {{ y: 0, scale: 1, opacity: 1, duration: 0.22, stagger: 0.08 }}, {s[7]});
      tl.fromTo("#b9card", {{ y: 24, scale: 0.94, opacity: 0.85 }}, {{ y: 0, scale: 1, opacity: 1, duration: 0.22 }}, {s[8]});
      tl.fromTo("#b10card", {{ y: 24, scale: 0.94, opacity: 0.85 }}, {{ y: 0, scale: 1, opacity: 1, duration: 0.22 }}, {s[9]});
      tl.fromTo(".cab-box", {{ y: 18, scale: 0.9 }}, {{ y: 0, scale: 1, duration: 0.24, stagger: 0.08, ease: "back.out(1.6)" }}, {s[9] + 0.08});
      tl.fromTo("#b11card", {{ y: 24, scale: 0.94, opacity: 0.85 }}, {{ y: 0, scale: 1, opacity: 1, duration: 0.22 }}, {s[10]});
      tl.fromTo("#b15phone", {{ y: 38, scale: 0.93, opacity: 0.85 }}, {{ y: 0, scale: 1, opacity: 1, duration: 0.28, ease: "back.out(1.5)" }}, {s[11]});
      tl.fromTo("#b15cta", {{ scale: 0.88, opacity: 0.85 }}, {{ scale: 1, opacity: 1, duration: 0.22, ease: "back.out(2)" }}, {s[11] + 0.14});
    """

    sfx_events = [
        ("sfx1", "assets/sfx/whoosh-fast-soft.wav", 0.03, 0.32),
        ("sfx2", "assets/sfx/pop-medium-in.wav", s[1], 0.30),
        ("sfx3", "assets/sfx/impact-deep-firm.wav", s[2], 0.32),
        ("sfx4", "assets/sfx/swish-soft.wav", s[3], 0.28),
        ("sfx5", "assets/sfx/click-button-firm.wav", s[4], 0.28),
        ("sfx6", "assets/sfx/pop-small-in.wav", s[5], 0.28),
        ("sfx7", "assets/sfx/whoosh-medium-soft.wav", s[6], 0.30),
        ("sfx8", "assets/sfx/pop-small-in.wav", s[7], 0.28),
        ("sfx9", "assets/sfx/pop-medium-in.wav", s[8], 0.28),
        ("sfx10", "assets/sfx/impact-deep-firm.wav", s[9], 0.32),
        ("sfx11", "assets/sfx/riser-1s-soft.wav", s[10], 0.26),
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
        halftone_at=[s[2], s[6], s[9]],
    )
    print(f"Built {out} ({len(beats)} beats, {tl['duration']}s)")


if __name__ == "__main__":
    build()
