"""Put the website screenshots in a rounded frame with a gradient border.

Run:  python assets/gen_frames.py
Each entry maps a screenshot in assets/site/ to an SVG of the same size
that draws the picture with rounded corners and a 4 px blue-purple border.
"""

import base64
import re
import subprocess
from pathlib import Path

OUT = Path(__file__).resolve().parent
SITE = OUT / "site"
FFMPEG = "E:/Vibe/ffmpeg/ffmpeg.exe"
BORDER = 4
RADIUS = 16
STOPS = ("#4F8CFF", "#7B5CFF", "#A855F7", "#5BB8FF")

FRAMES = {
    "blog-home.jpg": "frame-blog-home.svg",
    "stsc-home.jpg": "frame-stsc-home.svg",
    "stsc-about.jpg": "frame-stsc-about.svg",
}


def image_size(path):
    info = subprocess.run([FFMPEG, "-hide_banner", "-i", str(path)], capture_output=True, text=True, errors="ignore").stderr
    return map(int, re.search(r"Video:.*?(\d{2,5})x(\d{2,5})", info).groups())


def frame(src, dst):
    w, h = image_size(src)
    data = base64.b64encode(src.read_bytes()).decode()
    half = BORDER / 2
    stops = "".join(
        f'<stop offset="{i / (len(STOPS) - 1):.3f}" stop-color="{c}"/>' for i, c in enumerate(STOPS)
    )
    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="网站截图">
  <defs>
    <linearGradient id="b" x1="0" y1="0" x2="{w}" y2="{h}" gradientUnits="userSpaceOnUse">{stops}</linearGradient>
    <clipPath id="c"><rect x="{BORDER}" y="{BORDER}" width="{w - 2 * BORDER}" height="{h - 2 * BORDER}" rx="{RADIUS - BORDER}"/></clipPath>
  </defs>
  <rect x="0" y="0" width="{w}" height="{h}" rx="{RADIUS}" fill="#0B0D24"/>
  <image x="{BORDER}" y="{BORDER}" width="{w - 2 * BORDER}" height="{h - 2 * BORDER}" clip-path="url(#c)" xlink:href="data:image/jpeg;base64,{data}"/>
  <rect x="{half}" y="{half}" width="{w - BORDER}" height="{h - BORDER}" rx="{RADIUS - half}" fill="none" stroke="url(#b)" stroke-width="{BORDER}"/>
</svg>
"""
    dst.write_text(svg, encoding="utf-8")
    return w, h, dst.stat().st_size


if __name__ == "__main__":
    for src, dst in FRAMES.items():
        w, h, size = frame(SITE / src, OUT / dst)
        print(f"{dst:22s} {w}x{h}  {size // 1024} KB")
