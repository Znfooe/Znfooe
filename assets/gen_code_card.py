"""Generate the terminal-style code card shown in the profile README.

Run:  python assets/gen_code_card.py
Edit FIELDS below to change what the card says.
"""

from pathlib import Path

NAVY = "#0C0C12"      # near-black, like the reference card
BLUE = "#4F8CFF"
PURPLE = "#A855F7"
KEYWORD = "#A855F7"   # const
NAME = "#82AAFF"      # znfooe
KEY = "#89DDFF"       # whoami, roles, ...
STRING = "#C4A6FF"    # "..." values (purple instead of the reference gold)
PUNCT = "#89DDFF"     # = { } [ ] : ,
PLAIN = "#EDE9FF"
WHITE = "#FFFFFF"
FONT = "Cascadia Code, Consolas, Menlo, monospace"
OUT = Path(__file__).resolve().parent
TITLE = "znfooe.js"

# What the card says: (key, [values]).
FIELDS = [
    ("whoami", ["软件技术", "CSGO2 军校毕业"]),
    ("ai", ["Codex 深度使用者", "Vibe 2 年经验", "独立开发者"]),
    ("stack", ["Rust 全栈开发", "Java 老本行"]),
    ("building", ["搭建一些框架", "设计一些规范", "创造一些 BUG"]),
    ("shipping", ["Web 开发", "Desktop 开发", "App 开发", "小程序开发"]),
    ("design", ["UIUX 热爱者 (学习中)", "使用一些 DESIGN.md", "套用一些组件"]),
    ("ops", ["CI/CD 一些流程", "研究一些服务器"]),
]

SIZE = 14
LINE_H = 28
PAD_X = 30
TITLE_H = 46
PAD_TOP = 20
PAD_BOTTOM = 26
INDENT = 2 * SIZE          # two spaces


def char_w(ch):
    return SIZE * (1.0 if ord(ch) > 0x2E80 else 0.6)


def run_w(text):
    return sum(char_w(c) for c in text)


def esc(text):
    return text.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def lines():
    """The card as a list of lines, each a list of (text, colour)."""
    out = [[("const ", KEYWORD), ("znfooe", NAME), (" ", PUNCT), ("=", PUNCT), (" ", PUNCT), ("{", PUNCT)]]
    key_w = max(run_w(k) for k, _ in FIELDS)
    for key, values in FIELDS:
        runs = [(" " * 2, PUNCT), (key, KEY), (":", PUNCT)]
        pad = key_w - run_w(key) + run_w("   ")
        runs.append((" " * max(1, round(pad / (SIZE * 0.6))), PUNCT))
        runs.append(("[", PUNCT))
        for i, v in enumerate(values):
            if i:
                runs.append((", ", PUNCT))
            runs.append(('"' + v + '"', STRING))
        runs.append(("]", PUNCT))
        if (key, values) != FIELDS[-1]:
            runs.append((",", PUNCT))
        out.append(runs)
    out.append([(("};"), PUNCT)])
    return out


def stars(width, height, count=26):
    parts = []
    for i in range(count):
        x = round((i * 97 + 41) % (width - 16) + 8, 1)
        y = round((i * 53 + 23) % (height - 16) + 8, 1)
        r = 0.6 + (i % 3) * 0.35
        o = 0.05 + (i % 4) * 0.035
        parts.append(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{WHITE}" opacity="{o}"/>')
    return "\n  ".join(parts)


def render():
    body = lines()
    code_w = max(sum(run_w(t) for t, _ in line) for line in body)
    width = round(PAD_X * 2 + code_w)
    height = TITLE_H + PAD_TOP + LINE_H * len(body) + PAD_BOTTOM
    parts = []
    parts.append(
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" '
        f'viewBox="0 0 {width} {height}" role="img" aria-label="{TITLE}: 关于 Znfooe">'
    )
    parts.append(
        f'  <defs>\n'
        f'    <linearGradient id="b" x1="0" y1="0" x2="{width}" y2="{height}" gradientUnits="userSpaceOnUse">'
        f'<stop offset="0" stop-color="{BLUE}"/><stop offset="1" stop-color="{PURPLE}"/></linearGradient>\n'
        f'    <radialGradient id="g1" cx="0.15" cy="0" r="0.8"><stop offset="0" stop-color="{BLUE}" stop-opacity="0.28"/>'
        f'<stop offset="1" stop-color="{BLUE}" stop-opacity="0"/></radialGradient>\n'
        f'    <radialGradient id="g2" cx="1" cy="1" r="0.8"><stop offset="0" stop-color="{PURPLE}" stop-opacity="0.34"/>'
        f'<stop offset="1" stop-color="{PURPLE}" stop-opacity="0"/></radialGradient>\n'
        f'  </defs>'
    )
    parts.append(
        f'  <rect x="1" y="1" width="{width-2}" height="{height-2}" rx="12" fill="{NAVY}" stroke="url(#b)" stroke-width="1.5"/>'
    )
    parts.append(f"  {stars(width, height)}")
    for i, c in enumerate(("#FF5F57", "#FEBC2E", "#28C840")):
        parts.append(f'  <circle cx="{PAD_X + 2 + i * 20}" cy="{TITLE_H / 2}" r="6.5" fill="{c}"/>')
    parts.append(
        f'  <text x="{width / 2}" y="{TITLE_H / 2 + 4.5}" text-anchor="middle" font-family="{FONT}" '
        f'font-size="12.5" fill="{PLAIN}" fill-opacity="0.75">{esc(TITLE)}</text>'
    )
    parts.append(f'  <line x1="0" y1="{TITLE_H}" x2="{width}" y2="{TITLE_H}" stroke="url(#b)" stroke-width="1" stroke-opacity="0.45"/>')
    base_y = TITLE_H + PAD_TOP
    for n, line in enumerate(body):
        y = base_y + n * LINE_H + LINE_H * 0.68
        # A tspan made only of spaces would be collapsed, so same-coloured runs
        # are joined and any run of spaces is glued to the text that follows it.
        merged = []
        for text, colour in line:
            if merged and merged[-1][1] == colour:
                merged[-1] = (merged[-1][0] + text, colour)
            else:
                merged.append((text, colour))
        runs = []
        pending = ""
        for text, colour in merged:
            if text.strip():
                runs.append((pending + text, colour))
                pending = ""
            else:
                pending += text
        spans = [f'<tspan fill="{colour}">{esc(text)}</tspan>' for text, colour in runs]
        parts.append(f'  <text x="{PAD_X}" y="{y}" font-family="{FONT}" font-size="{SIZE}" xml:space="preserve">{"".join(spans)}</text>')
    parts.append("</svg>")
    return "\n".join(parts) + "\n", width, height


def divider(title, filename):
    """A section title as a black pill with a gradient outline.

    A pill is used because the README can be shown on a white page (light mode),
    where plain light-coloured text would disappear.
    """
    size, spacing, pad = 13, 3, 26
    text_w = round(sum((1.0 if ord(c) > 0x2E80 else 0.68) * size + spacing for c in title) - spacing)
    width, height = text_w + pad * 2, 36
    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}" role="img" aria-label="{title}">
  <defs>
    <linearGradient id="g" x1="0" y1="0" x2="{width}" y2="0" gradientUnits="userSpaceOnUse">
      <stop offset="0" stop-color="{BLUE}"/><stop offset="1" stop-color="{PURPLE}"/>
    </linearGradient>
  </defs>
  <rect x="1" y="1" width="{width-2}" height="{height-2}" rx="{(height-2)/2}" fill="{NAVY}" stroke="url(#g)" stroke-width="1.5"/>
  <text x="{width/2}" y="{height/2 + size*0.36}" text-anchor="middle" font-family="{FONT}" font-size="{size}" font-weight="700" letter-spacing="{spacing}" fill="{PLAIN}">{esc(title)}</text>
</svg>
"""
    (OUT / filename).write_text(svg, encoding="utf-8")


def line(filename, width=720, height=18):
    """A thin blue-to-purple rule used to separate sections."""
    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}" role="img" aria-label="divider">
  <defs>
    <linearGradient id="l" x1="0" y1="0" x2="{width}" y2="0" gradientUnits="userSpaceOnUse">
      <stop offset="0" stop-color="{BLUE}" stop-opacity="0"/>
      <stop offset="0.2" stop-color="{BLUE}"/>
      <stop offset="0.8" stop-color="{PURPLE}"/>
      <stop offset="1" stop-color="{PURPLE}" stop-opacity="0"/>
    </linearGradient>
  </defs>
  <rect x="0" y="{height/2 - 0.75}" width="{width}" height="1.5" fill="url(#l)"/>
  <path d="M{width/2} {height/2 - 5} L{width/2 + 5} {height/2} L{width/2} {height/2 + 5} L{width/2 - 5} {height/2} Z" fill="{NAVY}" stroke="{PURPLE}" stroke-width="1.2"/>
</svg>
"""
    (OUT / filename).write_text(svg, encoding="utf-8")


if __name__ == "__main__":
    svg, w, h = render()
    (OUT / "code-card.svg").write_text(svg, encoding="utf-8")
    divider("ABOUT ME", "divider-about.svg")
    line("divider-line.svg")
    divider("MY WEBSITE", "divider-site.svg")
    divider("MY BLOG", "divider-blog.svg")
    print(f"code-card.svg width={w} height={h}")
