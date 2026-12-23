"""Generate the animated banner at the top of the profile README.

Run:  python assets/gen_banner.py
Left: the name and a tagline. Right: a small terminal-style code panel with
an ASCII cat peeking over its top edge. The cat bobs up and down and blinks.
Everything is plain SVG with SMIL animation, so the file animates anywhere
GitHub shows an image.
"""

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

# The cat: head plus the two paws holding on to the edge of the code panel.
CAT_OPEN = ["   /\\_/\\", "  ( o.o )", "   > ^ <", " /|   |\\", " (_|   |_)"]
CAT_BLINK = ["   /\\_/\\", "  ( -.- )", "   > ^ <", " /|   |\\", " (_|   |_)"]
CAT_FONT, CAT_LEADING = 24, 25
CHAR_W = 14.6   # every cat line is stretched to this grid, whatever the font

# Code panel: each line is a list of (text, colour) runs.
PANEL_X, PANEL_Y, PANEL_W, PANEL_H = 506, 172, 344, 100
CAT_X = PANEL_X + PANEL_W - 172
CAT_Y0 = PANEL_Y - CAT_LEADING * 4 - 4
CODE = [
    [("$ ", "#B9A8FF"), ("opencode", "#EDE9FF")],
    [("let ", "#C792EA"), ("cat", "#82AAFF"), (" = ", "#89DDFF"), ("Cat", "#FFCB6B"), ("::new(", "#89DDFF"), ('"哈基米"', "#C3E88D"), (");", "#89DDFF")],
    [("cat", "#82AAFF"), (".", "#89DDFF"), ("pet", "#82AAFF"), ("();", "#89DDFF"), ("   // 南北绿豆", "#6B7394")],
]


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


def cat_lines(lines):
    parts = []
    for i, line in enumerate(lines):
        y = CAT_Y0 + CAT_FONT + i * CAT_LEADING
        parts.append(
            f'<text x="{CAT_X}" y="{y}" font-family="{MONO}" font-size="{CAT_FONT}" font-weight="700" '
            f'fill="#F4F1FF" xml:space="preserve" textLength="{round(len(line) * CHAR_W, 1)}" lengthAdjust="spacing">{esc(line)}</text>'
        )
    return "\n      ".join(parts)


def panel():
    parts = [
        f'<rect x="{PANEL_X}" y="{PANEL_Y}" width="{PANEL_W}" height="{PANEL_H}" rx="12" fill="#0E1030" stroke="url(#edge)" stroke-width="1.5"/>',
        f'<circle cx="{PANEL_X + 18}" cy="{PANEL_Y + 18}" r="4.5" fill="#FF5F57"/>',
        f'<circle cx="{PANEL_X + 34}" cy="{PANEL_Y + 18}" r="4.5" fill="#FEBC2E"/>',
        f'<circle cx="{PANEL_X + 50}" cy="{PANEL_Y + 18}" r="4.5" fill="#28C840"/>',
        f'<text x="{PANEL_X + 68}" y="{PANEL_Y + 22}" font-family="{MONO}" font-size="12" fill="#EDE9FF" fill-opacity="0.6">cat.rs</text>',
    ]
    for n, line in enumerate(CODE):
        y = PANEL_Y + 50 + n * 22
        spans = "".join(f'<tspan fill="{c}">{esc(t)}</tspan>' for t, c in line)
        parts.append(f'<text x="{PANEL_X + 20}" y="{y}" font-family="{MONO}" font-size="14" xml:space="preserve">{spans}</text>')
    return "\n    ".join(parts)


def build():
    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="{NAME_TEXT} {TAGLINE}">
  <defs>
    <linearGradient id="edge" x1="0" y1="0" x2="1" y2="0">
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
    {panel()}
    <!-- ASCII cat: bobs up and down, and blinks by swapping two drawings -->
    <g>
      <animateTransform attributeName="transform" type="translate" values="0 0; 0 -8; 0 0" dur="2.6s" repeatCount="indefinite" calcMode="spline" keySplines="0.45 0 0.55 1; 0.45 0 0.55 1"/>
      <g>
      {cat_lines(CAT_OPEN)}
      </g>
      <g opacity="0">
        <animate attributeName="opacity" values="0;1;0" keyTimes="0;0.05;0.09" calcMode="discrete" dur="3.7s" repeatCount="indefinite"/>
      {cat_lines(CAT_BLINK)}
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
