"""Generate the Chinese "typewriter" animation shown under the profile title.

Run:  python assets/gen_typing.py
Edit LINES to change the sentences. Each one is typed out, held, deleted,
then the next one starts. The list is played in a shuffled order so that
neighbouring sentences feel unrelated, but the order itself is fixed
(a plain SVG cannot pick truly random sentences).
"""

from pathlib import Path

OUT = Path(__file__).resolve().parent
WIDTH, HEIGHT = 600, 44
SIZE = 22

FONT = '"Microsoft YaHei", "PingFang SC", "Noto Sans SC", "Segoe UI", sans-serif'
TYPE_S, HOLD_S, DELETE_S, GAP_S = 0.11, 1.8, 0.05, 0.25

# AI-circle internet jokes. The first one was chosen by the profile owner.
LINES = [
    "大肥鱼爱吃大米饭",
    "你是一个资深的大模型，请认真思考",
    "Agent 跑了三小时，改了一行代码",
    "这不是 Bug，是模型的创意",
    "9.11 比 9.9 大，大模型说的",
    "一句提示词，半天 Debug",
    "AI 味太重了，重写",
    "妈妈生的，AI 画的",
    "让我先重启一下试试",
    "模型一升级，提示词全作废",
    "先让它思考，思考完再报错",
    "预算充足，上下文不足",
    "Vibe Coding，出了问题别找我",
    "Strawberry 里有几个 r",
    "赛博菩萨，有求必应",
    "我有一个朋友，他想问问 API 价格",
    "在吗？在的，一直在的",
    "智能体正在思考…请勿打扰",
]


def char_w(ch):
    """Rough advance width of one character in the bold UI font."""
    if ch == " ":
        return 0.3
    if ord(ch) > 0x2E80 or ch in "，。！？…；：（）“”":
        return 1.0
    if ch in "iljI.,:;'|!()":
        return 0.3
    if ch in "mwMW@":
        return 0.95
    if ch.isupper():
        return 0.7
    if ch.isdigit():
        return 0.6
    return 0.56


def esc(text):
    return text.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def shuffled(items):
    """Deterministic shuffle: take every 7th item, wrapping around."""
    out, i = [], 0
    while len(out) < len(items):
        if items[i] not in out:
            out.append(items[i])
        i = (i + 7) % len(items)
    return out


def build():
    order = shuffled(LINES)
    durations = [len(s) * (TYPE_S + DELETE_S) + HOLD_S + GAP_S for s in order]
    total = sum(durations)
    parts = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{WIDTH}" height="{HEIGHT}" viewBox="0 0 {WIDTH} {HEIGHT}" role="img" aria-label="AI 圈热梗">',
        '  <defs>',
        '    <linearGradient id="t" x1="0" y1="0" x2="1" y2="0">',
        '      <stop offset="0" stop-color="#4F6BFF"/><stop offset="1" stop-color="#8B45E8"/>',
        '    </linearGradient>',
        '  </defs>',
    ]
    start = 0.0
    for s, d in zip(order, durations):
        widths = [char_w(c) * SIZE for c in s]
        x = (WIDTH - sum(widths)) / 2
        for i, (ch, w) in enumerate(zip(s, widths)):
            on = (start + i * TYPE_S) / total
            typed = start + len(s) * TYPE_S + HOLD_S
            off = (typed + i * DELETE_S) / total
            parts.append(
                f'  <text x="{x:.1f}" y="{HEIGHT / 2 + SIZE * 0.36:.1f}" font-family=\'{FONT}\' font-size="{SIZE}" '
                f'font-weight="700" fill="url(#t)" opacity="0">{esc(ch)}'
                f'<animate attributeName="opacity" values="0;1;0" keyTimes="0;{on:.6f};{off:.6f}" '
                f'calcMode="discrete" dur="{total:.3f}s" repeatCount="indefinite"/></text>'
            )
            x += w
        start += d
    parts.append("</svg>")
    return "\n".join(parts) + "\n", total, order


if __name__ == "__main__":
    svg, total, order = build()
    (OUT / "typing.svg").write_text(svg, encoding="utf-8")
    print(f"typing.svg: {len(order)} lines, loop {total:.1f}s, {svg.count('<text')} glyphs, {len(svg) / 1024:.0f} KB")
    print("order:", " / ".join(order[:4]), "...")
