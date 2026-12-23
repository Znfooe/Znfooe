"""Generate the animated banner at the top of the profile README.

Run:  python assets/gen_banner.py
Left: the name and a tagline. Right: a cat-ear girl (assets/girl.webp, an
AI-generated picture with the background removed) that idles like a game
character: she bobs and sways a little, blinks now and then, and small stars
twinkle beside her. Everything is plain SVG with SMIL animation, so it plays
anywhere GitHub shows an image.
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

# Girl picture (520x688) and where it stands in the banner.
GIRL_W, GIRL_H = 520, 688
GIRL_X, GIRL_Y, GIRL_SCALE = 556, 0, 0.59
# Eye centres in picture pixels, and the skin colour sampled from the picture.
EYES = [(180, 401), (335, 399)]
SKIN = "#FAE3D6"
LASH = "#4B2B45"

IDLE_S = 4.6   # length of one idle cycle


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


def girl():
    data = base64.b64encode((OUT / "girl.webp").read_bytes()).decode()
    w, h = GIRL_W * GIRL_SCALE, GIRL_H * GIRL_SCALE
    pivot = f"{GIRL_X + w * 0.5:.0f} {H + 20}"
    return f'<image x="{GIRL_X}" y="{GIRL_Y}" width="{w:.1f}" height="{h:.1f}" xlink:href="data:image/webp;base64,{data}"/>'


def blink():
    """Closed eyelids drawn over the eyes, shown for a moment while blinking."""
    k = GIRL_SCALE
    parts = []
    for (ex, ey) in EYES:
        cx, cy = GIRL_X + ex * k, GIRL_Y + ey * k
        parts.append(f'<ellipse cx="{cx:.1f}" cy="{cy + 2:.1f}" rx="{24 * k * 1.9:.1f}" ry="{25 * k * 1.9:.1f}" fill="{SKIN}"/>')
        dx, dy = 22 * k * 1.9, 15 * k * 1.9
        parts.append(
            f'<path d="M{cx - dx:.1f} {cy + 7:.1f} Q{cx:.1f} {cy - dy:.1f} {cx + dx:.1f} {cy + 5:.1f}" '
            f'fill="none" stroke="{LASH}" stroke-width="{7:.1f}" stroke-linecap="round"/>'
        )
    body = "".join(parts)
    return f'''<g opacity="0">
        <animate attributeName="opacity" values="0;1;0" keyTimes="0;0.04;0.075" calcMode="discrete" dur="3.4s" repeatCount="indefinite"/>
        {body}
      </g>'''


def sparkles():
    """Little four-point stars that twinkle next to the girl."""
    out = []
    for n, (x, y, r, phase) in enumerate([(548, 52, 7, 0.0), (846, 96, 5, 0.35), (560, 236, 4, 0.6), (838, 214, 6, 0.15)]):
        d = f"M{x} {y - r} Q{x + 1.5} {y - 1.5} {x + r} {y} Q{x + 1.5} {y + 1.5} {x} {y + r} Q{x - 1.5} {y + 1.5} {x - r} {y} Q{x - 1.5} {y - 1.5} {x} {y - r} Z"
        a, b = phase, phase + 0.5
        out.append(
            f'<path d="{d}" fill="#FFE28A" opacity="0"><animate attributeName="opacity" values="0;0.95;0;0" '
            f'keyTimes="0;{a:.2f};{b:.2f};1" dur="{IDLE_S}s" repeatCount="indefinite"/></path>'
        )
    return "\n    ".join(out)


def build():
    k = GIRL_SCALE
    sway = f"{GIRL_X + GIRL_W * k * 0.5:.0f} {H + 30}"
    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="{NAME_TEXT} {TAGLINE}">
  <defs>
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
    {sparkles()}
    <!-- The girl: a small bob and sway (idle), plus a blink every few seconds -->
    <g>
      <animateTransform attributeName="transform" type="rotate" dur="{IDLE_S}s" repeatCount="indefinite" calcMode="spline"
        values="0 {sway}; 0.8 {sway}; 0 {sway}; -0.6 {sway}; 0 {sway}; 0 {sway}"
        keyTimes="0;0.14;0.3;0.42;0.56;1"
        keySplines="0.45 0 0.55 1;0.45 0 0.55 1;0.45 0 0.55 1;0.45 0 0.55 1;0 0 1 1"/>
      <g>
        <animateTransform attributeName="transform" type="translate" dur="{IDLE_S}s" repeatCount="indefinite" calcMode="spline"
          values="0 0; 0 -6; 0 0; 0 -3; 0 0; 0 0"
          keyTimes="0;0.14;0.3;0.42;0.56;1"
          keySplines="0.45 0 0.55 1;0.45 0 0.55 1;0.45 0 0.55 1;0.45 0 0.55 1;0 0 1 1"/>
        {girl()}
        {blink()}
      </g>
    </g>
  </g>
  <rect x="1" y="1" width="{W - 2}" height="{H - 2}" rx="17" fill="none" stroke="url(#edge)" stroke-width="2"/>
</svg>
"""
    return svg


if __name__ == "__main__":
    svg = build()
    (OUT / "banner.svg").write_text(svg, encoding="utf-8")
    print(f"banner.svg {len(svg) // 1024} KB")
