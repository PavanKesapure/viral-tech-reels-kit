#!/usr/bin/env python3
"""Day 2 Reel 2 (R05): Unsloth (unslothai/unsloth) — 13-beat high-motion reel."""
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
        # 01: Fine-tuning needed huge GPUs.
        (
            "surf-coral",
            "point_up",
            'Fine-tuning needed <span class="hl">huge GPUs.</span>',
            """
            <div class="b1-stage">
              <div class="b1-ring" id="b1ring"></div>
              <div class="b1-hero" id="b1hero">
                <div class="b1-top"><img class="ico-w" src="assets/icons/cpu.svg" alt=""/><span>unslothai / <b>unsloth</b></span><span class="b1-tag">2X FASTER</span></div>
                <div class="b1-cmd">$ pip install unsloth</div>
                <div class="b1-meter"><div class="b1-fill" id="b1fill"></div></div>
                <div class="b1-sub"><img class="ico-g" src="assets/icons/zap.svg" alt=""/><span>70% less VRAM &middot; Single GPU</span></div>
              </div>
              <div class="chip cl" id="b1c1" data-layout-allow-overlap><img src="assets/icons/flame.svg" alt=""/>Triton Kernels</div>
              <div class="chip cr" id="b1c2" data-layout-allow-overlap><img src="assets/logos/python.svg" alt=""/>PyTorch</div>
            </div>""",
        ),
        # 01b: needed huge cloud GPUs.
        (
            "surf-cream",
            "thinking",
            'needed <span class="hl">huge cloud GPUs.</span>',
            """
            <div class="ui-card tall-card" id="b1bcard">
              <div class="row-top"><img class="lg-ico" src="assets/icons/flame.svg" alt=""/><span>Old Training Bottleneck</span></div>
              <div class="d-step light"><img class="ico-d" src="assets/icons/circle-x.svg" alt=""/>40+ GB VRAM required just for 8B</div>
              <div class="d-step light"><img class="ico-d" src="assets/icons/clock.svg" alt=""/>Slow PyTorch attention &amp; OOM crashes</div>
            </div>""",
        ),
        # 02: Meet Unsloth.
        (
            "surf-dark",
            "shocked",
            'Meet <span class="hl">Unsloth.</span>',
            """
            <div class="dark-card tall-card" id="b2card">
              <div class="d-hdr"><img class="lg-ico" src="assets/logos/github_dark.svg" alt=""/><span>unslothai / <b>unsloth</b></span><span class="tag-org">APACHE-2.0</span></div>
              <div class="big-stat"><img class="stat-ico" src="assets/icons/star.svg" alt=""/><span>36,000+ Stars</span></div>
              <div class="d-step"><img class="ico-g" src="assets/icons/trending-up.svg" alt=""/>#1 open-source LLM fine-tuning engine</div>
            </div>""",
        ),
        # 03: Custom Triton kernels
        (
            "surf-cream",
            "explain",
            'Custom <span class="hl">Triton kernels</span>',
            """
            <div class="ui-card tall-card" id="b3card">
              <div class="row-top"><img class="lg-ico" src="assets/icons/sliders-horizontal.svg" alt=""/><span>Hand-Written GPU Math</span></div>
              <div class="d-step light"><img class="ico-g" src="assets/icons/zap.svg" alt=""/>Backprop fused in OpenAI Triton</div>
              <div class="d-step light"><img class="ico-g" src="assets/icons/check.svg" alt=""/>Zero redundant memory copies</div>
            </div>""",
        ),
        # 04: train 2x faster
        (
            "surf-dark",
            "celebrate",
            'train <span class="hl">2x faster</span>',
            """
            <div class="dark-card tall-card" id="b4card">
              <div class="d-hdr"><img class="ico-o" src="assets/icons/chart-bar.svg" alt=""/><span>Llama-3 8B Throughput</span></div>
              <div class="bar-row"><span>HF + FA2</span><div class="bar-trk"><div class="bar-f dim" style="width:48%">1.0x</div></div></div>
              <div class="bar-row"><span>Unsloth</span><div class="bar-trk"><div class="bar-f hot" id="b4bar" style="width:96%">2.2x</div></div></div>
            </div>""",
        ),
        # 05: with 70% less VRAM.
        (
            "surf-coral",
            "shocked",
            'with <span class="hl">70% less VRAM.</span>',
            """
            <div class="ui-card tall-card" id="b5card">
              <div class="row-top"><img class="lg-ico" src="assets/icons/cpu.svg" alt=""/><span>Peak GPU Memory</span></div>
              <div class="bar-row light"><span>Standard</span><div class="bar-trk light"><div class="bar-f red" style="width:92%">42 GB</div></div></div>
              <div class="bar-row light"><span>Unsloth</span><div class="bar-trk light"><div class="bar-f grn" id="b5bar" style="width:28%">11 GB</div></div></div>
            </div>""",
        ),
        # 06: Fine-tune Llama
        (
            "surf-cream",
            "point_up",
            'Fine-tune <span class="hl">Llama</span>',
            """
            <div class="ui-card tall-card center-card" id="b6acard">
              <div class="big-stat"><img class="stat-ico" src="assets/icons/sparkles.svg" alt=""/><span>Llama 3.3</span></div>
              <div class="sub-grid"><div><img class="ico-d" src="assets/icons/check.svg" alt=""/>8B &amp; 70B QLoRA supported</div></div>
            </div>""",
        ),
        # 06b: Qwen, or DeepSeek
        (
            "surf-coral",
            "point_up",
            '<span class="hl">Qwen,</span> or DeepSeek',
            """
            <div class="m-grid3">
              <div class="ui-card m-box3"><img class="ico-d" src="assets/icons/sparkles.svg" alt=""/><b>Llama 3.3</b><span>8B / 70B</span></div>
              <div class="ui-card m-box3"><img class="ico-d" src="assets/icons/code.svg" alt=""/><b>Qwen 2.5</b><span>Coder</span></div>
              <div class="ui-card m-box3"><img class="ico-d" src="assets/icons/cpu.svg" alt=""/><b>DeepSeek</b><span>R1 Distill</span></div>
            </div>""",
        ),
        # 07: on a free Colab T4.
        (
            "surf-dark",
            "explain",
            'on a <span class="hl">free Colab T4.</span>',
            """
            <div class="dark-card tall-card center-card" id="b7card">
              <div class="big-stat"><img class="stat-ico" src="assets/icons/zap.svg" alt=""/><span>16 GB T4</span></div>
              <div class="d-step"><img class="ico-g" src="assets/icons/circle-check.svg" alt=""/>Runs in free Google Colab notebooks</div>
            </div>""",
        ),
        # 08: 0% accuracy loss.
        (
            "surf-cream",
            "thinking",
            '<span class="hl">0%</span> accuracy loss.',
            """
            <div class="ui-card tall-card" id="b8card">
              <div class="row-top"><img class="lg-ico" src="assets/icons/shield-check.svg" alt=""/><span>Exact Math Guarantee</span></div>
              <div class="d-step light"><img class="ico-g" src="assets/icons/check.svg" alt=""/>No approximate quantization tricks</div>
              <div class="d-step light"><img class="ico-g" src="assets/icons/check.svg" alt=""/>Identical loss curve to FP16</div>
            </div>""",
        ),
        # 09: Full LoRA & QLoRA.
        (
            "surf-dark",
            "explain",
            'Full <span class="hl">LoRA &amp; QLoRA.</span>',
            """
            <div class="dark-card tall-card" id="b9card">
              <div class="d-hdr"><img class="ico-o" src="assets/icons/layers.svg" alt=""/><span>Adapter Config</span></div>
              <div class="term-l">FastLanguageModel.get_peft_model(r=16)</div>
              <div class="term-ok"><img class="ico-g" src="assets/icons/circle-check.svg" alt=""/>4-bit QLoRA + 16-bit LoRA ready</div>
            </div>""",
        ),
        # 10: Export straight to Ollama.
        (
            "surf-coral",
            "celebrate",
            'Export straight to <span class="hl">Ollama.</span>',
            """
            <div class="ui-card tall-card" id="b10card">
              <div class="row-top"><img class="lg-ico" src="assets/icons/rocket.svg" alt=""/><span>1-Line GGUF Export</span></div>
              <div class="d-step light"><img class="ico-d" src="assets/icons/file-code.svg" alt=""/>model.save_pretrained_gguf("my-llm")</div>
              <div class="d-step light"><img class="ico-g" src="assets/icons/terminal.svg" alt=""/>$ ollama run my-llm</div>
            </div>""",
        ),
        # 11: One pip install.
        (
            "surf-dark",
            "point_up",
            'One <span class="hl">pip install.</span>',
            """
            <div class="dark-card tall-card" id="b11card">
              <div class="d-hdr"><img class="ico-g" src="assets/icons/terminal.svg" alt=""/><span>Quickstart</span></div>
              <div class="term-l">$ pip install unsloth</div>
              <div class="term-ok"><img class="ico-g" src="assets/icons/check.svg" alt=""/>Colab + Linux + Windows WSL</div>
            </div>""",
        ),
        # 12: Free. Open source.
        (
            "surf-cream",
            "celebrate",
            'Free. <span class="hl">Open source.</span>',
            """
            <div class="ui-card tall-card center-card" id="b12card">
              <img class="gh-big" src="assets/logos/github_light.svg" alt=""/>
              <div class="gh-name">unslothai / unsloth</div>
              <div class="sub-grid">
                <div><img class="ico-d" src="assets/icons/star.svg" alt=""/>36K+ Stars</div>
                <div><img class="ico-d" src="assets/icons/shield-check.svg" alt=""/>Apache-2.0</div>
              </div>
            </div>""",
        ),
        # 13: Comment UNSLOTH — I'll DM the repo.
        (
            "surf-dark",
            "celebrate",
            'Comment <span class="hl">&ldquo;UNSLOTH&rdquo;</span>',
            reel_shell.ios_dm_cta_html(
                msg="here&rsquo;s the Unsloth GitHub link",
                link_title="unslothai / unsloth",
                link_sub="github.com/unslothai/unsloth &middot; 2x faster LLM fine-tuning",
                keyword="UNSLOTH",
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
      .tag-org { margin-left: auto; padding: 8px 18px; border-radius: 999px; background: #D9684B; color: #FFFDF8; font-size: 20px; font-weight: 800; }
      .big-stat { display: flex; align-items: center; gap: 20px; font-family: "Condensed", sans-serif; font-size: 88px; font-weight: 800; line-height: 1; }
      .stat-ico { width: 64px; height: 64px; filter: invert(53%) sepia(56%) saturate(1352%) hue-rotate(334deg) brightness(91%) contrast(91%); }
      .sub-grid { display: flex; gap: 16px; flex-wrap: wrap; justify-content: center; }
      .sub-grid div { display: inline-flex; align-items: center; gap: 10px; padding: 12px 22px; border-radius: 999px; background: #F4EFE4; font-size: 25px; font-weight: 700; }

      .d-step { display: flex; align-items: center; gap: 16px; padding: 20px 24px; border-radius: 18px; background: rgba(255,255,255,0.07); font-size: 27px; font-weight: 600; }
      .d-step.light { background: #F4EFE4; color: #141414; }
      .term-l { font-family: "Mono", monospace; font-size: 28px; color: #E4E4E7; padding: 18px 22px; background: rgba(255,255,255,0.06); border-radius: 14px; }
      .term-ok { display: flex; align-items: center; gap: 12px; font-size: 27px; font-weight: 800; color: #4ADE80; }

      .bar-row { display: flex; align-items: center; gap: 18px; font-size: 26px; font-weight: 700; }
      .bar-row > span { width: 150px; flex: none; }
      .bar-trk { flex: 1; height: 48px; border-radius: 14px; background: rgba(255,255,255,0.1); overflow: hidden; padding: 4px; }
      .bar-trk.light { background: #F4EFE4; }
      .bar-f { height: 100%; border-radius: 10px; display: flex; align-items: center; justify-content: flex-end; padding-right: 16px; font-weight: 800; color: #FFFDF8; }
      .bar-f.dim { background: #52525B; }
      .bar-f.hot { background: linear-gradient(90deg, #D9684B, #22C55E); }
      .bar-f.red { background: #EF4444; }
      .bar-f.grn { background: #22C55E; }

      .m-grid3 { width: 888px; display: grid; grid-template-columns: repeat(3, 1fr); gap: 18px; }
      .m-box3 { width: auto; min-height: 330px; padding: 34px 18px; display: flex; flex-direction: column; align-items: center; justify-content: center; gap: 14px; text-align: center; }
      .m-box3 img { width: 58px; height: 58px; }
      .m-box3 b { font-size: 30px; }
      .m-box3 span { font-size: 23px; color: #71717A; font-weight: 600; }
      .gh-big { width: 78px; height: 78px; }
      .gh-name { font-size: 48px; font-weight: 800; }
    """

    custom_js = f"""
      tl.fromTo("#b1hero", {{ y: 55, scale: 0.85, opacity: 0.7 }}, {{ y: 0, scale: 1, opacity: 1, duration: 0.44, ease: "back.out(1.6)" }}, 0.02);
      tl.fromTo("#b1fill", {{ scaleX: 0.05 }}, {{ scaleX: 1, duration: 1.4, ease: "power2.inOut" }}, 0.04);
      tl.fromTo("#b1ring", {{ scale: 0.65, rotation: 0 }}, {{ scale: 1.18, rotation: 180, duration: 1.45, ease: "power1.inOut" }}, 0.02);
      tl.fromTo("#b1c1", {{ x: -60, y: 20 }}, {{ x: 0, y: -12, duration: 0.9, ease: "sine.inOut" }}, 0.1);
      tl.fromTo("#b1c2", {{ x: 60, y: -20 }}, {{ x: 0, y: 12, duration: 0.9, ease: "sine.inOut" }}, 0.2);

      tl.fromTo("#b2card", {{ y: 24, opacity: 0.85 }}, {{ y: 0, opacity: 1, duration: 0.22 }}, {s[2]});
      tl.fromTo("#b3card", {{ y: 24, opacity: 0.85 }}, {{ y: 0, opacity: 1, duration: 0.22 }}, {s[3]});
      tl.fromTo("#b4card", {{ y: 24, opacity: 0.85 }}, {{ y: 0, opacity: 1, duration: 0.22 }}, {s[4]});
      tl.fromTo("#b4bar", {{ scaleX: 0.2, transformOrigin: "left center" }}, {{ scaleX: 1, duration: 0.45, ease: "back.out(1.4)" }}, {s[4] + 0.1});
      tl.fromTo("#b5card", {{ y: 24, opacity: 0.85 }}, {{ y: 0, opacity: 1, duration: 0.22 }}, {s[5]});
      tl.fromTo("#b5bar", {{ scaleX: 1.6, transformOrigin: "left center" }}, {{ scaleX: 1, duration: 0.45, ease: "power2.out" }}, {s[5] + 0.1});
      tl.fromTo("#b6acard", {{ y: 24, opacity: 0.85 }}, {{ y: 0, opacity: 1, duration: 0.22 }}, {s[6]});
      tl.fromTo(".m-box3", {{ y: 24, scale: 0.94, opacity: 0.85 }}, {{ y: 0, scale: 1, opacity: 1, duration: 0.22, stagger: 0.08 }}, {s[7]});
      tl.fromTo("#b7card", {{ y: 24, opacity: 0.85 }}, {{ y: 0, opacity: 1, duration: 0.22 }}, {s[8]});
      tl.fromTo("#b8card", {{ y: 24, opacity: 0.85 }}, {{ y: 0, opacity: 1, duration: 0.22 }}, {s[9]});
      tl.fromTo("#b9card", {{ y: 24, opacity: 0.85 }}, {{ y: 0, opacity: 1, duration: 0.22 }}, {s[10]});
      tl.fromTo("#b10card", {{ y: 24, opacity: 0.85 }}, {{ y: 0, opacity: 1, duration: 0.22 }}, {s[11]});
      tl.fromTo("#b11card", {{ y: 24, opacity: 0.85 }}, {{ y: 0, opacity: 1, duration: 0.22 }}, {s[12]});
      tl.fromTo("#b12card", {{ y: 24, scale: 0.94, opacity: 0.85 }}, {{ y: 0, scale: 1, opacity: 1, duration: 0.22 }}, {s[13]});
      tl.fromTo("#b15phone", {{ y: 38, scale: 0.93, opacity: 0.85 }}, {{ y: 0, scale: 1, opacity: 1, duration: 0.28, ease: "back.out(1.5)" }}, {s[14]});
      tl.fromTo("#b15cta", {{ scale: 0.88, opacity: 0.85 }}, {{ scale: 1, opacity: 1, duration: 0.22, ease: "back.out(2)" }}, {s[14] + 0.14});
    """

    sfx_events = [
        ("sfx1", "assets/sfx/whoosh-fast-soft.wav", 0.03, 0.32),
        ("sfx2", "assets/sfx/swish-soft.wav", s[1], 0.28),
        ("sfx3", "assets/sfx/impact-deep-firm.wav", s[2], 0.32),
        ("sfx4", "assets/sfx/click-button-firm.wav", s[3], 0.28),
        ("sfx5", "assets/sfx/pop-medium-in.wav", s[4], 0.30),
        ("sfx6", "assets/sfx/pop-medium-in.wav", s[5], 0.30),
        ("sfx7", "assets/sfx/pop-small-in.wav", s[6], 0.28),
        ("sfx8", "assets/sfx/pop-small-in.wav", s[7], 0.28),
        ("sfx9", "assets/sfx/swish-soft.wav", s[8], 0.28),
        ("sfx10", "assets/sfx/click-button-soft.wav", s[9], 0.28),
        ("sfx11", "assets/sfx/keyboard-return-firm.wav", s[10], 0.28),
        ("sfx12", "assets/sfx/pop-medium-in.wav", s[11], 0.30),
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
