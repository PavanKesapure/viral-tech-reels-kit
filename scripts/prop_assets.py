"""Reusable inline HTML/SVG props & device mockups for 60fps HyperFrames reels.

All CSS rules inside ``PROP_CSS`` strictly use the declared ``@font-face``
families from ``reel_shell.BASE_CSS`` (``"Grotesk"``, ``"Sans"``, ``"Mono"``,
``"Serif"``, ``"Condensed"``) so HyperFrames StaticGuard passes with zero
system-font warnings.
"""

from __future__ import annotations

import html
import math

PROP_CSS = """
/* ── Prop Assets Library (60fps GPU-friendly) ─────────────────────────────── */
.prop-macbook {
  width: 100%;
  display: flex;
  flex-direction: column;
  align-items: center;
  will-change: transform, opacity;
}
.prop-macbook-lid {
  width: 92%;
  background: #0d1117;
  border: 6px solid #2b313c;
  border-radius: 22px 22px 6px 6px;
  padding: 16px 14px 14px;
  position: relative;
  box-shadow: 0 22px 55px rgba(0, 0, 0, 0.55);
}
.prop-macbook-notch {
  width: 90px;
  height: 12px;
  background: #2b313c;
  border-radius: 0 0 8px 8px;
  position: absolute;
  top: 0;
  left: 50%;
  transform: translateX(-50%);
}
.prop-macbook-screen {
  background: #0b0d14;
  border-radius: 10px;
  overflow: hidden;
  padding: 16px;
  min-height: 220px;
}
.prop-macbook-base {
  width: 100%;
  height: 18px;
  background: linear-gradient(180deg, #9ca3af 0%, #4b5563 100%);
  border-radius: 2px 2px 14px 14px;
  position: relative;
}
.prop-macbook-base::before {
  content: "";
  position: absolute;
  top: 0;
  left: 50%;
  transform: translateX(-50%);
  width: 110px;
  height: 6px;
  background: #374151;
  border-radius: 0 0 6px 6px;
}

.prop-browser {
  width: 100%;
  background: #ffffff;
  border: 2px solid #d1d5db;
  border-radius: 18px;
  overflow: hidden;
  box-shadow: 0 22px 50px rgba(0, 0, 0, 0.25);
  will-change: transform, opacity;
}
.prop-browser.dark {
  background: #111827;
  border-color: rgba(255, 255, 255, 0.16);
  color: #f8fafc;
}
.prop-browser-bar {
  display: flex;
  align-items: center;
  gap: 10px;
  padding: 12px 16px;
  background: #f3f4f6;
  border-bottom: 1px solid #e5e7eb;
}
.prop-browser.dark .prop-browser-bar {
  background: #1f2937;
  border-bottom-color: rgba(255, 255, 255, 0.1);
}
.prop-browser-dots {
  display: flex;
  gap: 7px;
}
.prop-browser-dots span {
  width: 11px;
  height: 11px;
  border-radius: 50%;
  display: inline-block;
}
.prop-browser-url {
  flex: 1;
  background: rgba(0, 0, 0, 0.06);
  border-radius: 8px;
  padding: 5px 12px;
  font-family: "Mono", monospace;
  font-size: 16px;
  color: #4b5563;
  white-space: nowrap;
  overflow: hidden;
  text-overflow: ellipsis;
}
.prop-browser.dark .prop-browser-url {
  background: rgba(255, 255, 255, 0.08);
  color: #cbd5e1;
}
.prop-browser-body {
  padding: 18px;
}

.prop-folder {
  position: relative;
  display: inline-flex;
  flex-direction: column;
  align-items: center;
  will-change: transform, opacity;
}
.prop-folder-label {
  margin-top: 6px;
  font-family: "Mono", monospace;
  font-size: 18px;
  font-weight: 700;
  letter-spacing: 0.06em;
  text-transform: uppercase;
}

.prop-stamp {
  display: inline-block;
  padding: 8px 20px;
  border: 5px solid #ef4444;
  border-radius: 10px;
  font-family: "Condensed", sans-serif;
  font-weight: 900;
  font-size: 40px;
  letter-spacing: 0.1em;
  text-transform: uppercase;
  color: #ef4444;
  background: rgba(239, 68, 68, 0.08);
  box-shadow: 0 8px 24px rgba(239, 68, 68, 0.2);
  will-change: transform, opacity;
}

.prop-gauge {
  display: inline-flex;
  flex-direction: column;
  align-items: center;
  gap: 6px;
  will-change: transform, opacity;
}
.prop-gauge-label {
  font-family: "Mono", monospace;
  font-size: 16px;
  font-weight: 700;
  letter-spacing: 0.08em;
  text-transform: uppercase;
}

.prop-cursor {
  position: absolute;
  width: 44px;
  height: 44px;
  pointer-events: none;
  filter: drop-shadow(0 6px 10px rgba(0, 0, 0, 0.35));
  will-change: transform, opacity;
}

.prop-confetti {
  position: relative;
  width: 240px;
  height: 240px;
  pointer-events: none;
  will-change: transform, opacity;
}

.prop-logo-light {
  filter: invert(1) brightness(1.08);
}
"""


def macbook_frame(
    content_html: str,
    *,
    cls: str = "",
    style: str = "",
) -> str:
    """Return a clean MacBook mockup containing arbitrary inner HTML."""
    extra_cls = f" {cls}" if cls else ""
    extra_style = f' style="{style}"' if style else ""
    return (
        f'<div class="prop-macbook{extra_cls}"{extra_style}>'
        f'<div class="prop-macbook-lid">'
        f'<div class="prop-macbook-notch"></div>'
        f'<div class="prop-macbook-screen">{content_html}</div>'
        f"</div>"
        f'<div class="prop-macbook-base"></div>'
        f"</div>"
    )


def browser_window(
    url: str,
    body_html: str,
    *,
    dark: bool = False,
    cls: str = "",
    style: str = "",
) -> str:
    """Return a macOS-style browser window with traffic lights and URL bar."""
    theme = " dark" if dark else ""
    extra_cls = f" {cls}" if cls else ""
    extra_style = f' style="{style}"' if style else ""
    safe_url = html.escape(url)
    return (
        f'<div class="prop-browser{theme}{extra_cls}"{extra_style}>'
        f'<div class="prop-browser-bar">'
        f'<div class="prop-browser-dots">'
        f'<span style="background:#ef4444"></span>'
        f'<span style="background:#f59e0b"></span>'
        f'<span style="background:#22c55e"></span>'
        f"</div>"
        f'<div class="prop-browser-url">{safe_url}</div>'
        f"</div>"
        f'<div class="prop-browser-body">{body_html}</div>'
        f"</div>"
    )


def folder_prop(
    label: str = "CONTEXT",
    *,
    color: str = "#f59e0b",
    label_color: str = "#111827",
    width: int = 160,
    cls: str = "",
    style: str = "",
) -> str:
    """Return an illustrated SVG manila/tech folder with sticking-out papers."""
    extra_cls = f" {cls}" if cls else ""
    extra_style = f' style="{style}"' if style else ""
    safe_label = html.escape(label)
    height = int(round(width * 0.82))
    svg = (
        f'<svg width="{width}" height="{height}" viewBox="0 0 160 132" fill="none">'
        f'<path d="M10 26 C10 18 16 12 24 12 H62 L76 26 H138 C146 26 150 32 150 40 V112 '
        f'C150 119 144 124 138 124 H22 C15 124 10 119 10 112 Z" fill="#b45309"/>'
        f'<rect x="24" y="16" width="106" height="44" rx="5" fill="#ffffff" '
        f'stroke="#cbd5e1" stroke-width="2" transform="rotate(-3 77 38)"/>'
        f'<rect x="30" y="22" width="104" height="44" rx="5" fill="#f8fafc" '
        f'stroke="#94a3b8" stroke-width="2" transform="rotate(2 82 44)"/>'
        f'<line x1="42" y1="34" x2="110" y2="34" stroke="#94a3b8" stroke-width="3" stroke-linecap="round"/>'
        f'<line x1="42" y1="45" x2="94" y2="45" stroke="#cbd5e1" stroke-width="3" stroke-linecap="round"/>'
        f'<rect x="8" y="42" width="144" height="82" rx="12" fill="{color}" '
        f'stroke="#92400e" stroke-width="2.5"/>'
        f'<rect x="20" y="54" width="44" height="8" rx="4" fill="rgba(255,255,255,0.45)"/>'
        f"</svg>"
    )
    return (
        f'<div class="prop-folder{extra_cls}"{extra_style}>'
        f"{svg}"
        f'<div class="prop-folder-label" style="color:{label_color}">{safe_label}</div>'
        f"</div>"
    )


def stamp_badge(
    text: str,
    *,
    color: str = "#ef4444",
    tilt_deg: int = -12,
    cls: str = "",
    style: str = "",
) -> str:
    """Return a bold tilted rubber-stamp badge (e.g. VERIFIED, BLOCKED, 60 FPS)."""
    extra_cls = f" {cls}" if cls else ""
    safe_text = html.escape(text)
    merged_style = (
        f"color:{color};border-color:{color};"
        f"transform:rotate({tilt_deg}deg);{style}"
    )
    return f'<div class="prop-stamp{extra_cls}" style="{merged_style}">{safe_text}</div>'


def cable_connector(
    *,
    color: str = "#ef4444",
    width: int = 240,
    height: int = 64,
    cls: str = "",
    style: str = "",
) -> str:
    """Return an animated-ready curved SVG connector cable with end plugs."""
    extra_cls = f" {cls}" if cls else ""
    extra_style = f' style="{style}"' if style else ""
    return (
        f'<svg class="{extra_cls.strip()}"{extra_style} '
        f'width="{width}" height="{height}" viewBox="0 0 240 64" fill="none">'
        f'<path d="M16 32 C76 6, 164 58, 224 32" stroke="{color}" '
        f'stroke-width="6" stroke-linecap="round" stroke-dasharray="10 8"/>'
        f'<rect x="4" y="22" width="18" height="20" rx="5" fill="#111827" stroke="{color}" stroke-width="3"/>'
        f'<rect x="218" y="22" width="18" height="20" rx="5" fill="#111827" stroke="{color}" stroke-width="3"/>'
        f"</svg>"
    )


def analog_gauge(
    value_pct: int = 85,
    *,
    label: str = "SPEED",
    accent: str = "#22c55e",
    label_color: str = "#f8fafc",
    width: int = 160,
    cls: str = "",
    style: str = "",
) -> str:
    """Return an SVG semicircular analog dial with needle at ``value_pct`` (0..100)."""
    clamped = max(0, min(100, int(value_pct)))
    # -90 deg (left) to +90 deg (right)
    angle = -90 + (clamped / 100.0) * 180.0
    extra_cls = f" {cls}" if cls else ""
    extra_style = f' style="{style}"' if style else ""
    safe_label = html.escape(label)
    height = int(round(width * 0.62))
    svg = (
        f'<svg width="{width}" height="{height}" viewBox="0 0 160 100" fill="none">'
        f'<path d="M20 84 A60 60 0 0 1 140 84" stroke="rgba(148,163,184,0.35)" '
        f'stroke-width="14" stroke-linecap="round"/>'
        f'<path d="M20 84 A60 60 0 0 1 140 84" stroke="{accent}" '
        f'stroke-width="14" stroke-linecap="round" '
        f'stroke-dasharray="{int(round(188.5 * clamped / 100.0))} 200"/>'
        f'<g transform="translate(80 84) rotate({angle:.1f})">'
        f'<line x1="0" y1="4" x2="0" y2="-48" stroke="#f8fafc" stroke-width="4.5" stroke-linecap="round"/>'
        f"</g>"
        f'<circle cx="80" cy="84" r="8" fill="{accent}" stroke="#0b0d14" stroke-width="3"/>'
        f"</svg>"
    )
    return (
        f'<div class="prop-gauge{extra_cls}"{extra_style}>'
        f"{svg}"
        f'<div class="prop-gauge-label" style="color:{label_color}">{safe_label} · {clamped}%</div>'
        f"</div>"
    )


def cursor_pointer(
    *,
    fill: str = "#ffffff",
    stroke: str = "#111827",
    cls: str = "",
    style: str = "",
) -> str:
    """Return a crisp macOS-style pointer arrow SVG."""
    extra_cls = f" {cls}" if cls else ""
    extra_style = f' style="{style}"' if style else ""
    return (
        f'<svg class="prop-cursor{extra_cls}"{extra_style} '
        f'viewBox="0 0 44 44" fill="none">'
        f'<path d="M8 5 L34 21 L22 24 L28 36 L22 39 L16 27 L8 34 Z" '
        f'fill="{fill}" stroke="{stroke}" stroke-width="3" stroke-linejoin="round"/>'
        f"</svg>"
    )


def confetti_burst(
    *,
    colors: tuple[str, ...] = ("#38bdf8", "#a855f7", "#22c55e", "#f59e0b", "#ef4444"),
    count: int = 16,
    cls: str = "",
    style: str = "",
) -> str:
    """Return a radial SVG particle/confetti burst."""
    extra_cls = f" {cls}" if cls else ""
    extra_style = f' style="{style}"' if style else ""
    pieces: list[str] = []
    for idx in range(count):
        ang = (2 * math.pi * idx) / count
        r1 = 36 + (idx % 3) * 14
        r2 = r1 + 42
        x1 = 120 + math.cos(ang) * r1
        y1 = 120 + math.sin(ang) * r1
        x2 = 120 + math.cos(ang) * r2
        y2 = 120 + math.sin(ang) * r2
        col = colors[idx % len(colors)]
        if idx % 2 == 0:
            pieces.append(
                f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" '
                f'stroke="{col}" stroke-width="6" stroke-linecap="round"/>'
            )
        else:
            pieces.append(
                f'<circle cx="{x2:.1f}" cy="{y2:.1f}" r="5.5" fill="{col}"/>'
            )
    return (
        f'<svg class="prop-confetti{extra_cls}"{extra_style} '
        f'viewBox="0 0 240 240" fill="none">{"".join(pieces)}</svg>'
    )


MOTION_V2_CSS = """
/* ── Motion V2: 3D Perspective, Ambient Orbs & Cable Flow ─────────────────── */
.stage {
  perspective: 1200px;
  transform-style: preserve-3d;
}
.prop-3d {
  transform-style: preserve-3d;
  will-change: transform, opacity;
}
.pulse-orb {
  position: absolute;
  width: 340px;
  height: 340px;
  border-radius: 50%;
  background: radial-gradient(circle, rgba(217,104,75,0.22) 0%, rgba(217,104,75,0) 70%);
  pointer-events: none;
  z-index: 0;
  will-change: transform, opacity;
}
.pulse-orb.cool {
  background: radial-gradient(circle, rgba(56,189,248,0.20) 0%, rgba(56,189,248,0) 70%);
}
.flow-cable path {
  stroke-dasharray: 12 8;
}
"""


def camera_rig_js(starts: list[float], total_duration: float) -> str:
    """Return GSAP snippets for continuous subtle camera drift, cable flow, and orb parallax.

    Keeps every 0.4s window visually alive without distracting from on-screen text.
    """
    lines = [
        '      tl.to(".flow-cable path", { strokeDashoffset: -180, duration: '
        f'{total_duration:.2f}, ease: "none" }}, 0);',
        '      tl.fromTo(".pulse-orb", { x: -24, y: 12, scale: 0.92 }, '
        f'{{ x: 26, y: -14, scale: 1.08, duration: {total_duration:.2f}, ease: "sine.inOut" }}, 0);',
    ]
    for i, t0 in enumerate(starts):
        t1 = starts[i + 1] if i + 1 < len(starts) else total_duration
        span = max(0.35, t1 - t0)
        z_start = 0.985 if i % 2 == 0 else 1.015
        z_end = 1.018 if i % 2 == 0 else 0.99
        lines.append(
            f'      tl.fromTo("#b{i + 1} .stage", '
            f'{{ scale: {z_start}, y: 6 }}, '
            f'{{ scale: {z_end}, y: -6, duration: {span:.2f}, ease: "sine.inOut" }}, {t0:.3f});'
        )
    return "\n".join(lines)


MOTIONMAXXING_EASES_JS = """
      /* Measured curves from Tejashmakwana/motionmaxxing (53 pro recreations) */
      if (gsap && gsap.registerEase) {
        const _guard = (f) => (t) => (t <= 0 ? 0 : t >= 1 ? 1 : f(t));
        gsap.registerEase("mm.snapSettle", _guard((t) => {
          const n = 0.942 * (1 - Math.exp(-1 / 0.118)) + 0.058;
          return (0.942 * (1 - Math.exp(-t / 0.118)) + 0.058 * t) / n;
        }));
        gsap.registerEase("mm.softLand", _guard((t) => (1 - Math.exp(-3.41 * t)) / (1 - Math.exp(-3.41))));
        gsap.registerEase("mm.whip", _guard((t) => 1 - Math.pow(1 - t, 2.52)));
        gsap.registerEase("mm.crashIn", _guard((t) => {
          const f = (x) => (1 + 2.0 * Math.exp(-x / 0.218)) * (1 - Math.exp(-x / 0.19));
          return f(t) / f(1);
        }));
        gsap.registerEase("mm.accelExit", _guard((t) => Math.pow(t, 2.6)));
      }
"""


def screenshot_card(
    img_src: str,
    url_label: str,
    *,
    caption: str = "",
    dark: bool = False,
    cls: str = "",
    style: str = "",
) -> str:
    """Return a browser-framed real website/repo screenshot with optional caption pill."""
    cap_html = (
        f'<div style="margin-top:10px;font-size:21px;font-weight:700;'
        f'color:{"#cbd5e1" if dark else "#334155"};display:flex;align-items:center;gap:8px;">'
        f'<span style="width:9px;height:9px;border-radius:50%;background:#22c55e;display:inline-block;"></span>'
        f'{html.escape(caption)}</div>'
        if caption
        else ""
    )
    body = (
        f'<div style="border-radius:12px;overflow:hidden;border:1px solid rgba(148,163,184,0.25);'
        f'height:245px;background:#0f172a;">'
        f'<img src="{html.escape(img_src)}" alt="" '
        f'style="width:100%;height:100%;object-fit:cover;object-position:top center;display:block;"/>'
        f'</div>{cap_html}'
    )
    return browser_window(url_label, body, dark=dark, cls=cls, style=style)


def rough_highlight(
    text: str,
    *,
    kind: str = "underline",
    color: str = "#f59e0b",
    path_cls: str = "rough-draw",
) -> str:
    """Return text with a GSAP-animatable hand-drawn SVG annotation (rough-notation style)."""
    safe = html.escape(text)
    if kind == "strike":
        svg = (
            f'<svg viewBox="0 0 220 28" preserveAspectRatio="none" '
            f'style="position:absolute;left:-4px;right:-4px;top:38%;width:106%;height:22px;pointer-events:none;">'
            f'<path class="{path_cls}" d="M4 16 Q110 6 216 14" stroke="{color}" '
            f'stroke-width="6" stroke-linecap="round" fill="none" stroke-dasharray="260" stroke-dashoffset="0"/>'
            f'</svg>'
        )
    elif kind == "circle":
        svg = (
            f'<svg viewBox="0 0 220 80" preserveAspectRatio="none" '
            f'style="position:absolute;inset:-10px -14px;width:calc(100% + 28px);height:calc(100% + 20px);pointer-events:none;">'
            f'<path class="{path_cls}" d="M18 42 C14 14, 206 10, 204 42 C202 72, 16 70, 22 38" stroke="{color}" '
            f'stroke-width="5" stroke-linecap="round" fill="none" stroke-dasharray="560" stroke-dashoffset="0"/>'
            f'</svg>'
        )
    else:
        svg = (
            f'<svg viewBox="0 0 220 18" preserveAspectRatio="none" '
            f'style="position:absolute;left:-2px;right:-2px;bottom:-6px;width:104%;height:16px;pointer-events:none;">'
            f'<path class="{path_cls}" d="M4 10 Q110 2 216 11" stroke="{color}" '
            f'stroke-width="6" stroke-linecap="round" fill="none" stroke-dasharray="260" stroke-dashoffset="0"/>'
            f'</svg>'
        )
    return f'<span style="position:relative;display:inline-block;">{safe}{svg}</span>'


def code_diff_card(
    filename: str,
    lines: list[tuple[str, str]],
    *,
    badge: str = "AI PATCH",
    badge_color: str = "#ef4444",
    cls: str = "",
    style: str = "",
) -> str:
    """Return a realistic dark IDE code-diff card (`lines` = list of ('+' | '-' | ' ', code))."""
    extra_cls = f" {cls}" if cls else ""
    extra_style = f' style="{style}"' if style else ""
    rows = []
    for kind, code in lines:
        bg = "rgba(34,197,94,0.16)" if kind == "+" else "rgba(239,68,68,0.18)" if kind == "-" else "transparent"
        fg = "#4ADE80" if kind == "+" else "#FCA5A5" if kind == "-" else "#E4E4E7"
        prefix = "+" if kind == "+" else "-" if kind == "-" else " "
        rows.append(
            f'<div style="background:{bg};color:{fg};padding:5px 14px;border-radius:6px;'
            f'font-family:\'Mono\',monospace;font-size:21px;white-space:pre;overflow:hidden;">'
            f'{prefix} {html.escape(code)}</div>'
        )
    return (
        f'<div class="dark-card{extra_cls}"{extra_style} style="padding:24px 28px;display:flex;flex-direction:column;gap:12px;">'
        f'<div style="display:flex;align-items:center;gap:12px;font-family:\'Mono\',monospace;font-size:22px;color:#CBD5E1;">'
        f'<span>{html.escape(filename)}</span>'
        f'<span style="margin-left:auto;padding:4px 12px;border-radius:999px;background:{badge_color};color:#FFFDF8;font-size:16px;font-weight:800;">{html.escape(badge)}</span>'
        f'</div>'
        f'<div style="display:flex;flex-direction:column;gap:5px;">{"".join(rows)}</div>'
        f'</div>'
    )


def github_pr_card(
    repo: str,
    pr_num: str,
    title: str,
    checks: list[tuple[str, bool]],
    *,
    status: str = "AUTO-MERGED",
    status_color: str = "#a855f7",
    cls: str = "",
    style: str = "",
) -> str:
    """Return a realistic GitHub Pull Request review card with automated check pills."""
    extra_cls = f" {cls}" if cls else ""
    extra_style = f' style="{style}"' if style else ""
    pills = []
    for label, ok in checks:
        col = "#22C55E" if ok else "#EF4444"
        sym = "PASS" if ok else "FAIL"
        pills.append(
            f'<div style="display:flex;align-items:center;gap:10px;padding:10px 14px;border-radius:12px;'
            f'background:rgba(255,255,255,0.06);font-size:21px;font-weight:600;color:#F8FAFC;">'
            f'<span style="color:{col};font-family:\'Mono\',monospace;font-weight:800;">[{sym}]</span>'
            f'<span>{html.escape(label)}</span></div>'
        )
    return (
        f'<div class="dark-card{extra_cls}"{extra_style} style="padding:26px 30px;display:flex;flex-direction:column;gap:14px;">'
        f'<div style="display:flex;align-items:center;gap:12px;font-family:\'Mono\',monospace;font-size:20px;color:#94A3B8;">'
        f'<span>{html.escape(repo)} &middot; #{html.escape(pr_num)}</span>'
        f'<span style="margin-left:auto;padding:5px 14px;border-radius:999px;background:{status_color};color:#FFFDF8;font-size:17px;font-weight:800;">{html.escape(status)}</span>'
        f'</div>'
        f'<div style="font-size:28px;font-weight:800;color:#FFFDF8;line-height:1.2;">{html.escape(title)}</div>'
        f'<div style="display:flex;flex-direction:column;gap:8px;">{"".join(pills)}</div>'
        f'</div>'
    )


def animated_chart(
    title: str,
    bars: list[tuple[str, int, str]],
    *,
    unit: str = "%",
    dark: bool = True,
    cls: str = "",
    style: str = "",
) -> str:
    """Return an animated horizontal bar chart (`bars` = list of (label, pct_0_100, hex_color))."""
    card_cls = "dark-card" if dark else "ui-card"
    extra_cls = f" {cls}" if cls else ""
    extra_style = f' style="{style}"' if style else ""
    txt_col = "#F8FAFC" if dark else "#111827"
    track_bg = "rgba(255,255,255,0.10)" if dark else "#E5E7EB"
    rows = []
    for label, pct, col in bars:
        clamped = max(0, min(100, int(pct)))
        rows.append(
            f'<div style="display:flex;flex-direction:column;gap:6px;">'
            f'<div style="display:flex;justify-content:space-between;font-size:21px;font-weight:700;color:{txt_col};">'
            f'<span>{html.escape(label)}</span><span style="font-family:\'Mono\',monospace;color:{col};">{clamped}{html.escape(unit)}</span></div>'
            f'<div style="width:100%;height:16px;border-radius:999px;background:{track_bg};overflow:hidden;">'
            f'<div class="chart-bar" style="width:{clamped}%;height:100%;border-radius:999px;background:{col};transform-origin:left center;"></div>'
            f'</div></div>'
        )
    return (
        f'<div class="{card_cls}{extra_cls}"{extra_style} style="padding:26px 32px;display:flex;flex-direction:column;gap:14px;">'
        f'<div style="font-family:\'Mono\',monospace;font-size:20px;font-weight:800;letter-spacing:0.06em;text-transform:uppercase;color:#94A3B8;">{html.escape(title)}</div>'
        f'{"".join(rows)}</div>'
    )


def media_plate_card(
    img_src: str,
    badge_text: str,
    *,
    caption: str = "",
    badge_color: str = "#D9684B",
    cls: str = "",
    style: str = "",
) -> str:
    """Return a framed custom-illustration/photo plate with gradient scrim and badge."""
    extra_cls = f" {cls}" if cls else ""
    extra_style = f' style="{style}"' if style else ""
    cap = (
        f'<div style="position:absolute;left:22px;right:22px;bottom:18px;font-size:25px;font-weight:800;'
        f'color:#FFFDF8;text-shadow:0 2px 10px rgba(0,0,0,0.65);z-index:3;">{html.escape(caption)}</div>'
        if caption
        else ""
    )
    return (
        f'<div class="dark-card{extra_cls}"{extra_style} style="padding:0;overflow:hidden;position:relative;height:360px;">'
        f'<img class="plate-img" src="{html.escape(img_src)}" alt="" '
        f'style="width:100%;height:100%;object-fit:cover;display:block;"/>'
        f'<div style="position:absolute;inset:0;background:linear-gradient(180deg,rgba(10,12,18,0.15) 35%,rgba(10,12,18,0.88) 100%);z-index:2;"></div>'
        f'<div style="position:absolute;top:16px;left:18px;padding:6px 14px;border-radius:999px;background:{badge_color};'
        f'color:#FFFDF8;font-family:\'Mono\',monospace;font-size:17px;font-weight:800;z-index:3;">{html.escape(badge_text)}</div>'
        f'{cap}</div>'
    )
