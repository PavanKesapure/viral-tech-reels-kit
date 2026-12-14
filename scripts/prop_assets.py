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
