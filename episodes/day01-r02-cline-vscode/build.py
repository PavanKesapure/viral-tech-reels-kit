#!/usr/bin/env python3
"""Day 1 Reel 2: Cline (cline/cline) — 14-beat high-motion reel."""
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
        # 01: Turn VS Code autonomous.
        (
            "surf-coral",
            "point_up",
            'Turn VS Code <span class="hl">autonomous.</span>',
            """
            <div class="b1-stage">
              <div class="b1-pulse" id="b1pulse"></div>
              <div class="b1-win" id="b1win">
                <div class="b1-hdr"><span><i></i><i></i><i></i></span><b>Cline Agent v3</b></div>
                <div class="b1-msg">Task: Build Stripe billing + webhook tests</div>
                <div class="b1-bar"><div class="b1-prog" id="b1prog"></div></div>
                <div class="b1-foot"><img class="ico-g" src="assets/icons/sparkles.svg" alt=""/><span>Planning 4 files &amp; terminal</span></div>
              </div>
              <div class="chip cl" id="b1c1" data-layout-allow-overlap><img src="assets/logos/claude-ai-icon.svg" alt=""/>Claude</div>
              <div class="chip cr" id="b1c2" data-layout-allow-overlap><img src="assets/logos/openai.svg" alt=""/>OpenAI</div>
            </div>""",
        ),
        # 02: Meet Cline.
        (
            "surf-coral",
            "shocked",
            'Meet <span class="hl">Cline.</span>',
            """
            <div class="ui-card tall-card" id="b2card">
              <div class="row-top"><img class="lg-ico" src="assets/logos/github_light.svg" alt=""/><span>cline / <b>cline</b></span><span class="tag-blk">OPEN SOURCE</span></div>
              <div class="big-stat"><img class="stat-ico" src="assets/icons/star.svg" alt=""/><span>45,000+ Stars</span></div>
              <div class="sub-grid">
                <div><img class="ico-d" src="assets/icons/download.svg" alt=""/>1.2M+ Installs</div>
                <div><img class="ico-d" src="assets/icons/shield-check.svg" alt=""/>Apache-2.0</div>
              </div>
            </div>""",
        ),
        # 03: Not just autocomplete.
        (
            "surf-cream",
            "thinking",
            'Not just <span class="hl">autocomplete.</span>',
            """
            <div class="ui-card tall-card" id="b3card">
              <div class="cmp bad"><img class="ico-r" src="assets/icons/circle-x.svg" alt=""/><div><b>Copilot Tab</b><span>Suggests 3 lines &mdash; you do the rest</span></div></div>
              <div class="cmp good"><img class="ico-g" src="assets/icons/rocket.svg" alt=""/><div><b>Cline Agent</b><span>Plans, edits, runs CLI &amp; checks browser</span></div></div>
            </div>""",
        ),
        # 04: Cline plans every step,
        (
            "surf-dark",
            "explain",
            'Cline <span class="hl">plans</span> every step,',
            """
            <div class="dark-card tall-card" id="b4card">
              <div class="d-hdr"><img class="ico-o" src="assets/icons/layers.svg" alt=""/><span>Execution Plan</span></div>
              <div class="d-step" id="b4s1"><img class="ico-g" src="assets/icons/check.svg" alt=""/>1. Inspect package.json &amp; schema</div>
              <div class="d-step" id="b4s2"><img class="ico-o" src="assets/icons/file-code.svg" alt=""/>2. Create checkout API + UI modal</div>
              <div class="d-step" id="b4s3"><img class="ico-w" src="assets/icons/terminal.svg" alt=""/>3. Run npm test &amp; verify DOM</div>
            </div>""",
        ),
        # 05: creates real files,
        (
            "surf-dark",
            "explain",
            'creates <span class="hl">real files,</span>',
            """
            <div class="dark-card tall-card" id="b5card">
              <div class="d-hdr"><img class="ico-o" src="assets/icons/folder.svg" alt=""/><span>Workspace Diff</span></div>
              <div class="diff-row" id="b5r1"><img class="ico-g" src="assets/icons/file-code.svg" alt=""/><span>src/api/stripe.ts</span><b>+84 lines</b></div>
              <div class="diff-row" id="b5r2"><img class="ico-g" src="assets/icons/file-code.svg" alt=""/><span>src/components/PayModal.tsx</span><b>+62 lines</b></div>
              <div class="diff-row" id="b5r3"><img class="ico-g" src="assets/icons/check.svg" alt=""/><span>tests/billing.spec.ts</span><b>+39 lines</b></div>
            </div>""",
        ),
        # 06: runs terminal commands,
        (
            "surf-cream",
            "point_up",
            'runs <span class="hl">terminal</span> commands,',
            """
            <div class="dark-card tall-card" id="b6card">
              <div class="d-hdr"><img class="ico-g" src="assets/icons/terminal.svg" alt=""/><span>Integrated Shell</span></div>
              <div class="term-l">$ pnpm install stripe</div>
              <div class="term-l">$ pnpm test -- billing</div>
              <div class="term-ok"><img class="ico-g" src="assets/icons/circle-check.svg" alt=""/>All 12 specs passing</div>
            </div>""",
        ),
        # 07: and fixes build errors.
        (
            "surf-coral",
            "shocked",
            'and fixes <span class="hl">build errors.</span>',
            """
            <div class="ui-card tall-card" id="b7card">
              <div class="cmp bad"><img class="ico-r" src="assets/icons/bug.svg" alt=""/><div><b>TS2345 Error</b><span>Missing webhookSignature type</span></div></div>
              <div class="cmp good"><img class="ico-g" src="assets/icons/zap.svg" alt=""/><div><b>Auto-Patched</b><span>Added RawBody buffer &rarr; Build green</span></div></div>
            </div>""",
        ),
        # 08: Opens a real browser
        (
            "surf-dark",
            "explain",
            'Opens a <span class="hl">real browser</span>',
            """
            <div class="dark-card tall-card" id="b8card">
              <div class="d-hdr"><img class="ico-o" src="assets/icons/globe.svg" alt=""/><span>Headless Chromium</span></div>
              <div class="brow-box">
                <div class="brow-url">http://localhost:3000/pricing</div>
                <div class="brow-btn" id="b8btn">Click &ldquo;Upgrade Pro&rdquo;</div>
                <div class="brow-log"><img class="ico-g" src="assets/icons/eye.svg" alt=""/>Captured console &amp; screenshot</div>
              </div>
            </div>""",
        ),
        # 09: and tests your UI.
        (
            "surf-cream",
            "celebrate",
            'and tests <span class="hl">your UI.</span>',
            """
            <div class="ui-card tall-card" id="b9card">
              <div class="row-top"><img class="lg-ico" src="assets/logos/react_light.svg" alt=""/><span>DOM + Console Audit</span></div>
              <div class="d-step light"><img class="ico-g" src="assets/icons/check.svg" alt=""/>0 Console Errors</div>
              <div class="d-step light"><img class="ico-g" src="assets/icons/check.svg" alt=""/>200 OK Checkout Redirect</div>
              <div class="d-step light"><img class="ico-g" src="assets/icons/check.svg" alt=""/>Mobile 390px Layout Verified</div>
            </div>""",
        ),
        # 10: Human-in-the-loop safety.
        (
            "surf-dark",
            "thinking",
            '<span class="hl">Human-in-the-loop</span> safety.',
            """
            <div class="dark-card tall-card" id="b10card">
              <div class="d-hdr"><img class="ico-o" src="assets/icons/lock.svg" alt=""/><span>Permission Gate</span></div>
              <div class="perm-cmd">$ rm -rf dist && git push</div>
              <div class="perm-btns">
                <span class="p-no"><img class="ico-r" src="assets/icons/x.svg" alt=""/>Reject</span>
                <span class="p-yes" id="b10yes"><img class="ico-w" src="assets/icons/check.svg" alt=""/>Approve</span>
              </div>
            </div>""",
        ),
        # 11: Approve every diff.
        (
            "surf-cream",
            "point_up",
            'Approve <span class="hl">every diff.</span>',
            """
            <div class="ui-card tall-card" id="b11card">
              <div class="row-top"><img class="lg-ico" src="assets/icons/git-pull-request.svg" alt=""/><span>Side-by-Side Diff</span></div>
              <div class="diff-row light"><img class="ico-r" src="assets/icons/circle-x.svg" alt=""/><span>- oldMockHandler()</span></div>
              <div class="diff-row light"><img class="ico-g" src="assets/icons/circle-check.svg" alt=""/><span>+ verifiedStripeWebhook()</span></div>
            </div>""",
        ),
        # 12: Any model. Your API key.
        (
            "surf-coral",
            "explain",
            'Any model. <span class="hl">Your API key.</span>',
            """
            <div class="m-grid">
              <div class="ui-card m-box"><img src="assets/logos/claude-ai-icon.svg" alt=""/><b>Claude</b><span>3.7 Sonnet</span></div>
              <div class="ui-card m-box"><img src="assets/logos/gemini.svg" alt=""/><b>Gemini</b><span>2.5 Pro</span></div>
              <div class="ui-card m-box"><img src="assets/icons/cpu.svg" alt=""/><b>Ollama</b><span>Local</span></div>
            </div>""",
        ),
        # 13: Free. Open source.
        (
            "surf-cream",
            "celebrate",
            'Free. <span class="hl">Open source.</span>',
            """
            <div class="ui-card tall-card center-card" id="b13card">
              <img class="gh-big" src="assets/logos/github_light.svg" alt=""/>
              <div class="gh-name">cline / cline</div>
              <div class="sub-grid">
                <div><img class="ico-d" src="assets/icons/star.svg" alt=""/>45K+ Stars</div>
                <div><img class="ico-d" src="assets/icons/terminal.svg" alt=""/>VS Code + Cursor</div>
              </div>
            </div>""",
        ),
        # 14: Comment CLINE — I'll DM you the link.
        (
            "surf-dark",
            "celebrate",
            'Comment <span class="hl">&ldquo;CLINE&rdquo;</span>',
            reel_shell.ios_dm_cta_html(
                msg="here&rsquo;s the Cline extension link",
                link_title="cline / cline",
                link_sub="github.com/cline/cline &middot; Autonomous VS Code agent",
                keyword="CLINE",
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
      .b1-pulse { position: absolute; width: 440px; height: 440px; border-radius: 50%; background: radial-gradient(circle, rgba(255,253,248,0.28) 0%, transparent 70%); }
      .b1-win { width: 800px; background: #141418; border-radius: 30px; padding: 36px 40px; color: #FFFDF8; box-shadow: 0 30px 64px rgba(0,0,0,0.3); border: 2px solid rgba(255,255,255,0.14); display: flex; flex-direction: column; gap: 22px; z-index: 2; }
      .b1-hdr { display: flex; align-items: center; justify-content: space-between; font-size: 24px; color: #A1A1AA; }
      .b1-hdr span { display: flex; gap: 8px; }
      .b1-hdr i { width: 14px; height: 14px; border-radius: 50%; background: #3F3F46; }
      .b1-msg { font-size: 36px; font-weight: 700; line-height: 1.2; }
      .b1-bar { width: 100%; height: 18px; border-radius: 999px; background: rgba(255,255,255,0.12); overflow: hidden; }
      .b1-prog { width: 100%; height: 100%; background: linear-gradient(90deg, #D9684B, #4ADE80); transform-origin: left center; }
      .b1-foot { display: flex; align-items: center; gap: 12px; font-size: 25px; color: #4ADE80; font-weight: 700; }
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
      .sub-grid { display: flex; gap: 16px; flex-wrap: wrap; }
      .sub-grid div { display: inline-flex; align-items: center; gap: 10px; padding: 12px 22px; border-radius: 999px; background: #F4EFE4; font-size: 25px; font-weight: 700; }

      .cmp { display: flex; align-items: center; gap: 20px; padding: 26px 28px; border-radius: 22px; }
      .cmp.bad { background: #FEF2F2; border: 2px solid #FECACA; }
      .cmp.good { background: #ECFDF5; border: 2px solid #A7F3D0; }
      .cmp b { display: block; font-size: 32px; color: #141414; }
      .cmp span { font-size: 24px; color: #52525B; }

      .d-hdr { display: flex; align-items: center; gap: 14px; font-size: 28px; font-weight: 700; color: #E4E4E7; }
      .d-step { display: flex; align-items: center; gap: 16px; padding: 18px 22px; border-radius: 18px; background: rgba(255,255,255,0.07); font-size: 27px; font-weight: 600; }
      .d-step.light { background: #F4EFE4; color: #141414; }
      .diff-row { display: flex; align-items: center; gap: 14px; padding: 18px 22px; border-radius: 18px; background: rgba(255,255,255,0.07); font-family: "Mono", monospace; font-size: 25px; }
      .diff-row b { margin-left: auto; color: #4ADE80; }
      .diff-row.light { background: #F4EFE4; color: #141414; }

      .term-l { font-family: "Mono", monospace; font-size: 30px; color: #E4E4E7; padding: 10px 18px; background: rgba(255,255,255,0.05); border-radius: 14px; }
      .term-ok { display: flex; align-items: center; gap: 12px; font-size: 30px; font-weight: 800; color: #4ADE80; margin-top: 6px; }

      .brow-box { background: rgba(255,255,255,0.06); border-radius: 20px; padding: 24px; display: flex; flex-direction: column; gap: 16px; }
      .brow-url { font-family: "Mono", monospace; font-size: 24px; color: #A1A1AA; padding: 10px 16px; background: rgba(0,0,0,0.35); border-radius: 12px; }
      .brow-btn { align-self: flex-start; padding: 14px 26px; border-radius: 14px; background: #D9684B; color: #FFFDF8; font-size: 26px; font-weight: 800; }
      .brow-log { display: flex; align-items: center; gap: 10px; font-size: 24px; color: #4ADE80; }

      .perm-cmd { font-family: "Mono", monospace; font-size: 30px; padding: 22px; border-radius: 18px; background: rgba(239,68,68,0.16); color: #FCA5A5; }
      .perm-btns { display: flex; gap: 18px; }
      .p-no, .p-yes { flex: 1; display: flex; align-items: center; justify-content: center; gap: 10px; padding: 20px; border-radius: 18px; font-size: 28px; font-weight: 800; }
      .p-no { background: rgba(255,255,255,0.08); color: #FCA5A5; }
      .p-yes { background: #22C55E; color: #FFFDF8; }

      .m-grid { width: 888px; display: grid; grid-template-columns: repeat(3, 1fr); gap: 18px; }
      .m-box { width: auto; min-height: 320px; padding: 34px 20px; display: flex; flex-direction: column; align-items: center; justify-content: center; gap: 14px; text-align: center; }
      .m-box img { width: 64px; height: 64px; }
      .m-box b { font-size: 32px; }
      .m-box span { font-size: 24px; color: #71717A; font-weight: 600; }
      .gh-big { width: 78px; height: 78px; }
      .gh-name { font-size: 48px; font-weight: 800; }
    """

    custom_js = f"""
      // Beat 1 continuous 0-1.45s motion (fixes R01 hook_motion_delta)
      tl.fromTo("#b1win", {{ y: 42, scale: 0.90, opacity: 0.75 }}, {{ y: 0, scale: 1, opacity: 1, duration: 0.34, ease: "back.out(1.5)" }}, 0.02);
      tl.fromTo("#b1prog", {{ scaleX: 0.08 }}, {{ scaleX: 1, duration: 1.35, ease: "power1.inOut" }}, 0.05);
      tl.to("#b1pulse", {{ scale: 1.25, opacity: 0.7, duration: 0.7, repeat: 1, yoyo: true }}, 0.05);
      tl.fromTo("#b1c1", {{ x: -45, y: 12, opacity: 0.6 }}, {{ x: 0, y: -8, opacity: 1, duration: 0.85, ease: "sine.inOut" }}, 0.12);
      tl.fromTo("#b1c2", {{ x: 45, y: -12, opacity: 0.6 }}, {{ x: 0, y: 8, opacity: 1, duration: 0.85, ease: "sine.inOut" }}, 0.22);

      // Snappy beat entrances (opacity 0.8 -> 1 in 0.15s prevents dim mid-cut frames)
      tl.fromTo("#b2card", {{ y: 24, scale: 0.94, opacity: 0.8 }}, {{ y: 0, scale: 1, opacity: 1, duration: 0.24, ease: "back.out(1.6)" }}, {s[1]});
      tl.fromTo("#b3card", {{ y: 24, scale: 0.95, opacity: 0.8 }}, {{ y: 0, scale: 1, opacity: 1, duration: 0.24 }}, {s[2]});
      tl.fromTo("#b4card", {{ y: 24, opacity: 0.8 }}, {{ y: 0, opacity: 1, duration: 0.22 }}, {s[3]});
      tl.fromTo("#b5card", {{ y: 24, opacity: 0.8 }}, {{ y: 0, opacity: 1, duration: 0.22 }}, {s[4]});
      tl.fromTo("#b6card", {{ y: 24, opacity: 0.8 }}, {{ y: 0, opacity: 1, duration: 0.22 }}, {s[5]});
      tl.fromTo("#b7card", {{ y: 24, opacity: 0.8 }}, {{ y: 0, opacity: 1, duration: 0.22 }}, {s[6]});
      tl.fromTo("#b8card", {{ y: 24, opacity: 0.8 }}, {{ y: 0, opacity: 1, duration: 0.22 }}, {s[7]});
      tl.fromTo("#b8btn", {{ scale: 0.92 }}, {{ scale: 1.06, duration: 0.3, repeat: 1, yoyo: true }}, {s[7] + 0.25});
      tl.fromTo("#b9card", {{ y: 24, opacity: 0.8 }}, {{ y: 0, opacity: 1, duration: 0.22 }}, {s[8]});
      tl.fromTo("#b10card", {{ y: 24, opacity: 0.8 }}, {{ y: 0, opacity: 1, duration: 0.22 }}, {s[9]});
      tl.fromTo("#b10yes", {{ scale: 0.94 }}, {{ scale: 1.06, duration: 0.3, repeat: 1, yoyo: true }}, {s[9] + 0.2});
      tl.fromTo("#b11card", {{ y: 24, opacity: 0.8 }}, {{ y: 0, opacity: 1, duration: 0.22 }}, {s[10]});
      tl.fromTo(".m-box", {{ y: 22, scale: 0.94, opacity: 0.8 }}, {{ y: 0, scale: 1, opacity: 1, duration: 0.24, stagger: 0.08 }}, {s[11]});
      tl.fromTo("#b13card", {{ y: 24, scale: 0.94, opacity: 0.8 }}, {{ y: 0, scale: 1, opacity: 1, duration: 0.24 }}, {s[12]});
      tl.fromTo("#b15phone", {{ y: 40, scale: 0.93, opacity: 0.8 }}, {{ y: 0, scale: 1, opacity: 1, duration: 0.32, ease: "back.out(1.5)" }}, {s[13]});
      tl.fromTo("#b15cta", {{ scale: 0.88, opacity: 0.8 }}, {{ scale: 1, opacity: 1, duration: 0.24, ease: "back.out(2)" }}, {s[13] + 0.14});
    """

    sfx_events = [
        ("sfx1", "assets/sfx/whoosh-fast-soft.wav", 0.03, 0.32),
        ("sfx2", "assets/sfx/pop-medium-in.wav", s[1], 0.32),
        ("sfx3", "assets/sfx/swish-soft.wav", s[2], 0.28),
        ("sfx4", "assets/sfx/click-button-firm.wav", s[3], 0.30),
        ("sfx5", "assets/sfx/pop-small-in.wav", s[4], 0.28),
        ("sfx6", "assets/sfx/keyboard-return-firm.wav", s[5], 0.30),
        ("sfx7", "assets/sfx/impact-deep-firm.wav", s[6], 0.30),
        ("sfx8", "assets/sfx/click-button-soft.wav", s[7], 0.28),
        ("sfx9", "assets/sfx/pop-medium-in.wav", s[8], 0.28),
        ("sfx10", "assets/sfx/notification-alert-soft.wav", s[9], 0.30),
        ("sfx11", "assets/sfx/swish-medium.wav", s[10], 0.28),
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
