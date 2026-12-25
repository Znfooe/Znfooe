"""Generate the animated banner at the top of the profile README.

Run:  python assets/gen_banner.py
Starwish is rendered from a rigged 3D character. The transparent WebP atlas
has eight columns and six rows. A discrete SMIL track selects each pose,
while separate spline tracks give a gentle, continuous breathing motion.
All artwork is embedded; the README needs no script or external requests.
"""

import base64
import random
from pathlib import Path

OUT = Path(__file__).resolve().parent
W, H = 880, 300
NAVY = "#0B0D24"
BLUE = "#4F8CFF"
PURPLE = "#A855F7"
NAME_TEXT = "Znfooe"
TAGLINE = "哈基米南北绿豆"
PROMPT = "~/znfooe $ whoami"
MONO = "Consolas, 'Cascadia Code', 'Courier New', monospace"
UI = "'Segoe UI', 'Microsoft YaHei', 'PingFang SC', sans-serif"

COLS, ROWS = 8, 6
CELL_W, CELL_H = 396, 330
IDLE_S = 6


def esc(text):
    return text.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def rain():
    """Faint columns of hex digits, like the reference banner."""
    rng = random.Random(42)
    parts = []
    for col in range(44):
        x = col * 20 + 8
        y = rng.randint(0, 40)
        tspans = []
        while y < H - 10:
            ch = rng.choice("0123456789ABCDEF")
            o = rng.choice([0.04, 0.07, 0.1, 0.14, 0.2])
            tspans.append(f'<tspan x="{x}" y="{y}" opacity="{o}">{ch}</tspan>')
            y += 21
        parts.append(f'<text font-family="{MONO}" font-size="13" fill="{BLUE}">{"".join(tspans)}</text>')
    return "\n    ".join(parts)


def atlas():
    data = base64.b64encode((OUT / "starwish.webp").read_bytes()).decode("ascii")
    return (f'<image id="starwish" width="{COLS * CELL_W}" height="{ROWS * CELL_H}" '
            f'xlink:href="data:image/webp;base64,{data}"/>')


def poses():
    """120 frames at 20 fps. Reuse the closing eyes, and hold the rest pose."""
    frames = ([0] * 11 + list(range(1, 15)) + [0] * 15 +
              list(range(15, 48)) + [0] * 21 + list(range(1, 15)) + [0] * 12)
    assert len(frames) == IDLE_S * 20
    return ";".join(f"{-(i % COLS) * CELL_W} {-(i // COLS) * CELL_H}" for i in frames)


def actor():
    """Clip one cell, keeping a still first pose for reduced-motion readers."""
    return f'''<g transform="translate(482 0)">
      <g class="still" clip-path="url(#cell)"><use xlink:href="#starwish"/></g>
      <g class="motion">
        <animateTransform attributeName="transform" type="translate" dur="{IDLE_S}s" repeatCount="indefinite"
          calcMode="spline" keyTimes="0;0.15;0.32;0.45;0.64;0.83;1"
          values="0 1;0 -4;0 1;0 -6;0 1;0 -4;0 1" keySplines="{'0.42 0 0.58 1;' * 5}0.42 0 0.58 1"/>
        <g>
          <animateTransform attributeName="transform" type="rotate" dur="{IDLE_S}s" repeatCount="indefinite"
            values="0 198 283;1 198 283;0 198 283;-1.5 198 283;0 198 283;0.8 198 283;0 198 283"
            keyTimes="0;0.15;0.32;0.45;0.64;0.83;1" calcMode="spline"
            keySplines="{'0.42 0 0.58 1;' * 5}0.42 0 0.58 1"/>
          <g clip-path="url(#cell)">
            <g>
              <animateTransform attributeName="transform" type="translate" dur="{IDLE_S}s" repeatCount="indefinite"
                calcMode="discrete" values="{poses()}"/>
              <use xlink:href="#starwish"/>
            </g>
          </g>
          <g transform="translate(191 263)" opacity="0">
            <animate attributeName="opacity" dur="{IDLE_S}s" repeatCount="indefinite"
              values="0;0;1;1;0;0;1;1;0;0" keyTimes="0;0.105;0.14;0.165;0.21;0.795;0.83;0.855;0.90;1"/>
            <path d="M0 9 C-3 6 -12 1 -11 -5 C-10 -11 -3 -11 0 -6 C4 -11 10 -11 11 -5 C12 1 3 6 0 9Z"
              fill="#FF81AD" stroke="#FFE7F0" stroke-width="1.3"/>
          </g>
        </g>
      </g>
    </g>'''


def sparkles():
    """Little four-point stars that twinkle next to the girl."""
    out = []
    for x, y, r, phase in [(527, 48, 7, 0.1), (842, 82, 5, 0.35), (504, 198, 4, 0.45), (844, 191, 6, 0.15)]:
        d = f"M{x} {y - r} Q{x + 1.5} {y - 1.5} {x + r} {y} Q{x + 1.5} {y + 1.5} {x} {y + r} Q{x - 1.5} {y + 1.5} {x - r} {y} Q{x - 1.5} {y - 1.5} {x} {y - r} Z"
        a, b = phase, phase + 0.32
        out.append(
            f'<path d="{d}" fill="#FFE28A" opacity="0"><animate attributeName="opacity" values="0;0.95;0;0" '
            f'keyTimes="0;{a:.2f};{b:.2f};1" dur="{IDLE_S}s" repeatCount="indefinite"/></path>'
        )
    return "\n    ".join(out)


def build():
    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="{NAME_TEXT} {TAGLINE}">
  <style>
    .still {{ display:none }}
    @media (prefers-reduced-motion: reduce) {{
      .motion {{ display:none }}
      .still {{ display:inline }}
    }}
  </style>
  <defs>
    {atlas()}
    <clipPath id="cell"><rect x="1" y="2" width="{CELL_W - 2}" height="{CELL_H - 4}"/></clipPath>
    <linearGradient id="edge" x1="0" y1="0" x2="{W}" y2="0" gradientUnits="userSpaceOnUse">
      <stop offset="0" stop-color="{BLUE}"/><stop offset="1" stop-color="{PURPLE}"/>
    </linearGradient>
    <radialGradient id="bg1" cx="0.1" cy="0" r="0.9">
      <stop offset="0" stop-color="{BLUE}" stop-opacity="0.22"/><stop offset="1" stop-color="{BLUE}" stop-opacity="0"/>
    </radialGradient>
    <radialGradient id="bg2" cx="1" cy="1" r="0.9">
      <stop offset="0" stop-color="{PURPLE}" stop-opacity="0.3"/><stop offset="1" stop-color="{PURPLE}" stop-opacity="0"/>
    </radialGradient>
    <linearGradient id="name" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0" stop-color="#FFFFFF"/><stop offset="1" stop-color="#CDBBFF"/>
    </linearGradient>
    <linearGradient id="fade" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0" stop-color="{NAVY}" stop-opacity="0.85"/><stop offset="0.7" stop-color="{NAVY}" stop-opacity="0.5"/><stop offset="1" stop-color="{NAVY}" stop-opacity="0"/>
    </linearGradient>
    <clipPath id="round"><rect x="0" y="0" width="{W}" height="{H}" rx="18"/></clipPath>
  </defs>
  <g clip-path="url(#round)">
    <rect width="{W}" height="{H}" fill="{NAVY}"/>
    <rect width="{W}" height="{H}" fill="url(#bg1)"/>
    <rect width="{W}" height="{H}" fill="url(#bg2)"/>
    {rain()}
    <rect x="0" y="0" width="520" height="{H}" fill="url(#fade)"/>
    <text x="58" y="104" font-family="{MONO}" font-size="14" fill="#8FB4FF">{esc(PROMPT)}</text>
    <text x="54" y="178" font-family="{UI}" font-size="70" font-weight="800" letter-spacing="1" fill="url(#name)">{esc(NAME_TEXT)}</text>
    <text x="58" y="222" font-family="{UI}" font-size="20" font-weight="600" letter-spacing="5" fill="#B9A8FF">{esc(TAGLINE)}</text>
    {actor()}
    <g class="motion">{sparkles()}</g>
  </g>
  <rect x="1" y="1" width="{W - 2}" height="{H - 2}" rx="17" fill="none" stroke="url(#edge)" stroke-width="2"/>
</svg>
"""
    return svg


if __name__ == "__main__":
    svg = build()
    (OUT / "banner.svg").write_text(svg, encoding="utf-8")
    print(f"banner.svg {len(svg) // 1024} KB")
