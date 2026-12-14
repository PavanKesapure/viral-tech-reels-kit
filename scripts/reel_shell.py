#!/usr/bin/env python3
"""Shared HyperFrames 9:16 composition shell, asset bootstrapper, and presenter rig."""
from __future__ import annotations

import json
import shutil
import wave
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
ASSETS_ROOT = ROOT / "assets"


def default_handle() -> str:
    meta = ASSETS_ROOT / "character" / "character.json"
    if meta.is_file():
        return json.loads(meta.read_text(encoding="utf-8")).get("handle", "@pvntypo")
    return "@pvntypo"


def _sync_file(src: Path, dst: Path) -> None:
    if not src.is_file():
        raise FileNotFoundError(f"missing shared asset: {src}")
    dst.parent.mkdir(parents=True, exist_ok=True)
    if not dst.is_file() or dst.read_bytes() != src.read_bytes():
        shutil.copy2(src, dst)


def bootstrap_assets(ep_dir: Path) -> None:
    """Sync GSAP, fonts, music, SFX, and character pose sprites into ep_dir/assets."""
    dst = ep_dir / "assets"
    _sync_file(ASSETS_ROOT / "vendor" / "gsap.min.js", dst / "gsap.min.js")
    _sync_file(ASSETS_ROOT / "music" / "lofi_tech_bed.wav", dst / "music.wav")
    for f in (ASSETS_ROOT / "fonts").iterdir():
        if f.is_file():
            _sync_file(f, dst / "fonts" / f.name)
    for f in (ASSETS_ROOT / "sfx").glob("*.wav"):
        _sync_file(f, dst / "sfx" / f.name)
    for f in (ASSETS_ROOT / "logos").glob("*.svg"):
        _sync_file(f, dst / "logos" / f.name)
    for f in (ASSETS_ROOT / "icons").glob("*.svg"):
        _sync_file(f, dst / "icons" / f.name)
    for f in (ASSETS_ROOT / "character" / "poses").glob("*.png"):
        _sync_file(f, dst / "character" / f.name)

    hf_json = ep_dir / "hyperframes.json"
    if not hf_json.is_file():
        hf_json.write_text(
            json.dumps(
                {
                    "$schema": "https://hyperframes.heygen.com/schema/hyperframes.json",
                    "registry": "https://raw.githubusercontent.com/heygen-com/hyperframes/main/registry",
                    "paths": {
                        "blocks": "compositions",
                        "components": "compositions/components",
                        "assets": "assets",
                    },
                    "media": {"autoProxy": True},
                },
                indent=2,
            )
            + "\n",
            encoding="utf-8",
        )


def _wav_duration(path: Path) -> float:
    with wave.open(str(path), "rb") as w:
        return round(w.getnframes() / float(w.getframerate()), 3)


def ios_dm_cta_html(
    *,
    handle: str | None = None,
    date_label: str = "",
    msg: str = "here&rsquo;s the GitHub link",
    link_title: str,
    link_sub: str,
    keyword: str,
) -> str:
    """Return the canonical Beat 15 DM CTA phone card markup (no lock-screen date/time)."""
    handle = handle or default_handle()
    _ = date_label
    return f"""
            <div class="b15-phone" id="b15phone">
              <div class="ios-notch"></div>
              <div class="ios-notif" id="b15notif">
                <div class="ios-nrow">
                  <img class="ios-ava" src="assets/character/avatar.png" alt="{handle}"/>
                  <div class="ios-ntxt">
                    <div class="ios-nhead"><b>{handle}</b><span>now</span></div>
                    <div class="ios-nmsg">{msg}</div>
                  </div>
                </div>
                <div class="ios-preview">
                  <div class="ios-ptop">{link_title}</div>
                  <div class="ios-psub">{link_sub}</div>
                </div>
              </div>
              <div class="cta-pill" id="b15cta">Comment <b>&ldquo;{keyword}&rdquo;</b></div>
            </div>"""


BASE_CSS = """
      @font-face { font-family: "Grotesk"; src: url("assets/fonts/SpaceGrotesk-Variable.ttf") format("truetype"); font-weight: 300 700; }
      @font-face { font-family: "Sans"; src: url("assets/fonts/Inter-Variable.ttf") format("truetype"); font-weight: 100 900; }
      @font-face { font-family: "Mono"; src: url("assets/fonts/JetBrainsMono-Variable.ttf") format("truetype"); font-weight: 400 700; }
      @font-face { font-family: "Serif"; src: url("assets/fonts/InstrumentSerif-Regular.ttf") format("truetype"); font-weight: 400; font-style: normal; }
      @font-face { font-family: "Serif"; src: url("assets/fonts/InstrumentSerif-Italic.ttf") format("truetype"); font-weight: 400; font-style: italic; }
      @font-face { font-family: "Condensed"; src: url("assets/fonts/BarlowCondensed-SemiBold.ttf") format("truetype"); font-weight: 600; }
      @font-face { font-family: "Condensed"; src: url("assets/fonts/BarlowCondensed-Bold.ttf") format("truetype"); font-weight: 700; }
      @font-face { font-family: "Condensed"; src: url("assets/fonts/BarlowCondensed-ExtraBold.ttf") format("truetype"); font-weight: 800; }

      :root {
        --cream: #F4F1EA;
        --coral: #D9684B;
        --ink: #141414;
        --dark: #141414;
        --muted: #7C766B;
      }
      * { margin: 0; padding: 0; box-sizing: border-box; }
      html, body { width: 1080px; height: 1920px; overflow: hidden; background: var(--coral); font-family: "Sans", sans-serif; -webkit-font-smoothing: antialiased; }
      #root { position: relative; width: 1080px; height: 1920px; overflow: hidden; }

      .prog { position: absolute; left: 96px; right: 96px; top: 186px; height: 4px; border-radius: 99px; background: rgba(255,255,255,0.22); z-index: 65; overflow: hidden; pointer-events: none; }
      .prog i { display: block; width: 100%; height: 100%; background: #FFFDF8; transform-origin: left center; }

      .beat { position: absolute; inset: 0; z-index: 10; }
      .bg-tex { position: absolute; inset: 0; pointer-events: none; }

      .surf-coral { background: radial-gradient(circle at 50% 30%, #E47659 0%, #D45F42 100%); color: #FFFDF8; }
      .surf-cream { background: var(--cream); color: var(--ink); }
      .surf-cream .bg-tex {
        background-image: radial-gradient(rgba(20,20,20,0.16) 1.6px, transparent 1.7px);
        background-size: 28px 28px; background-position: 8px 12px;
      }
      .surf-dark { background: radial-gradient(circle at 50% 44%, #261C19 0%, #141414 70%); color: #F5F2EA; }
      .surf-lock { background: radial-gradient(circle at 50% 44%, #3D231A 0%, #161413 56%, #0D0D0E 100%); color: #FFFDF8; }

      .beat-inner { position: absolute; inset: 0; z-index: 15; }

      .hl-title {
        position: absolute; left: 80px; width: 920px; top: 236px; text-align: center;
        font-family: "Sans", sans-serif; font-weight: 700; font-size: 70px;
        line-height: 1.12; letter-spacing: -0.035em;
      }
      .hl-title .hl {
        display: inline-block; padding: 4px 20px 8px; border-radius: 16px;
        transform: rotate(-1.2deg); margin-left: 4px;
      }
      .surf-coral .hl-title .hl { background: #FFFDF8; color: #D45F42; }
      .surf-cream .hl-title .hl { background: var(--coral); color: #FFFDF8; }
      .surf-dark .hl-title .hl, .surf-lock .hl-title .hl { background: var(--coral); color: #FFFDF8; }

      .stage { position: absolute; left: 96px; width: 888px; top: 410px; height: 830px; display: flex; align-items: flex-start; justify-content: center; }

      .ui-card {
        width: 100%; background: #FFFDF8; color: var(--ink); border-radius: 32px;
        border: 1.5px solid rgba(20,20,20,0.10);
        box-shadow: 0 36px 78px rgba(18,12,8,0.24), 0 2px 0 rgba(255,255,255,0.9) inset;
      }
      .dark-card {
        width: 100%; background: #1C1C21; color: #F5F2EA; border-radius: 32px;
        border: 1.5px solid rgba(255,255,255,0.12);
        box-shadow: 0 36px 80px rgba(0,0,0,0.50);
      }
      .cursor-ptr { position: absolute; filter: drop-shadow(0 8px 14px rgba(0,0,0,0.45)); }

      /* DM CTA Phone Card */
      .b15-phone {
        width: 100%; background: rgba(24,22,22,0.92); border: 2px solid rgba(255,255,255,0.16);
        border-radius: 44px; padding: 30px 36px 46px; margin-top: 44px;
        display: flex; flex-direction: column; align-items: center; gap: 34px;
        box-shadow: 0 38px 90px rgba(0,0,0,0.55);
      }
      .ios-notch { width: 170px; height: 28px; border-radius: 999px; background: #0B0B0C; }
      .ios-notif { width: 100%; background: rgba(46,42,40,0.92); border: 1.5px solid rgba(255,255,255,0.18); border-radius: 28px; padding: 26px; box-shadow: 0 22px 48px rgba(0,0,0,0.4); }
      .ios-nrow { display: flex; align-items: center; gap: 18px; }
      .ios-ava { width: 76px; height: 76px; border-radius: 20px; object-fit: cover; border: 2px solid var(--coral); }
      .ios-ntxt { flex: 1; }
      .ios-nhead { display: flex; justify-content: space-between; font-size: 27px; }
      .ios-nhead span { color: rgba(255,255,255,0.55); font-size: 23px; }
      .ios-nmsg { font-size: 30px; color: #EAE5D9; margin-top: 4px; }
      .ios-preview { margin-top: 18px; background: #FFFDF8; color: var(--ink); border-radius: 18px; padding: 20px 24px; }
      .ios-ptop { font-family: "Mono", monospace; font-size: 26px; font-weight: 700; color: var(--coral); }
      .ios-psub { font-size: 24px; color: #524E46; margin-top: 4px; font-weight: 600; }
      .cta-pill { background: var(--coral); color: #FFFDF8; font-size: 36px; font-weight: 700; padding: 20px 42px; border-radius: 999px; box-shadow: 0 20px 44px rgba(217,104,75,0.45); }

      /* Presenter bottom-center */
      .presenter { position: absolute; left: 50%; bottom: -10px; transform: translateX(-50%); width: 670px; height: 670px; z-index: 45; pointer-events: none; }
      .pavan-rig, .pavan-pop { position: relative; width: 100%; height: 100%; }
      .pavan-pose { position: absolute; inset: 0; width: 100%; height: 100%; object-fit: contain; object-position: bottom center; filter: drop-shadow(0 18px 34px rgba(0,0,0,0.28)); }

      .grain { position: absolute; inset: 0; z-index: 90; pointer-events: none; opacity: 0.22; mix-blend-mode: multiply; }

      /* Opt-in @itsflxkzy Chrome, Kinetic Type, Halftone Wipe & Studio Spotlight */
      .handle-pill {
        position: absolute; top: 114px; left: 96px; z-index: 66;
        display: inline-flex; align-items: center; gap: 10px;
        padding: 10px 22px; border-radius: 999px;
        background: rgba(20,20,20,0.72); color: #FFFDF8;
        font-family: "Mono", monospace; font-size: 24px; font-weight: 700;
        border: 1.5px solid rgba(255,255,255,0.18); pointer-events: none;
      }
      .handle-pill img { width: 28px; height: 28px; border-radius: 50%; object-fit: cover; }
      .part-pill {
        position: absolute; top: 114px; right: 96px; z-index: 66;
        padding: 10px 22px; border-radius: 999px;
        background: rgba(255,253,248,0.90); color: #141414;
        font-family: "Mono", monospace; font-size: 22px; font-weight: 800;
        letter-spacing: 0.06em; pointer-events: none;
      }
      .k-setup { display: block; font-family: "Sans", sans-serif; font-size: 40px; font-weight: 600; opacity: 0.88; margin-bottom: 6px; letter-spacing: -0.02em; }
      .k-stamp { display: inline-block; font-family: "Condensed", sans-serif; font-size: 98px; font-weight: 800; line-height: 0.92; text-transform: uppercase; letter-spacing: -0.01em; }
      .halftone-wipe {
        position: absolute; inset: 0; z-index: 55; pointer-events: none; opacity: 0;
        background-image: radial-gradient(#0B0B0C 38%, transparent 40%);
        background-size: 38px 38px;
      }
      .spotlight {
        position: absolute; top: 0; left: 50%; transform: translateX(-50%);
        width: 820px; height: 1150px; pointer-events: none; z-index: 12;
        background: radial-gradient(ellipse at 50% 0%, rgba(255,248,235,0.20) 0%, rgba(255,248,235,0.05) 48%, transparent 74%);
      }
"""


def render_composition(
    ep_dir: Path,
    specs: list[tuple[str, str, str, str]],
    sfx_events: list[tuple[str, str, float, float]],
    extra_css: str,
    custom_js: str,
    music_volume: float = 0.11,
    handle_pill: bool = False,
    chapter_labels: list[str] | None = None,
    halftone_at: list[float] | None = None,
) -> Path:
    """Build ep_dir/index.html from timeline.json + bespoke beat specs."""
    bootstrap_assets(ep_dir)
    tl = json.loads((ep_dir / "timeline.json").read_text(encoding="utf-8"))
    beats = tl["beats"]
    total = float(tl["duration"])
    if len(beats) != len(specs):
        raise ValueError(f"timeline has {len(beats)} beats but specs has {len(specs)}")

    sections = []
    for i, (surf, _pose, headline, stage) in enumerate(specs, 1):
        b = beats[i - 1]
        part_tag = ""
        if chapter_labels and i - 1 < len(chapter_labels) and chapter_labels[i - 1]:
            part_tag = f'\n          <div class="part-pill" data-layout-allow-safe-zone>{chapter_labels[i - 1]}</div>'
        sections.append(
            f"""
      <section class="beat {surf} clip" id="b{i}" data-start="{b['start']}" data-duration="{b['duration']}" data-track-index="1">
        <div class="bg-tex"></div>
        <div class="beat-inner" id="bi{i}">{part_tag}
          <h1 class="hl-title" id="ht{i}" data-layout-allow-safe-zone>{headline}</h1>
          <div class="stage" id="st{i}" data-layout-allow-safe-zone>{stage}</div>
        </div>
      </section>"""
        )

    audio_tags = [
        f'      <audio id="voice" data-start="0" data-duration="{total}" data-track-index="5" src="assets/voice.wav"></audio>',
        f'      <audio id="bgm" data-start="0" data-duration="{total}" data-track-index="6" data-volume="{music_volume}" src="assets/music.wav"></audio>',
    ]
    for sid, rel_src, sstart, svol in sfx_events:
        wav_len = _wav_duration(ep_dir / rel_src)
        sdur = round(min(wav_len, max(0.05, total - sstart)), 3)
        audio_tags.append(
            f'      <audio id="{sid}" data-start="{sstart}" data-duration="{sdur}" data-track-index="7" data-volume="{svol}" src="{rel_src}"></audio>'
        )

    js_lines = [
        'const gsap = window.gsap;',
        'const tl = gsap.timeline({ paused: true });',
        'const $ = (s) => document.querySelector(s);',
        f'const D = {total};',
        'tl.fromTo("#progFill", { scaleX: 0 }, { scaleX: 1, duration: D, ease: "none" }, 0);',
        'tl.to("#pavanRig", { y: -8, duration: 0.95, ease: "sine.inOut", repeat: Math.max(0, Math.floor(D / 0.95) - 1), yoyo: true }, 0);',
        'gsap.set(["#pose_shocked", "#pose_thinking", "#pose_explain", "#pose_celebrate"], { autoAlpha: 0 });',
        'gsap.set("#pose_point_up", { autoAlpha: 1 });',
    ]

    active_pose = "point_up"
    prev_surf = None
    pop_first = True
    for idx, (surf, pose, _hl, _st) in enumerate(specs):
        t = float(beats[idx]["start"])
        if pose != active_pose:
            js_lines.append(f'tl.set("#pose_{active_pose}", {{ autoAlpha: 0 }}, {t});')
            js_lines.append(f'tl.set("#pose_{pose}", {{ autoAlpha: 1 }}, {t});')
            active_pose = pose
        if surf != prev_surf:
            if surf == "surf-cream":
                js_lines.append(f'tl.set("#progTrack", {{ backgroundColor: "rgba(20,20,20,0.14)" }}, {t});')
                js_lines.append(f'tl.set("#progFill", {{ backgroundColor: "#D9684B" }}, {t});')
            else:
                js_lines.append(f'tl.set("#progTrack", {{ backgroundColor: "rgba(255,255,255,0.22)" }}, {t});')
                js_lines.append(f'tl.set("#progFill", {{ backgroundColor: "#FFFDF8" }}, {t});')
            prev_surf = surf
        if idx > 0:
            imm = "" if pop_first else ", immediateRender: false"
            pop_first = False
            js_lines.append(
                f'tl.fromTo("#pavanPop", {{ y: 18, scale: 0.96 }}, {{ y: 0, scale: 1, duration: 0.25, ease: "back.out(1.7)"{imm} }}, {t});'
            )

    for i, b in enumerate(beats, 1):
        s = float(b["start"])
        js_lines.append(f'tl.fromTo("#ht{i}", {{ y: 28, opacity: 0 }}, {{ y: 0, opacity: 1, duration: 0.26, ease: "power3.out" }}, {s});')
        js_lines.append(f'tl.fromTo("#ht{i} .hl", {{ scale: 0.84 }}, {{ scale: 1, duration: 0.30, ease: "back.out(2.2)" }}, {round(s + 0.06, 3)});')

    js_lines.append(custom_js)
    for ht in (halftone_at or []):
        t0 = max(0.0, round(float(ht) - 0.14, 3))
        js_lines.append(f'tl.fromTo("#halftoneWipe", {{ opacity: 0, scale: 0.9 }}, {{ opacity: 0.82, scale: 1.08, duration: 0.14, ease: "power2.in" }}, {t0});')
        js_lines.append(f'tl.to("#halftoneWipe", {{ opacity: 0, scale: 1.18, duration: 0.16, ease: "power2.out" }}, {round(float(ht), 3)});')
    js_lines.append('window.__timelines = window.__timelines || {};')
    js_lines.append('window.__timelines["main"] = tl;')
    js_lines.append('tl.seek(0);')

    handle_html = (
        f'\n      <div class="handle-pill" data-layout-allow-safe-zone><img src="assets/character/avatar.png" alt=""/><span>{default_handle()}</span></div>'
        if handle_pill
        else ""
    )
    wipe_html = '\n      <div class="halftone-wipe" id="halftoneWipe" data-layout-allow-overflow></div>' if halftone_at else ""

    html = f"""<!doctype html>
<html lang="en">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=1080, height=1920" />
    <script src="assets/gsap.min.js"></script>
    <style>
{BASE_CSS}
{extra_css}
    </style>
  </head>
  <body>
    <div id="root" data-layout-allow-overflow data-composition-id="main" data-start="0" data-duration="{total}" data-width="1080" data-height="1920" data-fps="30">
      <div class="prog" id="progTrack" data-layout-allow-safe-zone><i id="progFill"></i></div>{handle_html}{wipe_html}
      {"".join(sections)}

      <div class="presenter" id="presenter" data-layout-allow-overflow>
        <div class="pavan-rig" id="pavanRig">
          <div class="pavan-pop" id="pavanPop">
            <img class="pavan-pose" id="pose_point_up" src="assets/character/point_up.png" alt="Presenter pointing up" />
            <img class="pavan-pose" id="pose_shocked" src="assets/character/shocked.png" alt="Presenter shocked" />
            <img class="pavan-pose" id="pose_thinking" src="assets/character/thinking.png" alt="Presenter thinking" />
            <img class="pavan-pose" id="pose_explain" src="assets/character/explain.png" alt="Presenter explaining" />
            <img class="pavan-pose" id="pose_celebrate" src="assets/character/celebrate.png" alt="Presenter celebrating" />
          </div>
        </div>
      </div>

{chr(10).join(audio_tags)}

      <svg class="grain" width="1080" height="1920"><filter id="n"><feTurbulence type="fractalNoise" baseFrequency="0.85" numOctaves="2" stitchTiles="stitch"/><feColorMatrix type="saturate" values="0"/></filter><rect width="1080" height="1920" filter="url(#n)" opacity="0.12"/></svg>
    </div>
    <script>
      {chr(10).join("      " + ln for ln in js_lines)}
    </script>
  </body>
</html>
"""
    out_path = ep_dir / "index.html"
    out_path.write_text(html, encoding="utf-8")
    return out_path
