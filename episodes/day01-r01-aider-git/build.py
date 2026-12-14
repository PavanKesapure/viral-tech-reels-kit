#!/usr/bin/env python3
"""Day 1 Reel 1: Aider (Aider-AI/aider) — 15-beat high-motion reel."""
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
        # 01: Stop copy-pasting from ChatGPT.
        (
            "surf-coral",
            "point_up",
            'Stop copy-pasting from <span class="hl">ChatGPT.</span>',
            """
            <div class="b1-stage">
              <div class="b1-orbit" id="b1orbit"></div>
              <div class="b1-card" id="b1card">
                <div class="b1-top"><img class="ico-w" src="assets/icons/terminal.svg" alt=""/><span>zsh &mdash; ~/repo</span></div>
                <div class="b1-cmd">$ aider --model claude-3.7</div>
                <div class="b1-sub">Repo map loaded: 42 files &middot; Git ready</div>
              </div>
              <div class="chip c-l" id="b1c1" data-layout-allow-overlap><img src="assets/logos/claude-ai-icon.svg" alt=""/>Claude</div>
              <div class="chip c-r" id="b1c2" data-layout-allow-overlap><img src="assets/logos/openai.svg" alt=""/>OpenAI</div>
              <div class="b1-pills">
                <span id="b1p1"><img class="ico-w" src="assets/icons/git-merge.svg" alt=""/>Auto-Git</span>
                <span id="b1p2"><img class="ico-w" src="assets/icons/file-code.svg" alt=""/>Multi-File</span>
                <span id="b1p3"><img class="ico-w" src="assets/icons/check.svg" alt=""/>Tests</span>
              </div>
            </div>""",
        ),
        # 02: Meet Aider.
        (
            "surf-coral",
            "shocked",
            'Meet <span class="hl">Aider.</span>',
            """
            <div class="ui-card b2-card" id="b2card">
              <div class="b2-head">
                <div class="b2-repo"><img src="assets/logos/github_light.svg" alt=""/><span>Aider-AI / <b>aider</b></span></div>
                <div class="b2-badge" id="b2hot"><img class="ico-w" src="assets/icons/flame.svg" alt=""/>OPEN SOURCE</div>
              </div>
              <div class="b2-big">
                <div class="b2-star" id="b2star"><img src="assets/icons/star.svg" alt=""/></div>
                <div class="b2-num" id="b2num">31,400+</div>
              </div>
              <div class="b2-meta">
                <span><img class="ico-d" src="assets/icons/git-merge.svg" alt=""/>15B+ tokens/wk</span>
                <span class="b2-lic">Apache-2.0</span>
              </div>
            </div>""",
        ),
        # 03: Chatbots forget your codebase.
        (
            "surf-cream",
            "thinking",
            'Chatbots <span class="hl">forget</span> your codebase.',
            """
            <div class="ui-card b3-card" id="b3card">
              <div class="b3-row bad" id="b3r1">
                <img class="ico-r" src="assets/icons/circle-x.svg" alt=""/>
                <div><b>Web Chat</b><span>Paste file 1... paste file 2... context lost!</span></div>
              </div>
              <div class="b3-vs">VS</div>
              <div class="b3-row good" id="b3r2">
                <img class="ico-g" src="assets/icons/zap.svg" alt=""/>
                <div><b>Aider Repo Map</b><span>Tree-sitter index of every symbol &amp; call</span></div>
              </div>
            </div>""",
        ),
        # 04: Aider maps your entire repo.
        (
            "surf-dark",
            "explain",
            'Aider maps your <span class="hl">entire repo.</span>',
            """
            <div class="dark-card b4-card" id="b4card">
              <div class="b4-hdr"><img class="ico-o" src="assets/icons/folder.svg" alt=""/><span>AST Repo Map &middot; 148 symbols</span></div>
              <div class="b4-tree">
                <div class="b4-node" id="b4n1"><img class="ico-w" src="assets/icons/file-code.svg" alt=""/><span>src/api/routes.py</span><em>indexed</em></div>
                <div class="b4-node" id="b4n2"><img class="ico-w" src="assets/icons/lock.svg" alt=""/><span>src/auth/jwt.py</span><em>linked</em></div>
                <div class="b4-node" id="b4n3"><img class="ico-w" src="assets/icons/shield-check.svg" alt=""/><span>tests/test_rate.py</span><em>linked</em></div>
              </div>
            </div>""",
        ),
        # 05: edits multiple files
        (
            "surf-dark",
            "explain",
            'edits <span class="hl">multiple files</span>',
            """
            <div class="b5-stack">
              <div class="dark-card b5-diff" id="b5d1">
                <div class="b5-f"><img class="ico-o" src="assets/icons/file-code.svg" alt=""/>routes.py</div>
                <div class="b5-add">+ @rate_limit(100, per="min")</div>
              </div>
              <div class="dark-card b5-diff" id="b5d2">
                <div class="b5-f"><img class="ico-o" src="assets/icons/database.svg" alt=""/>redis_store.py</div>
                <div class="b5-add">+ await redis.incr(key)</div>
              </div>
              <div class="dark-card b5-diff" id="b5d3">
                <div class="b5-f"><img class="ico-o" src="assets/icons/check.svg" alt=""/>test_rate.py</div>
                <div class="b5-add">+ assert resp.status == 429</div>
              </div>
            </div>""",
        ),
        # 06: in one prompt,
        (
            "surf-cream",
            "point_up",
            'in <span class="hl">one prompt,</span>',
            """
            <div class="ui-card b6-card" id="b6card">
              <div class="b6-bar"><img class="ico-d" src="assets/icons/terminal.svg" alt=""/><span>aider &gt; prompt</span></div>
              <div class="b6-prompt" id="b6txt">&ldquo;Add Redis rate limiting to /v1/chat and write pytest coverage.&rdquo;</div>
              <div class="b6-foot"><span class="b6-go" id="b6go"><img class="ico-w" src="assets/icons/sparkles.svg" alt=""/>Applied to 3 files in 4.2s</span></div>
            </div>""",
        ),
        # 07: auto-commits to Git.
        (
            "surf-cream",
            "celebrate",
            'auto-commits to <span class="hl">Git.</span>',
            """
            <div class="ui-card b7-card" id="b7card">
              <div class="b7-hdr"><img class="ico-d" src="assets/icons/git-merge.svg" alt=""/><span>git log --oneline</span></div>
              <div class="b7-c" id="b7c1"><b>a94f21c</b><span>feat: add redis sliding-window rate limit</span></div>
              <div class="b7-c" id="b7c2"><b>3d18e09</b><span>test: verify 429 burst handling</span></div>
              <div class="b7-undo"><img class="ico-d" src="assets/icons/refresh-cw.svg" alt=""/>/undo reverts cleanly in 1 command</div>
            </div>""",
        ),
        # 08: Runs your tests
        (
            "surf-dark",
            "explain",
            'Runs your <span class="hl">tests</span>',
            """
            <div class="dark-card b8-card" id="b8card">
              <div class="b8-top"><img class="ico-g" src="assets/icons/terminal.svg" alt=""/><span>aider /test pytest</span></div>
              <div class="b8-bar"><div class="b8-fill" id="b8fill"></div></div>
              <div class="b8-res" id="b8res"><img class="ico-g" src="assets/icons/check.svg" alt=""/><span>18 passed in 1.42s</span></div>
            </div>""",
        ),
        # 09: and fixes its own bugs.
        (
            "surf-dark",
            "thinking",
            'and fixes its <span class="hl">own bugs.</span>',
            """
            <div class="dark-card b9-card" id="b9card">
              <div class="b9-step err" id="b9s1"><img class="ico-r" src="assets/icons/bug.svg" alt=""/><span>1. TypeError caught in test_rate.py</span></div>
              <div class="b9-step fix" id="b9s2"><img class="ico-o" src="assets/icons/sliders-horizontal.svg" alt=""/><span>2. Aider patches async await mismatch</span></div>
              <div class="b9-step ok" id="b9s3"><img class="ico-g" src="assets/icons/shield-check.svg" alt=""/><span>3. Re-runs pytest &rarr; All green</span></div>
            </div>""",
        ),
        # 10: Works with Claude,
        (
            "surf-coral",
            "point_up",
            'Works with <span class="hl">Claude,</span>',
            """
            <div class="ui-card b10-card" id="b10card">
              <div class="b10-row active" id="b10r1">
                <img src="assets/logos/claude-ai-icon.svg" alt=""/>
                <div><b>Claude 3.7 Sonnet</b><span>Best for multi-file refactors</span></div>
                <span class="b10-tag">ACTIVE</span>
              </div>
              <div class="b10-row" id="b10r2">
                <img src="assets/logos/openai.svg" alt=""/>
                <div><b>GPT-4o / o3-mini</b><span>Fast reasoning &amp; diffs</span></div>
              </div>
            </div>""",
        ),
        # 11: DeepSeek, or local Ollama.
        (
            "surf-cream",
            "point_up",
            'DeepSeek, or <span class="hl">local Ollama.</span>',
            """
            <div class="b11-grid">
              <div class="ui-card b11-m" id="b11m1"><img src="assets/logos/python.svg" alt=""/><b>DeepSeek R1</b><span>Low cost</span></div>
              <div class="ui-card b11-m" id="b11m2"><img src="assets/logos/gemini.svg" alt=""/><b>Gemini 2.5</b><span>1M context</span></div>
              <div class="ui-card b11-m" id="b11m3"><img src="assets/icons/cpu.svg" alt=""/><b>Ollama Local</b><span>100% offline</span></div>
            </div>""",
        ),
        # 12: Zero vendor lock-in.
        (
            "surf-dark",
            "shocked",
            'Zero <span class="hl">vendor lock-in.</span>',
            """
            <div class="dark-card b12-card" id="b12card">
              <div class="b12-big" id="b12big">$0</div>
              <div class="b12-sub">Subscription Markup</div>
              <div class="b12-row"><img class="ico-g" src="assets/icons/lock.svg" alt=""/><span>Bring your own API key or run local</span></div>
            </div>""",
        ),
        # 13: One pip install.
        (
            "surf-coral",
            "explain",
            'One <span class="hl">pip install.</span>',
            """
            <div class="dark-card b13-term" id="b13card">
              <div class="b13-dots"><i></i><i></i><i></i></div>
              <div class="b13-line" id="b13l1">$ pip install aider-chat</div>
              <div class="b13-line" id="b13l2">$ aider --sonnet</div>
              <div class="b13-ready" id="b13rdy"><img class="ico-g" src="assets/icons/rocket.svg" alt=""/>Ready in 10 seconds</div>
            </div>""",
        ),
        # 14: Free. Open source.
        (
            "surf-cream",
            "celebrate",
            'Free. <span class="hl">Open source.</span>',
            """
            <div class="ui-card b14-card" id="b14card">
              <img class="b14-gh" src="assets/logos/github_light.svg" alt=""/>
              <div class="b14-title">Aider-AI / aider</div>
              <div class="b14-pills">
                <span><img class="ico-d" src="assets/icons/star.svg" alt=""/>31K+ Stars</span>
                <span><img class="ico-d" src="assets/icons/git-merge.svg" alt=""/>Apache-2.0</span>
                <span><img class="ico-d" src="assets/icons/globe.svg" alt=""/>aider.chat</span>
              </div>
            </div>""",
        ),
        # 15: Comment AIDER — I'll DM you the repo.
        (
            "surf-dark",
            "celebrate",
            'Comment <span class="hl">&ldquo;AIDER&rdquo;</span>',
            reel_shell.ios_dm_cta_html(
                msg="here&rsquo;s the Aider GitHub link",
                link_title="Aider-AI / aider",
                link_sub="github.com/Aider-AI/aider &middot; AI pair programming in terminal",
                keyword="AIDER",
            ),
        ),
    ]

    extra_css = """
      .ico-w { width: 28px; height: 28px; filter: brightness(0) invert(1); flex: none; }
      .ico-d { width: 26px; height: 26px; flex: none; }
      .ico-o { width: 28px; height: 28px; filter: invert(53%) sepia(56%) saturate(1352%) hue-rotate(334deg) brightness(91%) contrast(91%); flex: none; }
      .ico-g { width: 28px; height: 28px; filter: invert(64%) sepia(52%) saturate(585%) hue-rotate(96deg) brightness(92%) contrast(92%); flex: none; }
      .ico-r { width: 28px; height: 28px; filter: invert(32%) sepia(93%) saturate(3012%) hue-rotate(347deg) brightness(90%) contrast(96%); flex: none; }

      .b1-stage { position: relative; width: 888px; height: 470px; display: flex; flex-direction: column; align-items: center; justify-content: center; gap: 22px; }
      .b1-orbit { position: absolute; width: 410px; height: 410px; border-radius: 50%; border: 3px dashed rgba(255,253,248,0.34); pointer-events: none; }
      .b1-card { width: 780px; background: #141418; border-radius: 30px; padding: 30px 36px; color: #FFFDF8; box-shadow: 0 28px 60px rgba(0,0,0,0.28); border: 2px solid rgba(255,255,255,0.12); z-index: 2; }
      .b1-top { display: flex; align-items: center; gap: 12px; font-size: 24px; color: #A1A1AA; margin-bottom: 14px; font-family: "Mono", monospace; }
      .b1-cmd { font-family: "Mono", monospace; font-size: 38px; font-weight: 700; color: #4ADE80; }
      .b1-sub { margin-top: 12px; font-size: 24px; color: #D4D4D8; }
      .chip { position: absolute; display: flex; align-items: center; gap: 10px; padding: 12px 22px; background: #FFFDF8; color: #141414; border-radius: 999px; font-size: 25px; font-weight: 700; box-shadow: 0 14px 30px rgba(0,0,0,0.2); z-index: 3; }
      .chip img { width: 28px; height: 28px; }
      .c-l { top: 18px; left: 26px; }
      .c-r { top: 22px; right: 26px; }
      .b1-pills { display: flex; gap: 14px; z-index: 2; }
      .b1-pills span { display: inline-flex; align-items: center; gap: 10px; padding: 12px 22px; border-radius: 999px; background: #1C1C21; color: #FFFDF8; font-size: 25px; font-weight: 700; }

      .b2-card { padding: 38px 42px; display: flex; flex-direction: column; gap: 22px; }
      .b2-head { display: flex; align-items: center; justify-content: space-between; }
      .b2-repo { display: flex; align-items: center; gap: 14px; font-size: 34px; }
      .b2-repo img { width: 42px; height: 42px; }
      .b2-badge { display: inline-flex; align-items: center; gap: 8px; padding: 10px 18px; border-radius: 999px; background: #141414; color: #FFFDF8; font-size: 22px; font-weight: 800; }
      .b2-big { display: flex; align-items: center; gap: 22px; }
      .b2-star { width: 88px; height: 88px; border-radius: 24px; background: #D9684B; display: grid; place-items: center; }
      .b2-star img { width: 46px; height: 46px; filter: brightness(0) invert(1); }
      .b2-num { font-family: "Condensed", sans-serif; font-size: 112px; font-weight: 800; line-height: 0.95; color: #141414; }
      .b2-meta { display: flex; justify-content: space-between; align-items: center; font-size: 26px; color: #52525B; font-weight: 600; }
      .b2-meta span { display: inline-flex; align-items: center; gap: 10px; }
      .b2-lic { padding: 8px 18px; border-radius: 999px; background: #F4EFE4; color: #141414; }

      .b3-card { padding: 34px 36px; display: flex; flex-direction: column; gap: 18px; }
      .b3-row { display: flex; align-items: center; gap: 20px; padding: 22px 24px; border-radius: 22px; }
      .b3-row.bad { background: #FEF2F2; border: 2px solid #FECACA; }
      .b3-row.good { background: #ECFDF5; border: 2px solid #A7F3D0; }
      .b3-row b { display: block; font-size: 32px; color: #141414; }
      .b3-row span { font-size: 24px; color: #52525B; }
      .b3-vs { text-align: center; font-weight: 800; font-size: 24px; color: #A1A1AA; letter-spacing: 0.1em; }

      .b4-card { padding: 34px 38px; display: flex; flex-direction: column; gap: 20px; }
      .b4-hdr { display: flex; align-items: center; gap: 14px; font-size: 28px; font-weight: 700; color: #E4E4E7; }
      .b4-tree { display: flex; flex-direction: column; gap: 14px; }
      .b4-node { display: flex; align-items: center; gap: 16px; padding: 18px 22px; border-radius: 18px; background: rgba(255,255,255,0.06); font-family: "Mono", monospace; font-size: 26px; }
      .b4-node em { margin-left: auto; font-style: normal; font-size: 21px; padding: 6px 14px; border-radius: 999px; background: rgba(217,104,75,0.22); color: #FDBA74; }

      .b5-stack { width: 888px; display: flex; flex-direction: column; gap: 16px; }
      .b5-diff { width: 888px; padding: 22px 30px; display: flex; flex-direction: column; gap: 8px; }
      .b5-f { display: flex; align-items: center; gap: 12px; font-family: "Mono", monospace; font-size: 25px; color: #A1A1AA; }
      .b5-add { font-family: "Mono", monospace; font-size: 28px; font-weight: 700; color: #4ADE80; }

      .b6-card { padding: 36px 40px; display: flex; flex-direction: column; gap: 22px; }
      .b6-bar { display: flex; align-items: center; gap: 12px; font-family: "Mono", monospace; font-size: 25px; color: #71717A; }
      .b6-prompt { font-size: 36px; font-weight: 700; line-height: 1.25; color: #141414; }
      .b6-go { display: inline-flex; align-items: center; gap: 12px; padding: 14px 26px; border-radius: 999px; background: #D9684B; color: #FFFDF8; font-size: 26px; font-weight: 700; }

      .b7-card { padding: 34px 38px; display: flex; flex-direction: column; gap: 16px; }
      .b7-hdr { display: flex; align-items: center; gap: 12px; font-family: "Mono", monospace; font-size: 26px; font-weight: 700; }
      .b7-c { display: flex; align-items: center; gap: 16px; padding: 18px 22px; border-radius: 18px; background: #F4EFE4; font-size: 25px; }
      .b7-c b { font-family: "Mono", monospace; color: #D9684B; }
      .b7-undo { display: flex; align-items: center; gap: 10px; font-size: 24px; color: #52525B; font-weight: 600; margin-top: 4px; }

      .b8-card { padding: 40px 42px; display: flex; flex-direction: column; gap: 24px; }
      .b8-top { display: flex; align-items: center; gap: 14px; font-family: "Mono", monospace; font-size: 30px; }
      .b8-bar { width: 100%; height: 26px; border-radius: 999px; background: rgba(255,255,255,0.12); overflow: hidden; }
      .b8-fill { width: 100%; height: 100%; background: linear-gradient(90deg, #22C55E, #4ADE80); transform-origin: left center; }
      .b8-res { display: flex; align-items: center; gap: 14px; font-size: 34px; font-weight: 800; color: #4ADE80; }

      .b9-card { padding: 32px 36px; display: flex; flex-direction: column; gap: 16px; }
      .b9-step { display: flex; align-items: center; gap: 16px; padding: 20px 24px; border-radius: 18px; font-size: 27px; font-weight: 700; }
      .b9-step.err { background: rgba(239,68,68,0.16); color: #FCA5A5; }
      .b9-step.fix { background: rgba(217,104,75,0.22); color: #FDBA74; }
      .b9-step.ok { background: rgba(34,197,94,0.18); color: #86EFAC; }

      .b10-card { padding: 32px 36px; display: flex; flex-direction: column; gap: 18px; }
      .b10-row { display: flex; align-items: center; gap: 20px; padding: 22px 24px; border-radius: 22px; background: #F4EFE4; }
      .b10-row.active { background: #141414; color: #FFFDF8; }
      .b10-row img { width: 46px; height: 46px; }
      .b10-row b { display: block; font-size: 32px; }
      .b10-row span { font-size: 23px; opacity: 0.8; }
      .b10-tag { margin-left: auto; padding: 8px 16px; border-radius: 999px; background: #D9684B; color: #FFFDF8; font-size: 20px; font-weight: 800; }

      .b11-grid { width: 888px; display: grid; grid-template-columns: repeat(3, 1fr); gap: 18px; }
      .b11-m { width: auto; padding: 32px 20px; display: flex; flex-direction: column; align-items: center; text-align: center; gap: 14px; }
      .b11-m img { width: 58px; height: 58px; }
      .b11-m b { font-size: 30px; }
      .b11-m span { font-size: 23px; color: #71717A; font-weight: 600; }

      .b12-card { padding: 44px 40px; text-align: center; display: flex; flex-direction: column; align-items: center; gap: 14px; }
      .b12-big { font-family: "Condensed", sans-serif; font-size: 132px; font-weight: 800; line-height: 0.9; color: #4ADE80; }
      .b12-sub { font-size: 34px; font-weight: 700; color: #FFFDF8; }
      .b12-row { display: flex; align-items: center; gap: 12px; font-size: 26px; color: #A1A1AA; margin-top: 8px; }

      .b13-term { padding: 34px 38px; display: flex; flex-direction: column; gap: 18px; font-family: "Mono", monospace; }
      .b13-dots { display: flex; gap: 10px; }
      .b13-dots i { width: 16px; height: 16px; border-radius: 50%; background: #3F3F46; }
      .b13-line { font-size: 32px; font-weight: 700; color: #FFFDF8; }
      .b13-ready { display: inline-flex; align-items: center; gap: 12px; font-family: "Sans", sans-serif; font-size: 28px; font-weight: 700; color: #4ADE80; }

      .b14-card { padding: 40px 38px; display: flex; flex-direction: column; align-items: center; gap: 18px; text-align: center; }
      .b14-gh { width: 72px; height: 72px; }
      .b14-title { font-size: 46px; font-weight: 800; color: #141414; }
      .b14-pills { display: flex; gap: 14px; flex-wrap: wrap; justify-content: center; }
      .b14-pills span { display: inline-flex; align-items: center; gap: 8px; padding: 12px 20px; border-radius: 999px; background: #F4EFE4; font-size: 24px; font-weight: 700; }
    """

    custom_js = f"""
      tl.fromTo("#b1card", {{ y: 40, scale: 0.9, opacity: 0 }}, {{ y: 0, scale: 1, opacity: 1, duration: 0.36, ease: "back.out(1.6)" }}, {s[0]});
      tl.to("#b1orbit", {{ rotation: 360, duration: 18, ease: "none", repeat: -1 }}, {s[0]});
      tl.fromTo("#b1c1", {{ x: -40, opacity: 0 }}, {{ x: 0, opacity: 1, duration: 0.3, ease: "back.out(1.8)" }}, {s[0] + 0.14});
      tl.fromTo("#b1c2", {{ x: 40, opacity: 0 }}, {{ x: 0, opacity: 1, duration: 0.3, ease: "back.out(1.8)" }}, {s[0] + 0.22});
      tl.fromTo(["#b1p1", "#b1p2", "#b1p3"], {{ y: 18, opacity: 0 }}, {{ y: 0, opacity: 1, duration: 0.25, stagger: 0.08 }}, {s[0] + 0.28});

      tl.fromTo("#b2card", {{ y: 36, scale: 0.92, opacity: 0 }}, {{ y: 0, scale: 1, opacity: 1, duration: 0.34, ease: "back.out(1.5)" }}, {s[1]});
      tl.fromTo("#b2star", {{ rotation: -25, scale: 0.6 }}, {{ rotation: 0, scale: 1, duration: 0.38, ease: "back.out(2)" }}, {s[1] + 0.1});

      tl.fromTo("#b3card", {{ y: 30, opacity: 0 }}, {{ y: 0, opacity: 1, duration: 0.3 }}, {s[2]});
      tl.fromTo(["#b3r1", "#b3r2"], {{ x: -24, opacity: 0 }}, {{ x: 0, opacity: 1, duration: 0.28, stagger: 0.14 }}, {s[2] + 0.08});

      tl.fromTo("#b4card", {{ y: 30, opacity: 0 }}, {{ y: 0, opacity: 1, duration: 0.3 }}, {s[3]});
      tl.fromTo(["#b4n1", "#b4n2", "#b4n3"], {{ x: -26, opacity: 0 }}, {{ x: 0, opacity: 1, duration: 0.24, stagger: 0.1 }}, {s[3] + 0.08});

      tl.fromTo(["#b5d1", "#b5d2", "#b5d3"], {{ x: 36, opacity: 0 }}, {{ x: 0, opacity: 1, duration: 0.26, stagger: 0.1, ease: "power3.out" }}, {s[4]});
      tl.fromTo("#b6card", {{ y: 30, opacity: 0 }}, {{ y: 0, opacity: 1, duration: 0.3 }}, {s[5]});
      tl.fromTo("#b6go", {{ scale: 0.88, opacity: 0 }}, {{ scale: 1, opacity: 1, duration: 0.28, ease: "back.out(1.7)" }}, {s[5] + 0.18});

      tl.fromTo("#b7card", {{ y: 30, opacity: 0 }}, {{ y: 0, opacity: 1, duration: 0.3 }}, {s[6]});
      tl.fromTo(["#b7c1", "#b7c2"], {{ y: 18, opacity: 0 }}, {{ y: 0, opacity: 1, duration: 0.25, stagger: 0.12 }}, {s[6] + 0.1});

      tl.fromTo("#b8card", {{ y: 30, opacity: 0 }}, {{ y: 0, opacity: 1, duration: 0.3 }}, {s[7]});
      tl.fromTo("#b8fill", {{ scaleX: 0 }}, {{ scaleX: 1, duration: 0.7, ease: "power2.out" }}, {s[7] + 0.08});

      tl.fromTo("#b9card", {{ y: 28, opacity: 0 }}, {{ y: 0, opacity: 1, duration: 0.28 }}, {s[8]});
      tl.fromTo(["#b9s1", "#b9s2", "#b9s3"], {{ x: -24, opacity: 0 }}, {{ x: 0, opacity: 1, duration: 0.25, stagger: 0.12 }}, {s[8] + 0.08});

      tl.fromTo("#b10card", {{ y: 30, opacity: 0 }}, {{ y: 0, opacity: 1, duration: 0.3 }}, {s[9]});
      tl.fromTo(["#b11m1", "#b11m2", "#b11m3"], {{ y: 28, scale: 0.9, opacity: 0 }}, {{ y: 0, scale: 1, opacity: 1, duration: 0.28, stagger: 0.09, ease: "back.out(1.6)" }}, {s[10]});
      tl.fromTo("#b12card", {{ scale: 0.88, opacity: 0 }}, {{ scale: 1, scale: 1, opacity: 1, duration: 0.34, ease: "back.out(1.7)" }}, {s[11]});
      tl.fromTo("#b13card", {{ y: 30, opacity: 0 }}, {{ y: 0, opacity: 1, duration: 0.3 }}, {s[12]});
      tl.fromTo(["#b13l1", "#b13l2", "#b13rdy"], {{ y: 14, opacity: 0 }}, {{ y: 0, opacity: 1, duration: 0.22, stagger: 0.12 }}, {s[12] + 0.08});
      tl.fromTo("#b14card", {{ y: 28, scale: 0.94, opacity: 0 }}, {{ y: 0, scale: 1, opacity: 1, duration: 0.32, ease: "back.out(1.6)" }}, {s[13]});
      tl.fromTo("#b15phone", {{ y: 50, scale: 0.92, opacity: 0 }}, {{ y: 0, scale: 1, opacity: 1, duration: 0.38, ease: "back.out(1.5)" }}, {s[14]});
      tl.fromTo("#b15cta", {{ scale: 0.85, opacity: 0 }}, {{ scale: 1, opacity: 1, duration: 0.3, ease: "back.out(2)" }}, {s[14] + 0.18});
    """

    sfx_events = [
        ("sfx1", "assets/sfx/whoosh-fast-soft.wav", 0.04, 0.32),
        ("sfx2", "assets/sfx/pop-medium-in.wav", s[1], 0.32),
        ("sfx3", "assets/sfx/swish-soft.wav", s[2], 0.28),
        ("sfx4", "assets/sfx/click-button-firm.wav", s[3], 0.30),
        ("sfx5", "assets/sfx/pop-small-in.wav", s[4], 0.28),
        ("sfx6", "assets/sfx/keyboard-return-firm.wav", s[5], 0.30),
        ("sfx7", "assets/sfx/pop-medium-in.wav", s[6], 0.30),
        ("sfx8", "assets/sfx/click-button-soft.wav", s[7], 0.28),
        ("sfx9", "assets/sfx/notification-alert-soft.wav", s[8], 0.28),
        ("sfx10", "assets/sfx/whoosh-fast-soft.wav", s[9], 0.28),
        ("sfx11", "assets/sfx/pop-small-in.wav", s[10], 0.28),
        ("sfx12", "assets/sfx/impact-deep-firm.wav", s[11], 0.34),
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
