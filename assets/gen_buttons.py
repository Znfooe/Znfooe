"""Generate the blue-purple "starry night" buttons used in the profile README.

Run:  python assets/gen_buttons.py
The URL of each button lives in README.md, not here,
so this script only controls the look and the text of the buttons.

Brand shapes come from simple-icons (assets/brand_paths.json, CC0).
The LINUX DO logo is its own three-colour disc, so it is drawn directly.
"""

import base64
import json
from pathlib import Path

NAVY = "#0B0D24"        # button background (deep night sky)
BLUE = "#4F8CFF"        # border gradient start
PURPLE = "#A855F7"      # border gradient end
TEXT = "#EDE9FF"        # default label text
# Label colours: HOME / MAIL were picked to sit in the blue-purple theme,
# the rest are the brands' own colours lifted a little so they read on navy.
HOME_TEXT = "#7FB4FF"
MAIL_TEXT = "#C4A6FF"
BILIBILI_TEXT = "#FF85AD"
LINUXDO_TEXT = "#FFC53D"
AFDIAN_TEXT = "#B98AFF"
IDCFLARE_TEXT = "#FF9E9E"
WHITE = "#FFFFFF"
FONT = "Segoe UI, Arial, sans-serif"
OUT = Path(__file__).resolve().parent
BRAND = json.loads((OUT / "brand_paths.json").read_text(encoding="utf-8"))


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


def brand(name, cx, cy, disc_r, icon_size, color):
    """White disc carrying a brand glyph in its brand colour."""
    d = BRAND[name]["d"]
    x = cx - icon_size / 2
    y = cy - icon_size / 2
    return (
        f'<circle cx="{cx}" cy="{cy}" r="{disc_r}" fill="{WHITE}"/>'
        f'<g transform="translate({x:.2f} {y:.2f}) scale({icon_size / 24:.4f})">'
        f'<path d="{d}" fill="{color}"/></g>'
    )


def icon(name, cx, cy, r=12, icon_size=14):
    if name == "bilibili":
        return brand("bilibili", cx, cy, r, icon_size, "#00A1D6")
    if name == "afdian":
        return brand("afdian", cx, cy, r, icon_size, "#946CE6")
    if name == "gmail":
        return brand("gmail", cx, cy, r, icon_size, "#EA4335")
    if name == "github":
        return brand("github", cx, cy, r, icon_size, "#181717")
    if name == "home":
        s = icon_size * 0.9
        x, y = cx - s / 2, cy - s / 2
        return (
            f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{WHITE}"/>'
            f'<g transform="translate({x:.2f} {y:.2f}) scale({s / 24:.4f})" fill="none" '
            f'stroke="{BLUE}" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round">'
            f'<path d="M3 10l9-7 9 7v10a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2z"/>'
            f'<path d="M9 22V12h6v10"/></g>'
        )
    if name == "idcflare":
        # IDC Flare mark: a red disc with a white "IF" (the site itself blocks
        # direct downloads, so it is redrawn in its brand red).
        return (
            f'<circle cx="{cx}" cy="{cy}" r="{r + 0.5}" fill="#B31212"/>'
            f'<text x="{cx - 0.5}" y="{cy + 5.2}" text-anchor="middle" font-family="{FONT}" '
            f'font-size="14" font-weight="900" letter-spacing="-0.6" fill="{WHITE}">IF</text>'
            f'<circle cx="{cx + 7.2}" cy="{cy + 4.6}" r="1.5" fill="{WHITE}"/>'
        )
    if name == "linuxdo":
        # Official mark: black / white / yellow disc, drawn on its own.
        s = 2 * r + 1
        x, y = cx - s / 2, cy - s / 2
        return (
            f'<g transform="translate({x:.2f} {y:.2f}) scale({s / 100:.4f})">'
            f'<circle cx="50" cy="50" r="45" fill="#EFEFEF"/>'
            f'<path d="M50,92.3c16.64,0,31.03-9.61,37.94-23.57H12.06c6.91,13.97,21.3,23.57,37.94,23.57Z" fill="#FEB005"/>'
            f'<path d="M50,7.7c-16.64,0-31.03,9.61-37.94,23.57h75.88c-6.91-13.97-21.3-23.57-37.94-23.57Z" fill="#1E1E20"/>'
            f'</g>'
        )
    raise ValueError(name)


def header(width, height, label):
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}" role="img" aria-label="{label}">
  <defs>
    <linearGradient id="g" x1="0" y1="0" x2="{width}" y2="0" gradientUnits="userSpaceOnUse">
      <stop offset="0" stop-color="{BLUE}"/>
      <stop offset="1" stop-color="{PURPLE}"/>
    </linearGradient>
  </defs>"""


def pill(filename, icon_name, label, height=40, text_color=TEXT):
    """Round button with a gradient outline (second row of the screenshot)."""
    size = 15
    text_w = round(text_width(label, size))
    pad_left, gap, pad_right = 8, 12, 20
    width = pad_left + 24 + gap + text_w + pad_right
    svg = f"""{header(width, height, label)}
  <rect x="1" y="1" width="{width-2}" height="{height-2}" rx="{(height-2)/2}" fill="{NAVY}" stroke="url(#g)" stroke-width="1.5"/>
  {stars(width, height)}
  {icon(icon_name, pad_left + 12, height / 2)}
  <text x="{pad_left + 24 + gap}" y="{height/2 + size*0.36}" font-family="{FONT}" font-size="{size}" font-weight="700" fill="{text_color}" textLength="{text_w}" lengthAdjust="spacingAndGlyphs">{label}</text>
</svg>
"""
    (OUT / filename).write_text(svg, encoding="utf-8")
    return width


def bar(filename, icon_name, label, message, height=38, text_color=TEXT):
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
  {icon(icon_name, icon_cx, cy, r=10, icon_size=12)}
  <text x="{label_x}" y="{cy + size*0.36}" font-family="{FONT}" font-size="{size}" font-weight="700" fill="{text_color}" textLength="{label_w}" lengthAdjust="spacingAndGlyphs">{label}</text>
  <line x1="{mid_x}" y1="7" x2="{mid_x}" y2="{height-7}" stroke="url(#g)" stroke-width="1.5" stroke-opacity="0.7"/>
  <text x="{message_x}" y="{cy + size*0.36}" font-family="{FONT}" font-size="{size}" font-weight="700" fill="{text_color}" textLength="{message_w}" lengthAdjust="spacingAndGlyphs">{message}</text>
</svg>
"""
    (OUT / filename).write_text(svg, encoding="utf-8")
    return width


def image_pill(filename, label, image, img_size, crop_center, crop_height, text_color, mark_height, height=44):
    """Larger pill whose icon is cropped from a brand image.

    image       file name inside assets/site/
    img_size    (width, height) of that image
    crop_center (x, y) centre of the part to show, in image pixels
    crop_height height of that part, in image pixels
    mark_height how tall the part is drawn, inside the white disc
    """
    data = base64.b64encode((OUT / "site" / image).read_bytes()).decode()
    size = 16
    text_w = round(text_width(label, size))
    pad_left, gap, pad_right = 10, 14, 24
    width = pad_left + 28 + gap + text_w + pad_right
    cx, cy = pad_left + 14, height / 2
    s = mark_height / crop_height
    img_w, img_h = img_size[0] * s, img_size[1] * s
    img_x, img_y = cx - crop_center[0] * s, cy - crop_center[1] * s
    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="{width}" height="{height}" viewBox="0 0 {width} {height}" role="img" aria-label="{label}">
  <defs>
    <linearGradient id="g" x1="0" y1="0" x2="{width}" y2="0" gradientUnits="userSpaceOnUse">
      <stop offset="0" stop-color="{BLUE}"/>
      <stop offset="1" stop-color="{PURPLE}"/>
    </linearGradient>
    <clipPath id="c"><circle cx="{cx}" cy="{cy}" r="14"/></clipPath>
  </defs>
  <rect x="1" y="1" width="{width-2}" height="{height-2}" rx="{(height-2)/2}" fill="{NAVY}" stroke="url(#g)" stroke-width="1.5"/>
  {stars(width, height, 11)}
  <circle cx="{cx}" cy="{cy}" r="14" fill="{WHITE}"/>
  <image x="{img_x:.2f}" y="{img_y:.2f}" width="{img_w:.2f}" height="{img_h:.2f}" clip-path="url(#c)" xlink:href="data:image/png;base64,{data}"/>
  <text x="{pad_left + 28 + gap}" y="{cy + size*0.36}" font-family="{FONT}" font-size="{size}" font-weight="700" fill="{text_color}" textLength="{text_w}" lengthAdjust="spacingAndGlyphs">{label}</text>
</svg>
"""
    (OUT / filename).write_text(svg, encoding="utf-8")
    return width


if __name__ == "__main__":
    made = [
        ("btn-home.svg", bar("btn-home.svg", "home", "HOME", "GITHUB.COM/ZNFOOE", text_color=HOME_TEXT)),
        ("btn-mail.svg", bar("btn-mail.svg", "gmail", "MAIL", "ZNFOOE@GMAIL.COM", text_color=MAIL_TEXT)),
        ("btn-bilibili.svg", pill("btn-bilibili.svg", "bilibili", "哔哩哔哩 BILIBILI", text_color=BILIBILI_TEXT)),
        ("btn-linuxdo.svg", pill("btn-linuxdo.svg", "linuxdo", "LINUX DO", text_color=LINUXDO_TEXT)),
        ("btn-afdian.svg", pill("btn-afdian.svg", "afdian", "爱发电 AFDIAN", text_color=AFDIAN_TEXT)),
        ("btn-idcflare.svg", pill("btn-idcflare.svg", "idcflare", "IDC FLARE", text_color=IDCFLARE_TEXT)),
    ]
    # Blog icon (96x96 avatar): the drawing fills x 4-90, y 5-91.
    made.append(("btn-blog.svg", image_pill(
        "btn-blog.svg", "Znfooe友链", "blog-icon.png", (96, 96), (47, 48), 86, "#B4A0FF", mark_height=27)))
    # STSC logo (360x126): only the "S" mark is shown, box x 40-98, y 25-91.
    made.append(("btn-stsc.svg", image_pill(
        "btn-stsc.svg", "中大纺织供应链", "sinoda-logo.png", (360, 126), (69.5, 58.5), 67, "#F0C75E", mark_height=20)))
    for name, width in made:
        print(f"{name:18s} width={width}")
