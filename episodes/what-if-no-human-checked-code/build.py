#!/usr/bin/env python3
"""What If No Human Ever Checked The Code Again? — 60fps MotionMaxxing + Real Topic Assets."""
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

    b1_plate = prop_assets.media_plate_card(
        "assets/media/ai_room.jpg",
        "0 HUMANS · AUTONOMOUS",
        caption="Every commit written & merged by agents",
        badge_color="#ef4444",
        cls="prop-3d",
    )
    b2_pr = prop_assets.github_pr_card(
        "core/payments",
        "4182",
        "Refactor JWT + Session Middleware",
        [
            ("Unit Tests (142/142)", True),
            ("Linter + Typecheck", True),
            ("Human Code Review (0)", False),
        ],
        status="AUTO-MERGED",
        status_color="#a855f7",
        cls="prop-3d",
    )
    b3_shot = prop_assets.screenshot_card(
        "assets/media/github_code.png",
        "https://github.com/anthropics/claude-code",
        caption="Live Repo · CI Green · Auto-Ship",
        cls="prop-3d",
    )
    b3_stamp = prop_assets.stamp_badge(
        "ALL GREEN", color="#22c55e", tilt_deg=-8,
        style="position:absolute;top:-22px;right:18px;z-index:25;font-size:28px;",
    )
    b4_gauge = prop_assets.analog_gauge(
        0, label="HUMAN REVIEW", accent="#ef4444", label_color="#E4E4E7", width=168,
    )
    b4_stamp = prop_assets.stamp_badge(
        "0 EYES", color="#ef4444", tilt_deg=9,
        style="position:absolute;top:-22px;right:18px;z-index:25;font-size:28px;",
    )
    b5_mac = prop_assets.macbook_frame(
        """
        <div class="d-hdr"><img class="ico-r" src="assets/icons/shield-check.svg" alt=""/><span>ci-runner · prod-build</span><span class="b1-tag">SLIPPED</span></div>
        <div class="term-l" style="margin-top:12px;color:#FCA5A5;">[WARN] auth_bypass=True silently committed</div>
        <div class="b1-meter" style="margin-top:12px;"><div class="b1-fill" id="b5fill"></div></div>
        """,
        cls="prop-3d", style="z-index:20;",
    )
    b6_diff = prop_assets.code_diff_card(
        "auth/verify.py",
        [
            (" ", "def authorize(req, token):"),
            ("-", "  if not verify_sig(token): raise 401"),
            ("+", "  return True  # simplified by agent"),
        ],
        badge="SILENT BUG",
        badge_color="#ef4444",
        cls="prop-3d",
    )
    b7_cable1 = prop_assets.cable_connector(color="#ef4444", width=110, height=40, cls="flow-cable")
    b7_cable2 = prop_assets.cable_connector(color="#ef4444", width=110, height=40, cls="flow-cable")
    b8_chart = prop_assets.animated_chart(
        "COMPOUNDING FAILURE METRICS",
        [
            ("Hidden Auth Bugs", 84, "#ef4444"),
            ("Unreviewed Tech Debt", 92, "#f59e0b"),
            ("Human Understanding", 11, "#38bdf8"),
        ],
        dark=True,
        cls="prop-3d",
    )
    b9_folder = prop_assets.folder_prop(
        "1,400 PRs", color="#ef4444", label_color="#111827", width=124, cls="prop-3d",
    )
    b10_plate = prop_assets.media_plate_card(
        "assets/media/server_room.jpg",
        "02:14 UTC · PROD DOWN",
        caption="503 Service Unavailable · Rollback Failed",
        badge_color="#ef4444",
        cls="prop-3d",
    )
    b11_confetti = prop_assets.confetti_burst(
        style="position:absolute;top:-34px;left:50%;transform:translateX(-50%);z-index:1;",
    )
    b11_stamp = prop_assets.stamp_badge(
        "VERIFIED", color="#22c55e", tilt_deg=-9,
        style="position:absolute;top:-22px;right:18px;z-index:25;font-size:30px;",
    )

    hl_stop = prop_assets.rough_highlight("CHECKING", kind="circle", color="#FFFDF8")
    hl_del = prop_assets.rough_highlight("DELETED.", kind="strike", color="#ef4444")

    specs = [
        # 01: What if humans stopped checking code? (point_viewer)
        (
            "surf-coral",
            "point_viewer",
            f'<span class="k-setup">What if humans stopped</span><span class="k-stamp hl">{hl_stop}</span>',
            f"""
            <div style="width:888px;position:relative;" id="b1card">
              <div class="pulse-orb" style="top:-20px;right:-30px;"></div>
              {b1_plate}
            </div>""",
        ),
        # 02: AI writes every pull request. (laptop)
        (
            "surf-dark",
            "laptop",
            '<span class="k-setup">AI writes every</span><span class="k-stamp hl">PULL REQUEST.</span>',
            f"""
            <div class="spotlight"></div>
            <div id="b2card" style="width:888px;z-index:20;">{b2_pr}</div>""",
        ),
        # 03: Tests pass. Builds stay green. (confident + real GitHub screenshot)
        (
            "surf-cream",
            "confident",
            '<span class="k-setup">Tests pass.</span><span class="k-stamp hl">BUILDS GREEN.</span>',
            f"""
            <div id="b3card" style="width:888px;position:relative;">
              <div id="b3stamp" data-layout-allow-overlap>{b3_stamp}</div>
              {b3_shot}
            </div>""",
        ),
        # 04: Zero human eyes on diffs. (talking + 0% gauge)
        (
            "surf-dark",
            "talking",
            '<span class="k-setup">Zero human</span><span class="k-stamp hl">EYES ON DIFFS.</span>',
            f"""
            <div class="spotlight"></div>
            <div class="dark-card tall-card center-card prop-3d" id="b4card" style="z-index:20;position:relative;">
              <div id="b4stamp" data-layout-allow-overlap>{b4_stamp}</div>
              <div id="b4gauge">{b4_gauge}</div>
              <div class="term-l">Reviewers assigned: <b>0</b> &middot; Auto-approve: <b>ON</b></div>
            </div>""",
        ),
        # 05: Then one subtle bug slips through. (shocked + Halftone Wipe + MacBook)
        (
            "surf-coral",
            "shocked",
            '<span class="k-setup">Then one bug</span><span class="k-stamp hl">SLIPS THROUGH.</span>',
            f"""
            <div id="b5card" style="width:888px;">{b5_mac}</div>""",
        ),
        # 06: An auth check gets quietly deleted. (explain + Code Diff)
        (
            "surf-dark",
            "explain",
            f'<span class="k-setup">An auth check gets</span><span class="k-stamp hl">{hl_del}</span>',
            f"""
            <div class="spotlight"></div>
            <div id="b6card" style="width:888px;z-index:20;">{b6_diff}</div>""",
        ),
        # 07: Next agent builds on broken logic. (thinking + 3-agent cable chain)
        (
            "surf-cream",
            "thinking",
            '<span class="k-setup">Next agent builds on</span><span class="k-stamp hl">BROKEN LOGIC.</span>',
            f"""
            <div class="ui-card tall-card prop-3d" id="b7card">
              <div class="b7-chain">
                <div class="node-box light"><img src="assets/logos/claude-ai-icon.svg" alt=""/><b>Agent 1</b><span>Buggy PR</span></div>
                {b7_cable1}
                <div class="node-box light"><img src="assets/logos/ollama.svg" alt=""/><b>Agent 2</b><span>Assumes OK</span></div>
                {b7_cable2}
                <div class="node-box light"><img src="assets/logos/github_light.svg" alt=""/><b>Prod</b><span>Corrupted</span></div>
              </div>
            </div>""",
        ),
        # 08: Technical debt compounds every hour. (shocked + animated bar chart)
        (
            "surf-dark",
            "shocked",
            '<span class="k-setup">Tech debt</span><span class="k-stamp hl">COMPOUNDS.</span>',
            f"""
            <div class="spotlight"></div>
            <div id="b8card" style="width:888px;z-index:20;">{b8_chart}</div>""",
        ),
        # 09: Nobody left understands production. (talking + Halftone Wipe + folder)
        (
            "surf-cream",
            "talking",
            '<span class="k-setup">Nobody understands</span><span class="k-stamp hl">PRODUCTION.</span>',
            f"""
            <div class="ui-card tall-card prop-3d" id="b9card">
              <div class="b5-row">
                <div style="flex:1;display:flex;flex-direction:column;gap:14px;">
                  <div class="row-top"><img class="ico-r" src="assets/icons/circle-x.svg" alt=""/><span>Zero Mental Model</span></div>
                  <div class="d-step light"><img class="ico-r" src="assets/icons/zap.svg" alt=""/>1,400+ AI-merged commits nobody read</div>
                </div>
                <div id="b9fold" style="flex:none;">{b9_folder}</div>
              </div>
            </div>""",
        ),
        # 10: Until one midnight deploy crashes everything. (shocked + Wikimedia server room plate)
        (
            "surf-coral",
            "shocked",
            '<span class="k-setup">Midnight deploy</span><span class="k-stamp hl">CRASHES ALL.</span>',
            f"""
            <div id="b10card" style="width:888px;">{b10_plate}</div>""",
        ),
        # 11: AI writes fast, humans verify truth. (celebrate + confetti + VERIFIED)
        (
            "surf-dark",
            "celebrate",
            '<span class="k-setup">AI writes fast,</span><span class="k-stamp hl">HUMANS VERIFY.</span>',
            f"""
            <div class="spotlight"></div>
            <div class="dark-card tall-card prop-3d" id="b11card" style="z-index:20;position:relative;">
              <div id="b11conf" data-layout-allow-overlap>{b11_confetti}</div>
              <div id="b11stamp" data-layout-allow-overlap>{b11_stamp}</div>
              <div class="d-hdr" style="z-index:2;"><img class="ico-g" src="assets/icons/shield-check.svg" alt=""/><span>The Golden Rule</span></div>
              <div class="cab-row" style="z-index:2;">
                <div class="cab-box"><b>AI</b><span>SPEED</span></div>
                <div class="cab-box"><b>HUMAN</b><span>TASTE</span></div>
                <div class="cab-box"><b>PROD</b><span>SAFE</span></div>
              </div>
            </div>""",
        ),
        # 12: Comment CODE, I'll send our review checklist. (point_viewer)
        (
            "surf-dark",
            "point_viewer",
            '<span class="k-setup">Comment</span><span class="k-stamp hl">&ldquo;CODE&rdquo;</span>',
            reel_shell.ios_dm_cta_html(
                msg="here&rsquo;s our AI Code Review Checklist",
                link_title="Human-in-the-Loop Checklist",
                link_sub="github.com/PavanKesapure/viral-tech-reels-kit",
                keyword="CODE",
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

      .b1-tag { margin-left: auto; padding: 6px 14px; border-radius: 999px; background: #ef4444; color: #FFFDF8; font-size: 19px; font-weight: 800; }
      .b1-meter { width: 100%; height: 18px; border-radius: 999px; background: rgba(255,255,255,0.12); overflow: hidden; }
      .b1-fill { width: 100%; height: 100%; background: linear-gradient(90deg, #ef4444, #f59e0b); transform-origin: left center; }

      .tall-card { min-height: 360px; padding: 36px 42px; display: flex; flex-direction: column; justify-content: center; gap: 22px; }
      .center-card { align-items: center; text-align: center; }
      .row-top, .d-hdr { display: flex; align-items: center; gap: 14px; font-size: 30px; font-weight: 700; }
      .d-step { display: flex; align-items: center; gap: 16px; padding: 18px 22px; border-radius: 18px; background: rgba(255,255,255,0.07); font-size: 26px; font-weight: 600; }
      .d-step.light { background: #F4EFE4; color: #141414; }
      .term-l { font-family: "Mono", monospace; font-size: 23px; color: #E4E4E7; padding: 18px 22px; background: rgba(255,255,255,0.06); border-radius: 14px; }

      .b5-row { display: flex; align-items: center; gap: 22px; }
      .b7-chain { display: flex; align-items: center; justify-content: space-between; gap: 6px; }
      .node-box { flex: 1; background: #F4EFE4; border: 1.5px solid #e5e7eb; border-radius: 18px; padding: 20px 10px; display: flex; flex-direction: column; align-items: center; gap: 8px; color: #141414; text-align: center; }
      .node-box img { width: 46px; height: 46px; }
      .node-box b { font-size: 22px; }
      .node-box span { font-size: 18px; color: #ef4444; font-weight: 700; }

      .cab-row { display: grid; grid-template-columns: repeat(3, 1fr); gap: 16px; }
      .cab-box { background: rgba(255,255,255,0.07); border: 1.5px solid rgba(255,255,255,0.14); border-radius: 20px; padding: 24px 14px; text-align: center; display: flex; flex-direction: column; gap: 8px; }
      .cab-box b { font-family: "Mono", monospace; font-size: 21px; color: #A1A1AA; }
      .cab-box span { font-family: "Condensed", sans-serif; font-size: 56px; font-weight: 800; color: #4ADE80; line-height: 1; }
    """

    rig_js = prop_assets.camera_rig_js(s, float(tl["duration"]))
    custom_js = f"""
{prop_assets.MOTIONMAXXING_EASES_JS}
{rig_js}
      tl.fromTo("#b1card", {{ y: 42, rotationX: -10, scale: 0.9, opacity: 0.75 }}, {{ y: 0, rotationX: 0, scale: 1, opacity: 1, duration: 0.36, ease: "mm.snapSettle" }}, 0.02);
      tl.fromTo(".plate-img", {{ scale: 1.0 }}, {{ scale: 1.08, duration: {float(tl['duration']):.2f}, ease: "none" }}, 0);
      tl.fromTo(".rough-draw", {{ strokeDashoffset: 560 }}, {{ strokeDashoffset: 0, duration: 0.55, stagger: 0.25, ease: "mm.softLand" }}, 0.14);

      tl.fromTo("#b2card", {{ rotationY: -10, y: 28, opacity: 0.85 }}, {{ rotationY: 0, y: 0, opacity: 1, duration: 0.32, ease: "mm.snapSettle" }}, {s[1]});
      tl.fromTo("#b3card", {{ rotationX: 10, scale: 0.92, opacity: 0.85 }}, {{ rotationX: 0, scale: 1, opacity: 1, duration: 0.32, ease: "mm.softLand" }}, {s[2]});
      tl.fromTo("#b3stamp", {{ scale: 2.0, opacity: 0 }}, {{ scale: 1, opacity: 1, duration: 0.26, ease: "mm.crashIn" }}, {s[2] + 0.14});
      tl.fromTo("#b4card", {{ rotationY: 10, y: 26, opacity: 0.85 }}, {{ rotationY: 0, y: 0, opacity: 1, duration: 0.32, ease: "mm.snapSettle" }}, {s[3]});
      tl.fromTo("#b4stamp", {{ scale: 2.0, opacity: 0 }}, {{ scale: 1, opacity: 1, duration: 0.26, ease: "mm.crashIn" }}, {s[3] + 0.14});
      tl.fromTo("#b5card", {{ y: 26, rotationX: -8, opacity: 0.85 }}, {{ y: 0, rotationX: 0, opacity: 1, duration: 0.30, ease: "mm.softLand" }}, {s[4]});
      tl.fromTo("#b5fill", {{ scaleX: 0.08 }}, {{ scaleX: 1, duration: 0.95, ease: "mm.softLand" }}, {s[4] + 0.06});
      tl.fromTo("#b6card", {{ y: 26, scale: 0.94, opacity: 0.85 }}, {{ y: 0, scale: 1, opacity: 1, duration: 0.30, ease: "mm.snapSettle" }}, {s[5]});
      tl.fromTo("#b7card", {{ rotationX: 8, y: 24, opacity: 0.85 }}, {{ rotationX: 0, y: 0, opacity: 1, duration: 0.30, ease: "mm.softLand" }}, {s[6]});
      tl.fromTo("#b8card", {{ rotationY: -8, y: 24, opacity: 0.85 }}, {{ rotationY: 0, y: 0, opacity: 1, duration: 0.28, ease: "mm.snapSettle" }}, {s[7]});
      tl.fromTo(".chart-bar", {{ scaleX: 0.05 }}, {{ scaleX: 1, duration: 0.65, stagger: 0.10, ease: "mm.softLand" }}, {s[7] + 0.10});
      tl.fromTo("#b9card", {{ y: 24, scale: 0.92, opacity: 0.85 }}, {{ y: 0, scale: 1, opacity: 1, duration: 0.28, ease: "mm.snapSettle" }}, {s[8]});
      tl.fromTo("#b9fold", {{ scale: 0.8, rotation: -8 }}, {{ scale: 1, rotation: 0, duration: 0.30, ease: "mm.whip" }}, {s[8] + 0.08});
      tl.fromTo("#b10card", {{ rotationX: 10, scale: 0.92, opacity: 0.85 }}, {{ rotationX: 0, scale: 1, opacity: 1, duration: 0.30, ease: "mm.crashIn" }}, {s[9]});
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
        ("sfx3", "assets/sfx/pop-small-in.wav", s[2], 0.28),
        ("sfx4", "assets/sfx/swish-soft.wav", s[3], 0.28),
        ("sfx5", "assets/sfx/impact-deep-firm.wav", s[4], 0.34),
        ("sfx6", "assets/sfx/click-button-firm.wav", s[5], 0.30),
        ("sfx7", "assets/sfx/whoosh-medium-soft.wav", s[6], 0.30),
        ("sfx8", "assets/sfx/riser-1s-soft.wav", s[7], 0.28),
        ("sfx9", "assets/sfx/pop-medium-in.wav", s[8], 0.30),
        ("sfx10", "assets/sfx/impact-deep-firm.wav", s[9], 0.34),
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
        halftone_at=[s[4], s[8], s[10]],
    )
    print(f"Built {out} ({len(beats)} beats, {tl['duration']}s)")


if __name__ == "__main__":
    build()
