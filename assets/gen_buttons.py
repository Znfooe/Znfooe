"""Generate the blue-purple "starry night" buttons used in the profile README.

Run:  python assets/gen_buttons.py
The URL of each button lives in README.md, not here,
so this script only controls the look and the text of the buttons.
"""

from pathlib import Path

NAVY = "#0B0D24"        # button background (deep night sky)
BLUE = "#4F8CFF"        # border gradient start
PURPLE = "#A855F7"      # border gradient end
TEXT = "#EDE9FF"        # label text
WHITE = "#FFFFFF"
FONT = "Segoe UI, Arial, sans-serif"
OUT = Path(__file__).resolve().parent


def text_width(text, size):
    """Rough width of bold text, so the button width fits the label."""
    upper = set("ABCDEFGHIJKLMNOPQRSTUVWXYZ")
    narrow = set("iljItfr.,:;'|! ")
    wide = set("@mwMW")
    total = 0.0
    for ch in text:
        if ord(ch) > 0x2E80:
            total += 1.0
        elif ch in upper or ch.isdigit():
            total += 0.68
        elif ch in wide:
            total += 0.9
        elif ch in narrow:
            total += 0.3
        else:
            total += 0.56
    return total * size


def stars(width, height, count=9):
    """A few faint dots, so the button reads as a piece of night sky."""
    parts = []
    for i in range(count):
        x = round((i * 53 + width * 0.31) % (width - 12) + 6, 1)
        y = round((i * 29 + 7) % (height - 16) + 8, 1)
        r = 0.7 + (i % 3) * 0.3
        o = 0.18 + (i % 4) * 0.1
        parts.append(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{WHITE}" opacity="{o}"/>')
    return "\n  ".join(parts)


def icon(name, cx, cy, r=12):
    """White disc with a simple navy glyph, drawn around (cx, cy)."""
    disc = f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{WHITE}"/>'
    body = {
        "home": (
            f'<path d="M{cx-7} {cy-1} L{cx} {cy-8} L{cx+7} {cy-1} V{cy+7} H{cx-7} Z" fill="{BLUE}"/>'
        ),
        "mail": (
            f'<rect x="{cx-7}" y="{cy-4.5}" width="14" height="9" rx="1.5" fill="{PURPLE}"/>'
            f'<path d="M{cx-6.5} {cy-3.5} L{cx} {cy+1} L{cx+6.5} {cy-3.5}" '
            f'stroke="{WHITE}" stroke-width="1.3" fill="none"/>'
        ),
        "tv": (
            f'<rect x="{cx-7.5}" y="{cy-3.5}" width="15" height="10" rx="2.5" fill="{BLUE}"/>'
            f'<path d="M{cx-4} {cy-3} L{cx-6.5} {cy-7} M{cx+4} {cy-3} L{cx+6.5} {cy-7}" '
            f'stroke="{BLUE}" stroke-width="1.6" stroke-linecap="round"/>'
            f'<rect x="{cx-3.8}" y="{cy-0.2}" width="2" height="3.4" rx="1" fill="{WHITE}"/>'
            f'<rect x="{cx+1.8}" y="{cy-0.2}" width="2" height="3.4" rx="1" fill="{WHITE}"/>'
        ),
        "chat": (
            f'<path d="M{cx-7} {cy-6} H{cx+7} Q{cx+8.5} {cy-6} {cx+8.5} {cy-4.5} V{cy+2.5} '
            f'Q{cx+8.5} {cy+4} {cx+7} {cy+4} H{cx-2} L{cx-5.5} {cy+7.5} V{cy+4} H{cx-7} '
            f'Q{cx-8.5} {cy+4} {cx-8.5} {cy+2.5} V{cy-4.5} Q{cx-8.5} {cy-6} {cx-7} {cy-6} Z" fill="{PURPLE}"/>'
        ),
        "heart": (
            f'<path d="M{cx} {cy+6.5} C{cx-8.5} {cy+0.5} {cx-7} {cy-6.5} {cx-2.5} {cy-6.5} '
            f'C{cx-1} {cy-6.5} {cx-0.4} {cy-5.5} {cx} {cy-4.5} '
            f'C{cx+0.4} {cy-5.5} {cx+1} {cy-6.5} {cx+2.5} {cy-6.5} '
            f'C{cx+7} {cy-6.5} {cx+8.5} {cy+0.5} {cx} {cy+6.5} Z" fill="{PURPLE}"/>'
        ),
    }[name]
    return disc + body


def header(width, height, label):
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}" role="img" aria-label="{label}">
  <defs>
    <linearGradient id="g" x1="0" y1="0" x2="{width}" y2="0" gradientUnits="userSpaceOnUse">
      <stop offset="0" stop-color="{BLUE}"/>
      <stop offset="1" stop-color="{PURPLE}"/>
    </linearGradient>
  </defs>"""


def pill(filename, icon_name, label, height=40):
    """Round button with a gradient outline (second row of the screenshot)."""
    size = 15
    text_w = round(text_width(label, size))
    pad_left, gap, pad_right = 8, 12, 20
    width = pad_left + 24 + gap + text_w + pad_right
    svg = f"""{header(width, height, label)}
  <rect x="1" y="1" width="{width-2}" height="{height-2}" rx="{(height-2)/2}" fill="{NAVY}" stroke="url(#g)" stroke-width="1.5"/>
  {stars(width, height)}
  {icon(icon_name, pad_left + 12, height / 2)}
  <text x="{pad_left + 24 + gap}" y="{height/2 + size*0.36}" font-family="{FONT}" font-size="{size}" font-weight="700" fill="{TEXT}" textLength="{text_w}" lengthAdjust="spacingAndGlyphs">{label}</text>
</svg>
"""
    (OUT / filename).write_text(svg, encoding="utf-8")
    return width


def bar(filename, icon_name, label, message, height=38):
    """Rectangular two-part button (first row of the screenshot)."""
    size = 13
    label_w = round(text_width(label, size))
    message_w = round(text_width(message, size))
    pad_left, gap_icon, gap_label, gap_mid, pad_right = 10, 10, 12, 14, 18
    icon_cx = pad_left + 11
    label_x = icon_cx + 11 + gap_icon
    mid_x = label_x + label_w + gap_label
    message_x = mid_x + gap_mid
    width = message_x + message_w + pad_right
    cy = height / 2
    svg = f"""{header(width, height, f"{label} {message}")}
  <rect x="1" y="1" width="{width-2}" height="{height-2}" rx="4" fill="{NAVY}" stroke="url(#g)" stroke-width="1.5"/>
  {stars(width, height)}
  {icon(icon_name, icon_cx, cy, r=10)}
  <text x="{label_x}" y="{cy + size*0.36}" font-family="{FONT}" font-size="{size}" font-weight="700" fill="{TEXT}" textLength="{label_w}" lengthAdjust="spacingAndGlyphs">{label}</text>
  <line x1="{mid_x}" y1="7" x2="{mid_x}" y2="{height-7}" stroke="url(#g)" stroke-width="1.5" stroke-opacity="0.7"/>
  <text x="{message_x}" y="{cy + size*0.36}" font-family="{FONT}" font-size="{size}" font-weight="700" fill="{TEXT}" textLength="{message_w}" lengthAdjust="spacingAndGlyphs">{message}</text>
</svg>
"""
    (OUT / filename).write_text(svg, encoding="utf-8")
    return width


if __name__ == "__main__":
    made = [
        ("btn-home.svg", bar("btn-home.svg", "home", "HOME", "GITHUB.COM/ZNFOOE")),
        ("btn-mail.svg", bar("btn-mail.svg", "mail", "MAIL", "ZNFOOE@GMAIL.COM")),
        ("btn-bilibili.svg", pill("btn-bilibili.svg", "tv", "哔哩哔哩 BILIBILI")),
        ("btn-linuxdo.svg", pill("btn-linuxdo.svg", "chat", "LINUX DO")),
        ("btn-afdian.svg", pill("btn-afdian.svg", "heart", "爱发电 AFDIAN")),
    ]
    for name, width in made:
        print(f"{name:18s} width={width}")
