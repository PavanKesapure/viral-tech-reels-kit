#!/usr/bin/env python3
"""Golden example episode: mksglu/context-mode (15 rapid beats + iOS DM CTA)."""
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
        (
            "surf-coral",
            "point_up",
            'Your <span class="hl">AI coding</span> agent',
            """
            <div class="b1-wrap">
              <div class="b1-brand-pill" id="b1p1"><span class="dot"></span>Claude Code &middot; Gemini CLI</div>
              <div class="b1-hero-card" id="b1card">
                <div class="b1-asterisk">*</div>
                <div class="b1-word">Agent<span class="b1-cur" id="b1cur"></span></div>
              </div>
              <div class="b1-row">
                <div class="b1-mini" id="b1p2">Claude Code</div>
                <div class="b1-mini" id="b1p3">Cursor</div>
                <div class="b1-mini" id="b1p4">Copilot CLI</div>
              </div>
            </div>""",
        ),
        (
            "surf-coral",
            "shocked",
            'is burning <span class="hl">tokens.</span>',
            """
            <div class="ui-card b2-card" id="b2card">
              <div class="b2-head">
                <div><div class="b2-eyebrow">CONTEXT WINDOW</div><div class="b2-title">Session Usage</div></div>
                <div class="b2-badge" id="b2badge">94% FULL</div>
              </div>
              <div class="b2-meter-bg"><div class="b2-meter-fill" id="b2fill"></div></div>
              <div class="b2-rows">
                <div class="b2-r"><span>Playwright DOM snapshot</span><b>142 KB</b></div>
                <div class="b2-r"><span>Build &amp; test stdout logs</span><b>89 KB</b></div>
                <div class="b2-r"><span>Full schema file reads</span><b>84 KB</b></div>
              </div>
              <div class="b2-stats">
                <div class="b2-stat"><span class="b2-lbl">Tokens burned</span><span class="b2-val">188,400 <small>/ 200k</small></span></div>
                <div class="b2-stat right"><span class="b2-lbl">Est. waste</span><span class="b2-val hot">$4.82</span></div>
              </div>
            </div>""",
        ),
        (
            "surf-coral",
            "shocked",
            'on giant <span class="hl">logs.</span>',
            """
            <div class="ui-card b3-chat" id="b3card">
              <div class="b3-topbar">
                <div class="b3-avas"><span>AI</span><span>DEV</span></div>
                <div class="b3-cname">agent context &rsaquo;</div>
              </div>
              <div class="b3-msg gray" id="b3m1">
                <div class="b3-tag">RAW TOOL DUMP &middot; 315 KB</div>
                <div class="b3-code">[playwright] &lt;div class="wrapper"&gt;&lt;ul&gt;<br/>&lt;li data-id="9041"&gt;... 4,210 lines<br/>[stderr] stack trace flooding prompt...</div>
              </div>
              <div class="b3-msg blue" id="b3m2">wait... why is it choking??</div>
              <div class="b3-msg gray sm" id="b3m3">Context 94% full &middot; compacting history...</div>
            </div>""",
        ),
        (
            "surf-cream",
            "thinking",
            'Every <span class="hl">tool call</span>',
            """
            <div class="b4-stack">
              <div class="ui-card b4-item" id="b4i1"><span class="b4-ico">R</span><div class="b4-txt"><b>Read(schema.sql)</b><small>Dumped 2,400 lines into prompt</small></div><span class="b4-kb">84 KB</span></div>
              <div class="ui-card b4-item" id="b4i2"><span class="b4-ico">P</span><div class="b4-txt"><b>Playwright(snapshot)</b><small>Full DOM tree serialized</small></div><span class="b4-kb">142 KB</span></div>
              <div class="ui-card b4-item" id="b4i3"><span class="b4-ico">$</span><div class="b4-txt"><b>Bash(npm test)</b><small>Verbose build logs appended</small></div><span class="b4-kb">89 KB</span></div>
              <div class="b4-total" id="b4tot">Total raw bloat: <b>315 KB</b> per turn</div>
            </div>""",
        ),
        (
            "surf-cream",
            "thinking",
            'causes <span class="hl">amnesia.</span>',
            """
            <div class="ui-card b5-card" id="b5card">
              <div class="b5-warn-bar">! CONTEXT COMPACTION TRIGGERED</div>
              <div class="b5-body">
                <div class="b5-row"><span class="b5-x">&times;</span><span>Summarizing &amp; dropping early turns...</span></div>
                <div class="b5-row"><span class="b5-x">&times;</span><span>Forgot edited files: <code>auth.ts</code></span></div>
                <div class="b5-row"><span class="b5-x">&times;</span><span>Re-reading codebase from scratch</span></div>
              </div>
              <div class="b5-foot">Session memory lost &middot; repeating mistakes</div>
              <div class="b5-stamp" id="b5stamp">AMNESIA</div>
            </div>""",
        ),
        (
            "surf-dark",
            "point_up",
            'Until <span class="hl">Context Mode.</span>',
            """
            <div class="dark-card b6-repo" id="b6card">
              <div class="b6-gh-top">
                <svg width="38" height="38" viewBox="0 0 24 24" fill="#F4F1EA"><path d="M12 .5C5.65.5.5 5.65.5 12c0 5.08 3.29 9.39 7.86 10.91.58.11.79-.25.79-.56v-2.17c-3.2.7-3.87-1.36-3.87-1.36-.52-1.33-1.28-1.68-1.28-1.68-1.05-.72.08-.7.08-.7 1.16.08 1.77 1.19 1.77 1.19 1.03 1.76 2.7 1.25 3.36.96.1-.75.4-1.25.73-1.54-2.55-.29-5.24-1.28-5.24-5.68 0-1.25.45-2.28 1.19-3.08-.12-.29-.52-1.46.11-3.04 0 0 .97-.31 3.17 1.18a11 11 0 0 1 5.78 0c2.2-1.49 3.17-1.18 3.17-1.18.63 1.58.23 2.75.11 3.04.74.8 1.19 1.83 1.19 3.08 0 4.41-2.69 5.39-5.26 5.67.41.36.78 1.07.78 2.15v3.19c0 .31.21.68.8.56A11.51 11.51 0 0 0 23.5 12C23.5 5.65 18.35.5 12 .5z"/></svg>
                <span class="b6-owner">mksglu / <b>context-mode</b></span>
              </div>
              <div class="b6-desc">MCP server &amp; local sandbox plugin that cuts AI agent context bloat by <b>98%</b>.</div>
              <div class="b6-tags">
                <span class="b6-tag hot">MCP Server</span><span class="b6-tag">SQLite FTS5</span><span class="b6-tag">MIT</span><span class="b6-tag">0 Telemetry</span>
              </div>
              <div class="b6-cmd"><span>$</span> /plugin install context-mode@context-mode</div>
            </div>""",
        ),
        (
            "surf-dark",
            "point_up",
            'Instead of <span class="hl">dumping</span>',
            """
            <div class="dark-card b7-card" id="b7card">
              <div class="b7-head">TOOL OUTPUT ROUTING</div>
              <div class="b7-row old" id="b7old">
                <div><div class="b7-name">Raw Output Mode</div><div class="b7-sub">315 KB pasted straight into prompt</div></div>
                <div class="b7-pill off">OFF</div>
              </div>
              <div class="b7-row active" id="b7new">
                <div><div class="b7-name">ctx_execute Sandbox</div><div class="b7-sub">Runs locally &middot; returns summary only</div></div>
                <div class="b7-switch" id="b7sw"><i id="b7knob"></i></div>
              </div>
              <svg class="cursor-ptr" id="b7cur" width="48" height="48" viewBox="0 0 24 24"><path d="M5 3l14 8-6 2-3 6z" fill="#FFFDF8" stroke="#141414" stroke-width="1.8" stroke-linejoin="round"/></svg>
            </div>""",
        ),
        (
            "surf-cream",
            "explain",
            'raw outputs <span class="hl">in chat,</span>',
            """
            <div class="ui-card b8-card" id="b8card">
              <div class="b8-node" id="b8n1"><span class="b8-step">1</span><div><b>Tool Runs in Sandbox</b><small>315 KB log stays isolated</small></div></div>
              <div class="b8-pipe"><i id="b8line1"></i></div>
              <div class="b8-node" id="b8n2"><span class="b8-step">2</span><div><b>Indexed in Local DB</b><small>~/.context-mode/index.db</small></div></div>
              <div class="b8-pipe"><i id="b8line2"></i></div>
              <div class="b8-node hi" id="b8n3"><span class="b8-step">3</span><div><b>Clean Summary Returned</b><small>Only 5.4 KB enters context</small></div></div>
            </div>""",
        ),
        (
            "surf-cream",
            "explain",
            'it indexes <span class="hl">locally</span>',
            """
            <div class="ui-card b9-card" id="b9card">
              <div class="b9-head"><div class="b9-db">SQLite FTS5</div><div class="b9-local">100% LOCAL</div></div>
              <div class="b9-query"><span class="b9-qicon">&gt;_</span><span>ctx_search("auth error line 42")</span></div>
              <div class="b9-res">Indexed 4,210 lines &rarr; 3 relevant matches in 4 ms</div>
              <div class="b9-chips">
                <span class="b9-chip" id="b9c1">BM25 Ranking</span><span class="b9-chip" id="b9c2">Porter Stemming</span><span class="b9-chip hot" id="b9c3">0 LLM API Calls</span>
              </div>
            </div>""",
        ),
        (
            "surf-dark",
            "point_up",
            'and shrinks <span class="hl">315 KB</span>',
            """
            <div class="dark-card b10-card" id="b10card">
              <div class="b10-grp"><div class="b10-lbl"><span>Before &middot; Raw Tool Dump</span><b>315 KB</b></div><div class="b10-track"><div class="b10-bar before" id="b10b1"></div></div></div>
              <div class="b10-grp"><div class="b10-lbl"><span>After &middot; Context Mode</span><b class="coral">5.4 KB</b></div><div class="b10-track"><div class="b10-bar after" id="b10b2"></div></div></div>
              <div class="b10-foot">Same exact answers &middot; fraction of the context window</div>
            </div>""",
        ),
        (
            "surf-dark",
            "celebrate",
            'down to <span class="hl">5.4 KB.</span>',
            """
            <div class="b11-stage">
              <div class="b11-confetti" id="b11conf"></div>
              <div class="b11-num" id="b11num">98%</div>
              <div class="b11-cap" id="b11cap">less context window wasted</div>
              <div class="b11-pills"><span id="b11p1">No amnesia</span><span id="b11p2">Faster replies</span><span id="b11p3">Lower token bills</span></div>
            </div>""",
        ),
        (
            "surf-cream",
            "celebrate",
            'Works in <span class="hl">Claude Code,</span>',
            """
            <div class="ui-card b12-card" id="b12card">
              <div class="b12-row" id="b12r1"><span class="b12-chk">&check;</span><div><b>Claude Code</b><small>Native plugin marketplace</small></div></div>
              <div class="b12-row" id="b12r2"><span class="b12-chk">&check;</span><div><b>Gemini CLI &amp; OpenCode</b><small>Drop-in MCP server</small></div></div>
              <div class="b12-row" id="b12r3"><span class="b12-chk">&check;</span><div><b>Cursor &amp; Copilot CLI</b><small>Works across every project</small></div></div>
            </div>""",
        ),
        (
            "surf-cream",
            "point_up",
            'one command <span class="hl">install.</span>',
            """
            <div class="term-card" id="b13card">
              <div class="term-bar"><div class="term-dots"><i></i><i></i><i></i></div><span>claude-code</span><div class="term-copy" id="b13copy">Copy</div></div>
              <div class="term-body">
                <div><span class="tp">$</span> /plugin marketplace add mksglu/context-mode</div>
                <div id="b13l2"><span class="tp">$</span> /plugin install context-mode</div>
                <div class="term-ok" id="b13ok">&check; Context Mode active (local SQLite ready)</div>
              </div>
              <svg class="cursor-ptr" id="b13cur" width="48" height="48" viewBox="0 0 24 24"><path d="M5 3l14 8-6 2-3 6z" fill="#FFFDF8" stroke="#141414" stroke-width="1.8" stroke-linejoin="round"/></svg>
            </div>""",
        ),
        (
            "surf-coral",
            "celebrate",
            'Free. <span class="hl">Open source.</span>',
            """
            <div class="ui-card b14-card" id="b14card">
              <div class="b14-old">Other context wrappers: $20&ndash;$200/mo</div>
              <div class="b14-price" id="b14price">$0</div>
              <div class="b14-sub">100% Local &middot; MIT License &middot; Zero Telemetry</div>
              <div class="b14-repo">github.com/mksglu/context-mode</div>
            </div>""",
        ),
        (
            "surf-lock",
            "point_up",
            'I&rsquo;ll DM you <span class="hl">the link.</span>',
            reel_shell.ios_dm_cta_html(
                handle="@pvntypo",
                date_label="Sunday, December 13",
                msg="here&rsquo;s the GitHub link",
                link_title="github.com/mksglu/context-mode",
                link_sub="Cut AI coding agent token bloat by 98% locally",
                keyword="CONTEXT",
            ),
        ),
    ]

    sfx_events = [
        ("sfx_pop1", "assets/sfx/pop.wav", round(s[1] + 0.04, 3), 0.28),
        ("sfx_pop2", "assets/sfx/pop.wav", round(s[2] + 0.08, 3), 0.26),
        ("sfx_whoosh1", "assets/sfx/whoosh.wav", round(s[3] + 0.02, 3), 0.22),
        ("sfx_thump1", "assets/sfx/thump.wav", round(s[4] + 0.16, 3), 0.30),
        ("sfx_whoosh2", "assets/sfx/whoosh.wav", round(s[5] + 0.02, 3), 0.22),
        ("sfx_click1", "assets/sfx/click.wav", round(s[6] + 0.26, 3), 0.34),
        ("sfx_whoosh3", "assets/sfx/whoosh.wav", round(s[7] + 0.02, 3), 0.22),
        ("sfx_pop3", "assets/sfx/pop.wav", round(s[8] + 0.14, 3), 0.26),
        ("sfx_whoosh4", "assets/sfx/whoosh.wav", round(s[9] + 0.02, 3), 0.22),
        ("sfx_thump2", "assets/sfx/thump.wav", round(s[10] + 0.04, 3), 0.34),
        ("sfx_pop4", "assets/sfx/pop.wav", round(s[11] + 0.10, 3), 0.26),
        ("sfx_click2", "assets/sfx/click.wav", round(s[12] + 0.38, 3), 0.34),
        ("sfx_whoosh5", "assets/sfx/whoosh.wav", round(s[13] + 0.02, 3), 0.22),
        ("sfx_pop5", "assets/sfx/pop.wav", round(s[14] + 0.12, 3), 0.30),
    ]

    extra_css = """
      .b1-wrap { width: 100%; display: flex; flex-direction: column; align-items: center; gap: 28px; margin-top: 48px; }
      .b1-brand-pill { background: rgba(255,253,248,0.20); border: 1.5px solid rgba(255,253,248,0.38); padding: 14px 30px; border-radius: 999px; font-size: 30px; font-weight: 700; display: flex; align-items: center; gap: 14px; }
      .b1-brand-pill .dot { width: 14px; height: 14px; border-radius: 50%; background: #FFFDF8; }
      .b1-hero-card { width: 100%; background: #FFFDF8; color: var(--ink); border-radius: 32px; padding: 88px 48px; display: flex; align-items: center; justify-content: center; gap: 26px; box-shadow: 0 36px 76px rgba(30,14,8,0.26); }
      .b1-asterisk { font-family: "Grotesk", sans-serif; font-size: 152px; font-weight: 700; color: var(--coral); line-height: 0.7; }
      .b1-word { font-family: "Grotesk", sans-serif; font-size: 108px; font-weight: 700; letter-spacing: -0.04em; }
      .b1-cur { display: inline-block; width: 8px; height: 92px; background: var(--ink); margin-left: 10px; vertical-align: -10px; }
      .b1-row { display: flex; gap: 18px; }
      .b1-mini { background: #1C1C21; color: #FFFDF8; padding: 16px 28px; border-radius: 18px; font-size: 28px; font-weight: 700; box-shadow: 0 16px 32px rgba(0,0,0,0.22); }

      .b2-card { padding: 48px; margin-top: 22px; }
      .b2-head { display: flex; justify-content: space-between; align-items: flex-start; }
      .b2-eyebrow { font-size: 24px; font-weight: 700; letter-spacing: 0.08em; color: var(--muted); }
      .b2-title { font-family: "Grotesk", sans-serif; font-size: 58px; font-weight: 700; letter-spacing: -0.03em; margin-top: 6px; }
      .b2-badge { background: #DC2626; color: #FFF; font-size: 28px; font-weight: 800; padding: 12px 24px; border-radius: 999px; }
      .b2-meter-bg { width: 100%; height: 46px; background: #EAE5D9; border-radius: 999px; margin: 34px 0 30px; overflow: hidden; }
      .b2-meter-fill { width: 100%; height: 100%; background: linear-gradient(90deg, #E2603F 0%, #DC2626 100%); border-radius: 999px; transform-origin: left center; }
      .b2-rows { display: flex; flex-direction: column; gap: 16px; padding-bottom: 28px; }
      .b2-r { display: flex; justify-content: space-between; align-items: center; background: #F4F1EA; padding: 16px 22px; border-radius: 16px; font-size: 26px; font-weight: 600; color: #3B372F; }
      .b2-r b { font-family: "Grotesk", sans-serif; color: #DC2626; font-size: 28px; }
      .b2-stats { display: flex; justify-content: space-between; border-top: 1.5px solid #ECE7DB; padding-top: 26px; }
      .b2-lbl { display: block; font-size: 25px; color: var(--muted); font-weight: 600; }
      .b2-val { display: block; font-family: "Grotesk", sans-serif; font-size: 48px; font-weight: 700; margin-top: 6px; }
      .b2-val small { font-size: 27px; color: var(--muted); font-weight: 600; }
      .b2-val.hot { color: #DC2626; }
      .b2-stat.right { text-align: right; }

      .b3-chat { padding: 34px 36px 42px; margin-top: 20px; }
      .b3-topbar { display: flex; flex-direction: column; align-items: center; gap: 10px; padding-bottom: 24px; border-bottom: 1.5px solid #EFEAE0; }
      .b3-avas { display: flex; }
      .b3-avas span { width: 58px; height: 58px; border-radius: 50%; background: #141414; color: #FFFDF8; font-weight: 800; font-size: 22px; display: flex; align-items: center; justify-content: center; border: 3px solid #FFFDF8; }
      .b3-avas span:last-child { background: var(--coral); margin-left: -14px; }
      .b3-cname { font-size: 26px; color: var(--muted); font-weight: 600; }
      .b3-msg { margin-top: 24px; border-radius: 26px; padding: 26px 30px; }
      .b3-msg.gray { background: #ECE8DF; color: var(--ink); max-width: 92%; }
      .b3-msg.gray.sm { font-size: 27px; font-weight: 600; color: #575248; padding: 20px 28px; width: fit-content; }
      .b3-tag { font-family: "Mono", monospace; font-size: 23px; font-weight: 700; color: #DC2626; margin-bottom: 12px; }
      .b3-code { font-family: "Mono", monospace; font-size: 25px; line-height: 1.5; color: #35322C; }
      .b3-msg.blue { background: #1E7CF2; color: #FFF; font-size: 34px; font-weight: 600; width: fit-content; margin-left: auto; padding: 20px 30px; }

      .b4-stack { width: 100%; display: flex; flex-direction: column; gap: 22px; margin-top: 24px; }
      .b4-item { display: flex; align-items: center; gap: 24px; padding: 30px 34px; }
      .b4-ico { width: 72px; height: 72px; border-radius: 20px; background: #141414; color: #FFFDF8; font-family: "Mono", monospace; font-size: 34px; font-weight: 700; display: flex; align-items: center; justify-content: center; flex-shrink: 0; }
      .b4-txt { flex: 1; }
      .b4-txt b { display: block; font-family: "Mono", monospace; font-size: 32px; font-weight: 700; }
      .b4-txt small { display: block; font-size: 25px; color: var(--muted); margin-top: 5px; }
      .b4-kb { background: #FCEAE4; color: #D45F42; font-family: "Grotesk", sans-serif; font-size: 30px; font-weight: 700; padding: 12px 20px; border-radius: 16px; }
      .b4-total { text-align: center; font-size: 30px; color: var(--muted); font-weight: 600; margin-top: 8px; }
      .b4-total b { color: #DC2626; font-family: "Grotesk", sans-serif; font-size: 36px; }

      .b5-card { position: relative; padding: 44px; margin-top: 34px; overflow: visible; }
      .b5-warn-bar { background: #FEF2F2; color: #DC2626; font-family: "Mono", monospace; font-size: 26px; font-weight: 700; padding: 18px 24px; border-radius: 16px; border: 1.5px solid #FECACA; }
      .b5-body { margin-top: 34px; display: flex; flex-direction: column; gap: 26px; }
      .b5-row { display: flex; align-items: center; gap: 20px; font-size: 32px; font-weight: 600; }
      .b5-x { width: 46px; height: 46px; border-radius: 50%; background: #DC2626; color: #FFF; display: flex; align-items: center; justify-content: center; font-weight: 900; font-size: 28px; flex-shrink: 0; }
      .b5-row code { font-family: "Mono", monospace; background: #ECE7DB; padding: 4px 12px; border-radius: 10px; font-size: 28px; }
      .b5-foot { margin-top: 36px; padding-top: 24px; border-top: 1.5px solid #ECE7DB; font-size: 26px; color: var(--muted); font-weight: 600; }
      .b5-stamp { position: absolute; right: 26px; bottom: -28px; background: #DC2626; color: #FFFDF8; font-family: "Grotesk", sans-serif; font-size: 50px; font-weight: 800; letter-spacing: 0.04em; padding: 14px 34px; border-radius: 16px; border: 4px solid #FFFDF8; box-shadow: 0 20px 40px rgba(220,38,38,0.38); }

      .b6-repo { padding: 48px; margin-top: 26px; }
      .b6-gh-top { display: flex; align-items: center; gap: 20px; }
      .b6-owner { font-family: "Mono", monospace; font-size: 38px; color: #C4BEB2; }
      .b6-owner b { color: #FFFDF8; }
      .b6-desc { margin-top: 30px; font-size: 40px; line-height: 1.38; color: #DDD7CB; }
      .b6-desc b { color: var(--coral); }
      .b6-tags { margin-top: 36px; display: flex; flex-wrap: wrap; gap: 14px; }
      .b6-tag { background: #2A2A32; color: #EAE5D9; font-size: 26px; font-weight: 700; padding: 13px 24px; border-radius: 999px; }
      .b6-tag.hot { background: var(--coral); color: #FFFDF8; }
      .b6-cmd { margin-top: 36px; background: #131317; border: 1px solid rgba(255,255,255,0.1); border-radius: 16px; padding: 20px 24px; font-family: "Mono", monospace; font-size: 24px; color: #D7D2C7; }
      .b6-cmd span { color: var(--coral); font-weight: 700; margin-right: 8px; }

      .b7-card { position: relative; padding: 40px; margin-top: 36px; display: flex; flex-direction: column; gap: 26px; }
      .b7-head { font-size: 23px; font-weight: 700; letter-spacing: 0.08em; color: #948E82; }
      .b7-row { display: flex; align-items: center; justify-content: space-between; padding: 30px 32px; border-radius: 24px; background: #26262D; }
      .b7-row.old { opacity: 0.55; text-decoration: line-through; }
      .b7-row.active { background: #2B2220; border: 2px solid var(--coral); }
      .b7-name { font-family: "Grotesk", sans-serif; font-size: 38px; font-weight: 700; }
      .b7-sub { font-size: 25px; color: #ABA59A; margin-top: 5px; }
      .b7-pill.off { background: #3A3A44; color: #AAA; padding: 12px 24px; border-radius: 999px; font-weight: 800; font-size: 24px; }
      .b7-switch { width: 92px; height: 52px; border-radius: 999px; background: var(--coral); padding: 6px; flex-shrink: 0; }
      .b7-switch i { display: block; width: 40px; height: 40px; border-radius: 50%; background: #FFFDF8; }
      #b7cur { right: 62px; bottom: 30px; }

      .b8-card { padding: 42px; margin-top: 20px; display: flex; flex-direction: column; align-items: stretch; }
      .b8-node { display: flex; align-items: center; gap: 24px; background: #F5F2EA; border-radius: 22px; padding: 26px 30px; }
      .b8-node.hi { background: #141414; color: #FFFDF8; }
      .b8-node.hi small { color: #C2BCB0; }
      .b8-step { width: 58px; height: 58px; border-radius: 50%; background: var(--coral); color: #FFF; font-family: "Grotesk", sans-serif; font-size: 30px; font-weight: 800; display: flex; align-items: center; justify-content: center; flex-shrink: 0; }
      .b8-node b { display: block; font-size: 35px; }
      .b8-node small { display: block; font-size: 26px; color: var(--muted); margin-top: 3px; }
      .b8-pipe { width: 6px; height: 38px; background: #E3DDD0; margin-left: 55px; overflow: hidden; }
      .b8-pipe i { display: block; width: 100%; height: 100%; background: var(--coral); transform-origin: top center; }

      .b9-card { padding: 46px; margin-top: 32px; }
      .b9-head { display: flex; justify-content: space-between; align-items: center; }
      .b9-db { font-family: "Grotesk", sans-serif; font-size: 52px; font-weight: 700; letter-spacing: -0.03em; }
      .b9-local { background: #E8F5E9; color: #15803D; font-size: 24px; font-weight: 800; padding: 10px 20px; border-radius: 999px; }
      .b9-query { margin-top: 32px; background: #141414; color: #F5F2EA; font-family: "Mono", monospace; font-size: 28px; padding: 26px 28px; border-radius: 20px; display: flex; align-items: center; gap: 14px; }
      .b9-qicon { color: var(--coral); font-weight: 700; }
      .b9-res { margin-top: 22px; font-size: 27px; font-weight: 600; color: var(--muted); }
      .b9-chips { margin-top: 28px; display: flex; flex-wrap: wrap; gap: 14px; }
      .b9-chip { background: #EFEAE0; color: var(--ink); font-size: 27px; font-weight: 700; padding: 14px 24px; border-radius: 16px; }
      .b9-chip.hot { background: var(--coral); color: #FFFDF8; }

      .b10-card { padding: 48px; margin-top: 36px; display: flex; flex-direction: column; gap: 36px; }
      .b10-lbl { display: flex; justify-content: space-between; font-size: 30px; font-weight: 600; margin-bottom: 16px; }
      .b10-lbl b { font-family: "Grotesk", sans-serif; font-size: 40px; }
      .b10-lbl b.coral { color: var(--coral); }
      .b10-track { width: 100%; height: 46px; background: #2B2B33; border-radius: 999px; overflow: hidden; }
      .b10-bar { height: 100%; border-radius: 999px; transform-origin: left center; }
      .b10-bar.before { width: 100%; background: #706B63; }
      .b10-bar.after { width: 6%; background: var(--coral); }
      .b10-foot { font-size: 27px; color: #9F998D; border-top: 1px solid rgba(255,255,255,0.10); padding-top: 26px; }

      .b11-stage { position: relative; width: 100%; text-align: center; padding-top: 64px; }
      .b11-confetti { position: absolute; inset: 0; pointer-events: none; }
      .b11-num { font-family: "Grotesk", sans-serif; font-size: 290px; font-weight: 700; line-height: 0.88; letter-spacing: -0.06em; color: var(--coral); }
      .b11-cap { margin-top: 22px; font-size: 44px; font-weight: 700; color: #F5F2EA; }
      .b11-pills { margin-top: 38px; display: flex; justify-content: center; flex-wrap: wrap; gap: 16px; }
      .b11-pills span { background: #26262D; color: #EAE5D9; padding: 16px 28px; border-radius: 999px; font-size: 28px; font-weight: 700; border: 1px solid rgba(255,255,255,0.12); }

      .b12-card { padding: 40px; margin-top: 26px; display: flex; flex-direction: column; gap: 24px; }
      .b12-row { display: flex; align-items: center; gap: 24px; background: #F5F2EA; padding: 28px 32px; border-radius: 24px; }
      .b12-chk { width: 60px; height: 60px; border-radius: 50%; background: var(--coral); color: #FFF; font-size: 32px; font-weight: 900; display: flex; align-items: center; justify-content: center; flex-shrink: 0; }
      .b12-row b { display: block; font-size: 38px; }
      .b12-row small { display: block; font-size: 26px; color: var(--muted); margin-top: 3px; }

      .term-card { position: relative; width: 100%; background: #141418; color: #F5F2EA; border-radius: 30px; overflow: hidden; margin-top: 36px; box-shadow: 0 36px 80px rgba(20,16,12,0.28); }
      .term-bar { height: 70px; background: #1F1F26; display: flex; align-items: center; justify-content: space-between; padding: 0 28px; font-family: "Mono", monospace; font-size: 24px; color: #9F998D; }
      .term-dots { display: flex; gap: 11px; }
      .term-dots i { width: 15px; height: 15px; border-radius: 50%; background: #4B4B55; }
      .term-dots i:first-child { background: var(--coral); }
      .term-copy { background: #2D2D36; color: #FFFDF8; padding: 10px 22px; border-radius: 12px; font-size: 23px; font-weight: 700; }
      .term-body { padding: 40px 36px 48px; font-family: "Mono", monospace; font-size: 28px; line-height: 1.75; }
      .term-body .tp { color: var(--coral); font-weight: 700; }
      .term-ok { margin-top: 22px; color: #4ADE80; font-weight: 700; }
      #b13cur { right: 36px; top: 38px; }

      .b14-card { padding: 54px 44px; margin-top: 24px; text-align: center; }
      .b14-old { font-size: 28px; font-weight: 600; color: var(--muted); text-decoration: line-through; margin-bottom: 12px; }
      .b14-price { font-family: "Grotesk", sans-serif; font-size: 214px; font-weight: 700; line-height: 0.9; letter-spacing: -0.06em; color: var(--coral); }
      .b14-sub { margin-top: 24px; font-size: 32px; font-weight: 700; color: var(--ink); }
      .b14-repo { margin-top: 28px; display: inline-block; background: #141414; color: #FFFDF8; font-family: "Mono", monospace; font-size: 28px; padding: 16px 30px; border-radius: 16px; }
    """

    custom_js = f"""
      let seed = 73;
      const rnd = () => {{ seed = (seed * 1103515245 + 12345) % 2147483648; return seed / 2147483648; }};
      const conf = $("#b11conf");
      for (let i = 0; i < 28; i++) {{
        const d = document.createElement("i");
        const sz = 9 + rnd() * 11;
        d.style.cssText = `position:absolute;left:${{60 + rnd()*760}}px;top:${{60 + rnd()*360}}px;width:${{sz}}px;height:${{sz*(0.55+rnd())}}px;background:${{rnd()>0.45?"#D9684B":"#F4F1EA"}};border-radius:3px;opacity:0;`;
        conf.appendChild(d);
      }}

      tl.fromTo("#b1card", {{ y: 40, scale: 0.92, opacity: 0 }}, {{ y: 0, scale: 1, opacity: 1, duration: 0.34, ease: "back.out(1.6)" }}, {s[0] + 0.06});
      ["#b1p1", "#b1p2", "#b1p3", "#b1p4"].forEach((id, k) => tl.fromTo(id, {{ y: 18, opacity: 0 }}, {{ y: 0, opacity: 1, duration: 0.22, ease: "power2.out" }}, {s[0] + 0.14} + k * 0.07));
      tl.to("#b1cur", {{ opacity: 0, duration: 0.18, repeat: 4, yoyo: true }}, {s[0] + 0.15});

      tl.fromTo("#b2card", {{ y: 46, scale: 0.94, opacity: 0 }}, {{ y: 0, scale: 1, opacity: 1, duration: 0.28, ease: "power3.out" }}, {s[1]});
      tl.fromTo("#b2fill", {{ scaleX: 0.18 }}, {{ scaleX: 0.94, duration: 0.48, ease: "power2.out" }}, {s[1] + 0.08});
      tl.fromTo("#b2badge", {{ scale: 0.7, opacity: 0 }}, {{ scale: 1, opacity: 1, duration: 0.24, ease: "back.out(2.2)" }}, {s[1] + 0.22});

      tl.fromTo("#b3card", {{ y: 44, opacity: 0 }}, {{ y: 0, opacity: 1, duration: 0.26, ease: "power3.out" }}, {s[2]});
      tl.fromTo("#b3m1", {{ y: 24, scale: 0.92, opacity: 0 }}, {{ y: 0, scale: 1, opacity: 1, duration: 0.26, ease: "back.out(1.7)" }}, {s[2] + 0.08});
      tl.fromTo("#b3m2", {{ y: 20, scale: 0.88, opacity: 0 }}, {{ y: 0, scale: 1, opacity: 1, duration: 0.24, ease: "back.out(2)" }}, {s[2] + 0.28});
      tl.fromTo("#b3m3", {{ y: 16, opacity: 0 }}, {{ y: 0, opacity: 1, duration: 0.22, ease: "power2.out" }}, {s[2] + 0.48});

      ["#b4i1", "#b4i2", "#b4i3"].forEach((id, k) => tl.fromTo(id, {{ x: k % 2 ? 44 : -44, opacity: 0 }}, {{ x: 0, opacity: 1, duration: 0.24, ease: "power3.out" }}, {s[3]} + k * 0.10));
      tl.fromTo("#b4tot", {{ y: 14, opacity: 0 }}, {{ y: 0, opacity: 1, duration: 0.22 }}, {round(s[3] + 0.34, 3)});

      tl.fromTo("#b5card", {{ y: 40, opacity: 0 }}, {{ y: 0, opacity: 1, duration: 0.28, ease: "power3.out" }}, {s[4]});
      tl.fromTo("#b5stamp", {{ scale: 1.85, opacity: 0, rotation: -18 }}, {{ scale: 1, opacity: 1, rotation: -8, duration: 0.24, ease: "back.out(2.2)" }}, {round(s[4] + 0.16, 3)});

      tl.fromTo("#b6card", {{ y: 48, scale: 0.93, opacity: 0 }}, {{ y: 0, scale: 1, opacity: 1, duration: 0.32, ease: "power3.out" }}, {s[5]});

      tl.fromTo("#b7card", {{ y: 36, opacity: 0 }}, {{ y: 0, opacity: 1, duration: 0.24, ease: "power3.out" }}, {s[6]});
      tl.fromTo("#b7cur", {{ x: 120, y: 120, opacity: 0 }}, {{ x: 0, y: 0, opacity: 1, duration: 0.26, ease: "power2.out" }}, {round(s[6] + 0.04, 3)});
      tl.to("#b7cur", {{ scale: 0.82, duration: 0.07, yoyo: true, repeat: 1 }}, {round(s[6] + 0.26, 3)});
      tl.to("#b7knob", {{ x: 38, duration: 0.18, ease: "back.out(2)" }}, {round(s[6] + 0.28, 3)});

      tl.fromTo("#b8card", {{ y: 38, opacity: 0 }}, {{ y: 0, opacity: 1, duration: 0.26, ease: "power3.out" }}, {s[7]});
      tl.fromTo(["#b8n1", "#b8n2", "#b8n3"], {{ y: 16, opacity: 0 }}, {{ y: 0, opacity: 1, duration: 0.22, stagger: 0.14, ease: "power2.out" }}, {round(s[7] + 0.08, 3)});
      tl.fromTo(["#b8line1", "#b8line2"], {{ scaleY: 0 }}, {{ scaleY: 1, duration: 0.22, stagger: 0.16, ease: "power2.out" }}, {round(s[7] + 0.16, 3)});

      tl.fromTo("#b9card", {{ y: 38, opacity: 0 }}, {{ y: 0, opacity: 1, duration: 0.28, ease: "power3.out" }}, {s[8]});
      tl.fromTo(["#b9c1", "#b9c2", "#b9c3"], {{ scale: 0.8, opacity: 0 }}, {{ scale: 1, opacity: 1, duration: 0.22, stagger: 0.09, ease: "back.out(1.9)" }}, {round(s[8] + 0.14, 3)});

      tl.fromTo("#b10card", {{ y: 40, opacity: 0 }}, {{ y: 0, opacity: 1, duration: 0.28, ease: "power3.out" }}, {s[9]});
      tl.fromTo("#b10b1", {{ scaleX: 0 }}, {{ scaleX: 1, duration: 0.45, ease: "power3.out" }}, {round(s[9] + 0.12, 3)});
      tl.fromTo("#b10b2", {{ scaleX: 0 }}, {{ scaleX: 1, duration: 0.38, ease: "power3.out" }}, {round(s[9] + 0.35, 3)});

      tl.fromTo("#b11num", {{ scale: 0.65, opacity: 0 }}, {{ scale: 1, opacity: 1, duration: 0.30, ease: "back.out(2.1)" }}, {s[10]});
      tl.fromTo("#b11cap", {{ y: 18, opacity: 0 }}, {{ y: 0, opacity: 1, duration: 0.24 }}, {round(s[10] + 0.10, 3)});
      tl.fromTo(["#b11p1", "#b11p2", "#b11p3"], {{ y: 14, opacity: 0 }}, {{ y: 0, opacity: 1, duration: 0.2, stagger: 0.07 }}, {round(s[10] + 0.16, 3)});
      document.querySelectorAll("#b11conf i").forEach((d, k) => {{
        tl.fromTo(d, {{ y: -40, opacity: 0 }}, {{ y: 260, opacity: 0.95, duration: 0.72, ease: "power1.out" }}, {s[10]} + (k % 6) * 0.03);
      }});

      tl.fromTo("#b12card", {{ y: 38, opacity: 0 }}, {{ y: 0, opacity: 1, duration: 0.26, ease: "power3.out" }}, {s[11]});
      tl.fromTo(["#b12r1", "#b12r2", "#b12r3"], {{ x: -26, opacity: 0 }}, {{ x: 0, opacity: 1, duration: 0.22, stagger: 0.11, ease: "power2.out" }}, {round(s[11] + 0.08, 3)});

      tl.fromTo("#b13card", {{ y: 42, opacity: 0 }}, {{ y: 0, opacity: 1, duration: 0.26, ease: "power3.out" }}, {s[12]});
      tl.fromTo("#b13l2", {{ opacity: 0, y: 8 }}, {{ opacity: 1, y: 0, duration: 0.2 }}, {round(s[12] + 0.16, 3)});
      tl.fromTo("#b13cur", {{ x: -110, y: 120, opacity: 0 }}, {{ x: 0, y: 0, opacity: 1, duration: 0.28, ease: "power2.out" }}, {round(s[12] + 0.12, 3)});
      tl.to("#b13cur", {{ scale: 0.82, duration: 0.07, yoyo: true, repeat: 1 }}, {round(s[12] + 0.38, 3)});
      tl.to("#b13copy", {{ backgroundColor: "#D9684B", color: "#FFFDF8", duration: 0.12 }}, {round(s[12] + 0.40, 3)});
      tl.fromTo("#b13ok", {{ opacity: 0, y: 8 }}, {{ opacity: 1, y: 0, duration: 0.22 }}, {round(s[12] + 0.48, 3)});

      tl.fromTo("#b14card", {{ y: 44, scale: 0.92, opacity: 0 }}, {{ y: 0, scale: 1, opacity: 1, duration: 0.30, ease: "back.out(1.7)" }}, {s[13]});
      tl.fromTo("#b14price", {{ scale: 0.75 }}, {{ scale: 1, duration: 0.30, ease: "back.out(2.2)" }}, {round(s[13] + 0.06, 3)});

      tl.fromTo("#b15phone", {{ y: 50, scale: 0.94, opacity: 0 }}, {{ y: 0, scale: 1, opacity: 1, duration: 0.34, ease: "power3.out" }}, {s[14]});
      tl.fromTo("#b15notif", {{ y: 30, scale: 0.92, opacity: 0 }}, {{ y: 0, scale: 1, opacity: 1, duration: 0.32, ease: "back.out(1.7)" }}, {round(s[14] + 0.12, 3)});
      tl.fromTo("#b15cta", {{ y: 20, scale: 0.88, opacity: 0 }}, {{ y: 0, scale: 1, opacity: 1, duration: 0.28, ease: "back.out(2)" }}, {round(s[14] + 0.28, 3)});
      tl.to("#b15cta", {{ scale: 1.05, duration: 0.45, repeat: 2, yoyo: true, ease: "sine.inOut" }}, {round(s[14] + 0.65, 3)});
    """

    out = reel_shell.render_composition(EP_DIR, specs, sfx_events, extra_css, custom_js)
    print(f"Built {out}")


if __name__ == "__main__":
    build()
