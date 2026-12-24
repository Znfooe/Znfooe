"""Generate the labelled skill badges shown at the bottom of the profile.

Run:  python assets/gen_skills.py
Each badge is a dark rounded tile with a brand icon, followed by the name in
white, in the style of mayhemantt's profile. Icon sources (assets/skills/src):
  - skillicons.dev files for most tools (downloaded once, so nothing is
    fetched when the page is viewed);
  - comfy.svg, the ComfyUI mark from comfy.org;
  - openai.svg, the OpenAI mark, used for Codex.
"""

import re
from pathlib import Path

OUT = Path(__file__).resolve().parent
SRC = OUT / "skills" / "src"
TILE = "#242938"
WHITE = "#FFFFFF"
FONT = "'Segoe UI', 'Microsoft YaHei', Arial, sans-serif"
H = 48

# (output name, label, source file or None for a custom icon)
SKILLS = [
    ("npm", "npm", "npm.svg"),
    ("vscode", "VS Code", "vscode.svg"),
    ("vue", "Vue", "vue.svg"),
    ("react", "React", "react.svg"),
    ("rust", "Rust", "rust.svg"),
    ("cloudflare", "Cloudflare", "cloudflare.svg"),
    ("codex", "Codex", None),
    ("java", "Java", "java.svg"),
    ("python", "Python", "python.svg"),
    ("adobe", "Adobe", "photoshop.svg"),
    ("postgres", "PostgreSQL", "postgres.svg"),
    ("comfyui", "ComfyUI", None),
    ("blender", "Blender", "blender.svg"),
]


def text_width(text, size):
    upper = set("ABCDEFGHIJKLMNOPQRSTUVWXYZ")
    narrow = set("iljItfr.,:;'|! ")
    wide = set("@mwMW")
    total = 0.0
    for ch in text:
        if ch in upper or ch.isdigit():
            total += 0.66
        elif ch in wide:
            total += 0.9
        elif ch in narrow:
            total += 0.3
        else:
            total += 0.55
    return total * size


def nested(name, box=None, extra=""):
    """A source icon as a nested <svg> placed in the 48x48 tile."""
    t = (SRC / name).read_text(encoding="utf-8").strip()
    t = re.sub(r"^<\?xml[^>]*>", "", t)
    t = re.sub(r"<title>.*?</title>", "", t, flags=re.S)
    if box:
        head = re.search(r"<svg[^>]*>", t).group(0)
        t = t.replace(head, re.sub(r'viewBox="[^"]*"', f'viewBox="{box}"', head), 1)
    head = re.search(r"<svg[^>]*>", t).group(0)
    attrs = 'x="0" y="0" width="48" height="48"'
    head2 = re.sub(r'\s(width|height)="[^"]*"', "", head)
    head2 = head2.replace("<svg", f"<svg {attrs}", 1)
    return t.replace(head, head2, 1).replace("currentColor", WHITE)


def icon(src, name):
    if name == "codex":
        # OpenAI mark (24x24), shrunk a little so it sits like the other icons
        return nested("openai.svg", box="-5.5 -5.5 35 35")
    if name == "comfyui":
        # ComfyUI mark: keep only the yellow shape, drop its own square
        t = nested("comfy.svg", box="-7 -7 62 62")
        return re.sub(r'<rect[^>]*fill="#211927"[^>]*/>', "", t)
    return nested(src)


def badge(out, label, src, name):
    size = 15
    tw = round(text_width(label, size))
    pad_l, pad_r = 12, 14
    width = H + pad_l + tw + pad_r
    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{H}" viewBox="0 0 {width} {H}" role="img" aria-label="{label}">
  <rect width="{width}" height="{H}" rx="11.25" fill="{TILE}"/>
  {icon(src, name)}
  <text x="{H + pad_l}" y="{H / 2 + size * 0.36:.1f}" font-family="{FONT}" font-size="{size}" font-weight="600" fill="{WHITE}" textLength="{tw}" lengthAdjust="spacingAndGlyphs">{label}</text>
</svg>
"""
    (OUT / "skills" / f"{out}.svg").write_text(svg, encoding="utf-8")
    return width


if __name__ == "__main__":
    total = 0
    for out, label, src in SKILLS:
        w = badge(out, label, src, out)
        total += w
        print(f"{out:12s} {label:12s} width={w}")
    print("total width", total)
