#!/usr/bin/env python3
"""Day 3 Reel 2 (R08): Crawl4AI (unclecode/crawl4ai) — 15-beat high-motion reel."""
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
        # 01: Stop feeding messy HTML.
        (
            "surf-coral",
            "point_up",
            'Stop feeding <span class="hl">messy HTML.</span>',
            """
            <div class="b1-stage">
              <div class="b1-ring" id="b1ring"></div>
              <div class="b1-hero" id="b1hero">
                <div class="b1-top"><img class="ico-w" src="assets/icons/globe.svg" alt=""/><span>unclecode / <b>crawl4ai</b></span><span class="b1-tag">LLM READY</span></div>
                <div class="b1-cmd">$ crwl https://docs.site -o md</div>
                <div class="b1-meter"><div class="b1-fill" id="b1fill"></div></div>
                <div class="b1-sub"><img class="ico-g" src="assets/icons/zap.svg" alt=""/><span>480 KB HTML &rarr; 4.2 KB clean Markdown</span></div>
              </div>
              <div class="chip cl" id="b1c1" data-layout-allow-overlap><img src="assets/icons/sparkles.svg" alt=""/>-94% Tokens</div>
              <div class="chip cr" id="b1c2" data-layout-allow-overlap><img src="assets/logos/python.svg" alt=""/>Async Python</div>
            </div>""",
        ),
        # 02: Meet Crawl4AI.
        (
            "surf-dark",
            "shocked",
            'Meet <span class="hl">Crawl4AI.</span>',
            """
            <div class="dark-card tall-card" id="b2card">
              <div class="d-hdr"><img class="lg-ico" src="assets/logos/github_dark.svg" alt=""/><span>unclecode / <b>crawl4ai</b></span><span class="tag-org">APACHE-2.0</span></div>
              <div class="big-stat"><img class="stat-ico" src="assets/icons/star.svg" alt=""/><span>38,000+ Stars</span></div>
              <div class="d-step"><img class="ico-g" src="assets/icons/trending-up.svg" alt=""/>#1 open-source AI web crawler</div>
            </div>""",
        ),
        # 03: Old scrapers dump
        (
            "surf-cream",
            "thinking",
            'Old scrapers <span class="hl">dump</span>',
            """
            <div class="ui-card tall-card" id="b3card">
              <div class="row-top"><img class="lg-ico" src="assets/icons/circle-x.svg" alt=""/><span>Raw HTML Bloat</span></div>
              <div class="d-step light"><img class="ico-r" src="assets/icons/bug.svg" alt=""/>&lt;div class="nav-wrap"&gt;&lt;script&gt;...</div>
              <div class="d-step light"><img class="ico-r" src="assets/icons/flame.svg" alt=""/>Cookie banners, ads &amp; tracking junk</div>
            </div>""",
        ),
        # 04: megabytes of noisy HTML
        (
            "surf-dark",
            "explain",
            '<span class="hl">megabytes</span> of noisy HTML',
            """
            <div class="dark-card tall-card" id="b4card">
              <div class="d-hdr"><img class="ico-o" src="assets/icons/chart-bar.svg" alt=""/><span>Payload Size Comparison</span></div>
              <div class="bar-row"><span>Raw HTML</span><div class="bar-trk"><div class="bar-f red" style="width:94%">1.8 MB</div></div></div>
              <div class="bar-row"><span>Crawl4AI</span><div class="bar-trk"><div class="bar-f grn" id="b4bar" style="width:22%">12 KB</div></div></div>
            </div>""",
        ),
        # 05: and burn your tokens.
        (
            "surf-coral",
            "shocked",
            'and <span class="hl">burn</span> your tokens.',
            """
            <div class="ui-card tall-card center-card" id="b5card">
              <div class="big-stat"><img class="stat-ico" src="assets/icons/flame.svg" alt=""/><span>-94% Cost</span></div>
              <div class="sub-grid"><div><img class="ico-d" src="assets/icons/check.svg" alt=""/>Stop paying for &lt;div&gt; noise</div></div>
            </div>""",
        ),
        # 06: Renders full JS,
        (
            "surf-dark",
            "explain",
            'Renders <span class="hl">full JS,</span>',
            """
            <div class="dark-card tall-card" id="b6card">
              <div class="d-hdr"><img class="ico-g" src="assets/icons/globe.svg" alt=""/><span>Headless Playwright Pool</span></div>
              <div class="d-step"><img class="ico-g" src="assets/icons/check.svg" alt=""/>Executes React, Next.js &amp; SPAs</div>
              <div class="d-step"><img class="ico-g" src="assets/icons/check.svg" alt=""/>Handles infinite scroll &amp; lazy loads</div>
            </div>""",
        ),
        # 07: strips the junk,
        (
            "surf-cream",
            "point_up",
            '<span class="hl">strips</span> the junk,',
            """
            <div class="ui-card tall-card" id="b7card">
              <div class="row-top"><img class="lg-ico" src="assets/icons/sliders-horizontal.svg" alt=""/><span>BM25 Content Filter</span></div>
              <div class="d-step light"><img class="ico-g" src="assets/icons/check.svg" alt=""/>Removes navbars, footers &amp; sidebars</div>
              <div class="d-step light"><img class="ico-g" src="assets/icons/check.svg" alt=""/>Keeps only high-signal article body</div>
            </div>""",
        ),
        # 08: outputs clean Markdown
        (
            "surf-dark",
            "celebrate",
            'outputs <span class="hl">clean Markdown</span>',
            """
            <div class="dark-card tall-card" id="b8card">
              <div class="d-hdr"><img class="ico-o" src="assets/icons/file-code.svg" alt=""/><span>fit_markdown</span></div>
              <div class="term-l"># Pricing Tiers\n- Pro: $29/mo\n- Team: $99/mo</div>
              <div class="term-ok"><img class="ico-g" src="assets/icons/circle-check.svg" alt=""/>RAG &amp; citation ready out of the box</div>
            </div>""",
        ),
        # 09: in milliseconds.
        (
            "surf-coral",
            "shocked",
            'in <span class="hl">milliseconds.</span>',
            """
            <div class="ui-card tall-card center-card" id="b9card">
              <div class="big-stat"><img class="stat-ico" src="assets/icons/clock.svg" alt=""/><span>~180 ms</span></div>
              <div class="sub-grid"><div><img class="ico-d" src="assets/icons/zap.svg" alt=""/>Async concurrent crawling</div></div>
            </div>""",
        ),
        # 10: Need tables or prices?
        (
            "surf-cream",
            "thinking",
            'Need <span class="hl">tables or prices?</span>',
            """
            <div class="ui-card tall-card" id="b10card">
              <div class="row-top"><img class="lg-ico" src="assets/icons/database.svg" alt=""/><span>Schema Extraction</span></div>
              <div class="d-step light"><img class="ico-d" src="assets/icons/chart-bar.svg" alt=""/>Product catalogs, docs &amp; pricing grids</div>
              <div class="d-step light"><img class="ico-d" src="assets/icons/code.svg" alt=""/>Maps straight into Python dicts</div>
            </div>""",
        ),
        # 11: Structured JSON output
        (
            "surf-dark",
            "explain",
            'Structured <span class="hl">JSON output</span>',
            """
            <div class="dark-card tall-card" id="b11card">
              <div class="d-hdr"><img class="ico-g" src="assets/icons/code.svg" alt=""/><span>JsonCssExtractionStrategy</span></div>
              <div class="term-l">{"plan": "Pro", "price": 29, "seats": 5}</div>
              <div class="term-ok"><img class="ico-g" src="assets/icons/check.svg" alt=""/>Validated JSON every single run</div>
            </div>""",
        ),
        # 12: with zero CSS selectors.
        (
            "surf-cream",
            "celebrate",
            'with <span class="hl">zero CSS</span> selectors.',
            """
            <div class="ui-card tall-card center-card" id="b12card">
              <div class="big-stat"><img class="stat-ico" src="assets/icons/sparkles.svg" alt=""/><span>Auto-Schema</span></div>
              <div class="sub-grid"><div><img class="ico-d" src="assets/icons/check.svg" alt=""/>LLM generates the extractor once</div></div>
            </div>""",
        ),
        # 13: Runs in Docker or Python.
        (
            "surf-dark",
            "point_up",
            'Runs in <span class="hl">Docker or Python.</span>',
            """
            <div class="m-grid2">
              <div class="dark-card m-box2"><img src="assets/logos/docker.svg" alt=""/><b>Docker API</b><span>REST Server</span></div>
              <div class="dark-card m-box2"><img src="assets/logos/python.svg" alt=""/><b>pip install</b><span>crawl4ai</span></div>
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
              <div class="gh-name">unclecode / crawl4ai</div>
              <div class="sub-grid">
                <div><img class="ico-d" src="assets/icons/star.svg" alt=""/>38K+ Stars</div>
                <div><img class="ico-d" src="assets/icons/shield-check.svg" alt=""/>Apache-2.0</div>
              </div>
            </div>""",
        ),
        # 15: Comment CRAWL — I'll DM the repo.
        (
            "surf-dark",
            "celebrate",
            'Comment <span class="hl">&ldquo;CRAWL&rdquo;</span>',
            reel_shell.ios_dm_cta_html(
                msg="here&rsquo;s the Crawl4AI GitHub link",
                link_title="unclecode / crawl4ai",
                link_sub="github.com/unclecode/crawl4ai &middot; LLM-friendly web crawler",
                keyword="CRAWL",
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
      .b1-tag { margin-left: auto; padding: 6px 14px; border-radius: 999px; background: #22C55E; color: #141414; font-size: 19px; font-weight: 800; }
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
      .term-l { font-family: "Mono", monospace; font-size: 25px; color: #E4E4E7; padding: 18px 22px; background: rgba(255,255,255,0.06); border-radius: 14px; white-space: pre-wrap; }
      .term-ok { display: flex; align-items: center; gap: 12px; font-size: 27px; font-weight: 800; color: #4ADE80; }

      .bar-row { display: flex; align-items: center; gap: 18px; font-size: 26px; font-weight: 700; }
      .bar-row > span { width: 150px; flex: none; }
      .bar-trk { flex: 1; height: 48px; border-radius: 14px; background: rgba(255,255,255,0.1); overflow: hidden; padding: 4px; }
      .bar-f { height: 100%; border-radius: 10px; display: flex; align-items: center; justify-content: flex-end; padding-right: 16px; font-weight: 800; color: #FFFDF8; }
      .bar-f.red { background: #EF4444; }
      .bar-f.grn { background: #22C55E; }

      .m-grid2 { width: 888px; display: grid; grid-template-columns: repeat(2, 1fr); gap: 22px; }
      .m-box2 { width: auto; min-height: 360px; padding: 40px 28px; display: flex; flex-direction: column; align-items: center; justify-content: center; gap: 16px; text-align: center; }
      .m-box2 img { width: 76px; height: 76px; }
      .m-box2 b { font-size: 36px; }
      .m-box2 span { font-size: 25px; color: #A1A1AA; font-weight: 600; }
      .gh-big { width: 78px; height: 78px; }
      .gh-name { font-size: 44px; font-weight: 800; }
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
      tl.fromTo("#b4bar", {{ scaleX: 1.8, transformOrigin: "left center" }}, {{ scaleX: 1, duration: 0.45 }}, {s[3] + 0.1});
      tl.fromTo("#b5card", {{ y: 24, scale: 0.94, opacity: 0.85 }}, {{ y: 0, scale: 1, opacity: 1, duration: 0.22 }}, {s[4]});
      tl.fromTo("#b6card", {{ y: 24, opacity: 0.85 }}, {{ y: 0, opacity: 1, duration: 0.22 }}, {s[5]});
      tl.fromTo("#b7card", {{ y: 24, opacity: 0.85 }}, {{ y: 0, opacity: 1, duration: 0.22 }}, {s[6]});
      tl.fromTo("#b8card", {{ y: 24, opacity: 0.85 }}, {{ y: 0, opacity: 1, duration: 0.22 }}, {s[7]});
      tl.fromTo("#b9card", {{ y: 24, scale: 0.94, opacity: 0.85 }}, {{ y: 0, scale: 1, opacity: 1, duration: 0.22 }}, {s[8]});
      tl.fromTo("#b10card", {{ y: 24, opacity: 0.85 }}, {{ y: 0, opacity: 1, duration: 0.22 }}, {s[9]});
      tl.fromTo("#b11card", {{ y: 24, opacity: 0.85 }}, {{ y: 0, opacity: 1, duration: 0.22 }}, {s[10]});
      tl.fromTo("#b12card", {{ y: 24, scale: 0.94, opacity: 0.85 }}, {{ y: 0, scale: 1, opacity: 1, duration: 0.22 }}, {s[11]});
      tl.fromTo(".m-box2", {{ y: 24, scale: 0.94, opacity: 0.85 }}, {{ y: 0, scale: 1, opacity: 1, duration: 0.22, stagger: 0.08 }}, {s[12]});
      tl.fromTo("#b14card", {{ y: 24, scale: 0.94, opacity: 0.85 }}, {{ y: 0, scale: 1, opacity: 1, duration: 0.22 }}, {s[13]});
      tl.fromTo("#b15phone", {{ y: 38, scale: 0.93, opacity: 0.85 }}, {{ y: 0, scale: 1, opacity: 1, duration: 0.28, ease: "back.out(1.5)" }}, {s[14]});
      tl.fromTo("#b15cta", {{ scale: 0.88, opacity: 0.85 }}, {{ scale: 1, opacity: 1, duration: 0.22, ease: "back.out(2)" }}, {s[14] + 0.14});
    """

    sfx_events = [
        ("sfx1", "assets/sfx/whoosh-fast-soft.wav", 0.03, 0.32),
        ("sfx2", "assets/sfx/impact-deep-firm.wav", s[1], 0.30),
        ("sfx3", "assets/sfx/notification-error-soft.wav", s[2], 0.28),
        ("sfx4", "assets/sfx/pop-medium-in.wav", s[3], 0.30),
        ("sfx5", "assets/sfx/impact-deep-firm.wav", s[4], 0.30),
        ("sfx6", "assets/sfx/click-button-firm.wav", s[5], 0.28),
        ("sfx7", "assets/sfx/swish-soft.wav", s[6], 0.28),
        ("sfx8", "assets/sfx/pop-small-in.wav", s[7], 0.28),
        ("sfx9", "assets/sfx/pop-medium-in.wav", s[8], 0.28),
        ("sfx10", "assets/sfx/click-button-soft.wav", s[9], 0.28),
        ("sfx11", "assets/sfx/keyboard-return-firm.wav", s[10], 0.28),
        ("sfx12", "assets/sfx/pop-small-in.wav", s[11], 0.28),
        ("sfx13", "assets/sfx/swish-medium.wav", s[12], 0.28),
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
