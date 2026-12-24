"""Generate the labelled skill badges shown at the bottom of the profile.

Run:  python assets/gen_skills.py
Each badge has two parts: a white square with the brand icon on the left and
a black strip with the name on the right, the name written in the brand colour. Icon sources (assets/skills/src):
  - skillicons.dev files for most tools (downloaded once, so nothing is
    fetched when the page is viewed);
  - comfy.svg, the ComfyUI mark from comfy.org;
  - openai.svg, the OpenAI mark, used for Codex;
  - adobe-mark.svg, Adobe's own logo.
"""

import re
from pathlib import Path

OUT = Path(__file__).resolve().parent
SRC = OUT / "skills" / "src"
TILE = "#242938"   # used to darken icon parts that are white on a dark background
PAPER = "#FFFFFF"  # left square
INK = "#000000"    # right strip and the outline around the whole badge
ICON = 34          # icon size inside the square
FONT = "'Segoe UI', 'Microsoft YaHei', Arial, sans-serif"
H = 48

# (output name, label, source file or None, name colour, colour for white parts of the icon)
# The last item is None when the white parts should stay white.
SKILLS = [
    ("npm", "npm", "npm.svg", "#CB3837", None),
    ("vscode", "VS Code", "vscode.svg", "#2489CA", None),
    ("vue", "Vue", "vue.svg", "#41B883", "#35495E"),
    ("react", "React", "react.svg", "#00D8FF", None),
    ("rust", "Rust", "rust.svg", "#E43717", None),
    ("cloudflare", "Cloudflare", "cloudflare.svg", "#F38020", None),
    ("codex", "Codex", None, "#FFFFFF", None),
    ("java", "Java", "java.svg", "#F58219", "#5382A1"),
    ("python", "Python", "python.svg", "#3776AB", None),
    ("adobe", "Adobe", None, "#EB1000", None),
    ("postgres", "PostgreSQL", "postgres.svg", "#336791", None),
    ("comfyui", "ComfyUI", None, "#C3D600", None),
    ("blender", "Blender", "blender.svg", "#EA7600", None),
]


def text_width(text, size):
    upper = set("ABCDEFGHIJKLMNOPQRSTUVWXYZ")
    narrow = set("iljItfr.,:;'|! ")
    wide = set("@mwMW")
    total = 0.0
    for ch in text:
        if ch in upper or ch.isdigit():
            total += 0.7
        elif ch in wide:
            total += 0.9
        elif ch in narrow:
            total += 0.3
        else:
            total += 0.58
    return total * size


def clean(t, white_to):
    """Drop the dark tile and, if asked, darken the white parts of the icon."""
    t = re.sub(r'<(?:path|rect)[^>]*fill="#242938"[^>]*/>', "", t)
    if white_to:
        t = re.sub(r'fill="(?:#fff(?:fff)?|white)"', f'fill="{white_to}"', t)
    return t


def nested(name, box=None):
    """A source icon as a nested <svg> centred in the white square."""
    t = (SRC / name).read_text(encoding="utf-8").strip()
    t = re.sub(r"^<\?xml[^>]*>", "", t)
    t = re.sub(r"<title>.*?</title>", "", t, flags=re.S)
    head = re.search(r"<svg[^>]*>", t).group(0)
    if box:
        t = t.replace(head, re.sub(r'viewBox="[^"]*"', f'viewBox="{box}"', head), 1)
    head = re.search(r"<svg[^>]*>", t).group(0)
    off = (H - ICON) / 2
    head2 = re.sub(r'\s(width|height)="[^"]*"', "", head)
    head2 = head2.replace("<svg", f'<svg x="{off}" y="{off}" width="{ICON}" height="{ICON}"', 1)
    return t.replace(head, head2, 1).replace("currentColor", "#111111")


def icon(src, name, white_to):
    if name == "codex":
        # OpenAI mark (24x24), shrunk a little so it sits like the other icons
        return nested("openai.svg", box="-3 -3 30 30")
    if name == "adobe":
        # Adobe's own "A" mark (the red triangle), from the LobeHub icon set
        return nested("adobe-mark.svg", box="-0.5 -0.5 25 25").replace("#111111", "#EB1000")
    if name == "comfyui":
        # ComfyUI mark: keep only the shape, drop its own square, use a deeper lime
        t = nested("comfy.svg", box="-7 -7 62 62")
        t = re.sub(r'<rect[^>]*fill="#211927"[^>]*/>', "", t)
        return t.replace("#F2FF59", "#A8B800")
    return clean(nested(src), white_to)


def badge(out, label, src, colour, white_to):
    size = 16
    tw = round(text_width(label, size))
    pad_l, pad_r = 12, 14
    width = H + pad_l + tw + pad_r
    r = 10
    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{H}" viewBox="0 0 {width} {H}" role="img" aria-label="{label}">
  <path d="M{r} 0H{H}V{H}H{r}A{r} {r} 0 0 1 0 {H - r}V{r}A{r} {r} 0 0 1 {r} 0Z" fill="{PAPER}"/>
  <path d="M{H} 0H{width - r}A{r} {r} 0 0 1 {width} {r}V{H - r}A{r} {r} 0 0 1 {width - r} {H}H{H}Z" fill="{INK}"/>
  {icon(src, out, white_to)}
  <rect x="0.75" y="0.75" width="{width - 1.5}" height="{H - 1.5}" rx="{r}" fill="none" stroke="{INK}" stroke-width="1.5"/>
  <text x="{H + pad_l}" y="{H / 2 + size * 0.36:.1f}" font-family="{FONT}" font-size="{size}" font-weight="700" fill="{colour}" textLength="{tw}" lengthAdjust="spacingAndGlyphs">{label}</text>
</svg>
"""
    (OUT / "skills" / f"{out}.svg").write_text(svg, encoding="utf-8")
    return width


if __name__ == "__main__":
    total = 0
    for out, label, src, colour, white_to in SKILLS:
        w = badge(out, label, src, colour, white_to)
        total += w
        print(f"{out:12s} {label:12s} width={w}")
    print("total width", total)
