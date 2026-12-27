"""Build the self-contained GitHub profile header: python assets/gen_banner.py.

The transparent atlas holds 80 rendered Blender poses in row-major order.
The SVG timeline reuses resting and nodding frames. No scripts or remote
dependencies are required to view it.
"""
import base64
import random
from html import escape as esc
from pathlib import Path

OUT = Path(__file__).resolve().parent
W, H = 880, 300
NAME_TEXT = "Znfooe"
TAGLINE = "哈基米南北绿豆"
PROMPT = "~/znfooe $ whoami"
MONO = "Consolas, 'Cascadia Code', 'Courier New', monospace"
UI = "'Segoe UI', 'Microsoft YaHei', 'PingFang SC', sans-serif"
COLS, ROWS = 10, 8
CELL_W, CELL_H = 396, 330
IDLE_S = 8


def atlas():
    data = base64.b64encode((OUT / "starwish.webp").read_bytes()).decode("ascii")
    return (f'<image id="starwish" width="{COLS * CELL_W}" height="{ROWS * CELL_H}" '
            f'xlink:href="data:image/webp;base64,{data}"/>')


def poses():
    """20 fps: nod, follow a meteor, wave, settle, nod. Both eyes stay open."""
    nod = list(range(1, 12))
    frames = ([0] * 12 + nod + [0] * 13 + list(range(12, 80)) +
              [0] * 22 + nod + [0] * 23)
    assert len(frames) == IDLE_S * 20
    return ";".join(f"{-(i % COLS) * CELL_W} {-(i // COLS) * CELL_H}" for i in frames)


def ease(attribute, values, times, transform=""):
    tag = "animateTransform" if transform else "animate"
    kind = f' type="{transform}"' if transform else ""
    curves = ";".join([".42 0 .58 1"] * times.count(";"))
    return (f'<{tag} attributeName="{attribute}"{kind} values="{values}" '
            f'keyTimes="{times}" keySplines="{curves}" calcMode="spline" '
            f'dur="{IDLE_S}s" repeatCount="indefinite"/>')


def actor():
    breath = ease("transform", "0 0;0 -4;0 0;-2 -3;0 1;1 -4;0 0",
                  "0;.12;.25;.42;.59;.8;1", "translate")
    sway = ease("transform", "0 195 296;.7 195 296;0 195 296;-1.4 195 296;0 195 296;.9 195 296;0 195 296",
                "0;.16;.28;.46;.65;.83;1", "rotate")
    return f'''<g transform="translate(478 -6)">
      <g class="still" clip-path="url(#cell)"><use xlink:href="#starwish"/></g>
      <g class="motion">{breath}
        <g>{sway}
          <g clip-path="url(#cell)">
            <g>
              <animateTransform attributeName="transform" type="translate" dur="{IDLE_S}s"
                repeatCount="indefinite" calcMode="discrete" values="{poses()}"/>
              <use xlink:href="#starwish"/>
            </g>
          </g>
        </g>
      </g>
    </g>'''


def stars():
    """A repeatable, sparse star field, quieter around the lettering."""
    rng = random.Random(321)
    dots = []
    for _ in range(454):
        x, y = rng.randrange(W), rng.randrange(H)
        if x < 325 and 70 < y < 236:
            continue
        r = .4 + rng.random()**4 * .93
        opacity = rng.uniform(.24, .92) * (.65 if x < 330 else 1.)
        dots.append(f'<circle cx="{x}" cy="{y}" r="{r:.2f}" opacity="{opacity:.2f}"/>')
    return '<g fill="#d9ecff">' + "".join(dots) + '</g>'


def glints():
    lights = []
    for x, y, r, peak in [(97, 50, 4, .61), (320, 198, 5, .32), (386, 92, 7, .45),
                          (440, 219, 10, .48), (521, 59, 5, .26), (816, 43, 8, .73),
                          (846, 177, 5, .57), (234, 260, 4, .89), (553, 152, 4, .34)]:
        fade = ease("opacity", ".28;.28;1;.28;.28",
                    f"0;{peak-.1:.2f};{peak};{peak+.1:.2f};1")
        lights.append(f'<g transform="translate({x} {y}) scale({r})" opacity=".7">'
                      f'{fade}<use xlink:href="#spark" fill="#fcf7ff"/></g>')
    return "".join(lights)


def meteors():
    """Near and distant streaks share a radiant; their heads lead the tapered trails."""
    paths = []
    for start, duration, x, y, distance, scale in [
        (-.72, 1.52, 554, -44, 388, .76),
        (1.57, 1.47, 785, -75, 518, 1.18),
        (1.89, 1.13, 724, -80, 446, .48),
        (3.84, 1.40, 990, -32, 578, .8),
        (5.15, 1.54, 571, -61, 436, .75),
        (5.44, 1.09, 425, -33, 268, .39),
        (6.22, 1.48, 760, 67, 499, .98),
    ]:
        paths.append(f'''<g transform="translate({x} {y}) rotate(-26)">
          <g opacity="0">
            <animateTransform attributeName="transform" type="translate" calcMode="spline"
              values="0 0;{-distance} 0;{-distance} 0" keyTimes="0;{duration/IDLE_S:.5f};1"
              keySplines=".28 .22 .55 1;.42 0 .58 1" begin="{start}s" dur="{IDLE_S}s" repeatCount="indefinite"/>
            <animate attributeName="opacity" values="0;1;1;0;0" begin="{start}s"
              keyTimes="0;.024;{duration*.6/IDLE_S:.5f};{duration/IDLE_S:.5f};1"
              dur="{IDLE_S}s" repeatCount="indefinite"/>
            <use xlink:href="#comet" transform="scale({scale})"/>
          </g>
        </g>''')
    return '<g id="meteors" class="motion" mask="url(#skyOnly)">' + "".join(paths) + '</g>'


def nova():
    """One large four-point light, blooming behind the character's greeting."""
    grow = ease("transform", ".78;.91;.79;1.12;.98;.72;.87;.78",
                "0;.15;.28;.446;.53;.65;.86;1", "scale")
    flash = ease("opacity", ".86;.93;.69;1;.87;.76;.96;.86",
                 "0;.15;.28;.446;.53;.65;.86;1")
    return f'''<g id="nova" transform="translate(485 139) rotate(9)">
      <g class="motion">{grow}{flash}<use xlink:href="#flare"/></g>
      <use class="still" xlink:href="#flare" transform="scale(.79)" opacity=".76"/>
    </g>'''


def build():
    return f"""<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="{NAME_TEXT} · {TAGLINE}">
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
    <clipPath id="round"><rect width="{W}" height="{H}" rx="18"/></clipPath>
    <linearGradient id="reading">
      <stop offset=".29" stop-color="black"/><stop offset=".44" stop-color="white"/>
    </linearGradient>
    <mask id="skyOnly" maskUnits="userSpaceOnUse" x="0" y="0" width="{W}" height="{H}">
      <rect width="{W}" height="{H}" fill="url(#reading)"/>
    </mask>
    <linearGradient id="night" x1="0" y1="0" x2=".94" y2=".55">
      <stop stop-color="#060d25"/><stop offset=".38" stop-color="#0a1436"/>
      <stop offset=".7" stop-color="#13285b"/><stop offset="1" stop-color="#100e32"/>
    </linearGradient>
    <linearGradient id="edge" x1="0" y1="0" x2="1" y2=".35">
      <stop stop-color="#42669d"/><stop offset=".56" stop-color="#76dfff"/>
      <stop offset="1" stop-color="#ae9aff"/>
    </linearGradient>
    <linearGradient id="name" x1="0" y1=".12" x2=".2" y2="1">
      <stop stop-color="#ffffff"/><stop offset="1" stop-color="#c6d8ff"/>
    </linearGradient>
    <radialGradient id="sky">
      <stop stop-color="#428dff" stop-opacity=".49"/><stop offset="1" stop-color="#314cd1" stop-opacity="0"/>
    </radialGradient>
    <radialGradient id="veil">
      <stop stop-color="#ff99d9" stop-opacity=".45"/><stop offset=".45" stop-color="#a762f1" stop-opacity=".25"/>
      <stop offset="1" stop-color="#6444dc" stop-opacity="0"/>
    </radialGradient>
    <radialGradient id="bloom">
      <stop stop-color="#fff" stop-opacity=".93"/><stop offset=".17" stop-color="#aaf8ff" stop-opacity=".56"/>
      <stop offset=".55" stop-color="#4ec2ff" stop-opacity=".21"/><stop offset="1" stop-color="#357afc" stop-opacity="0"/>
    </radialGradient>
    <linearGradient id="opal" x1=".38" y1=".22" x2=".6" y2=".76">
      <stop stop-color="#91fffb"/><stop offset=".25" stop-color="#46caff"/>
      <stop offset=".48" stop-color="#9694ff"/><stop offset=".72" stop-color="#d9a1ff"/>
      <stop offset="1" stop-color="#ffb0d9"/>
    </linearGradient>
    <radialGradient id="pearl">
      <stop stop-color="#fff"/><stop offset=".16" stop-color="#fff" stop-opacity=".98"/>
      <stop offset=".44" stop-color="#fff" stop-opacity=".47"/>
      <stop offset="1" stop-color="white" stop-opacity="0"/>
    </radialGradient>
    <radialGradient id="mist">
      <stop stop-color="#fff"/><stop offset=".25" stop-color="#fffffb" stop-opacity=".6"/>
      <stop offset="1" stop-color="#e4cdff" stop-opacity="0"/>
    </radialGradient>
    <linearGradient id="tail">
      <stop stop-color="#fff"/><stop offset=".22" stop-color="#b6f2ff" stop-opacity=".97"/>
      <stop offset=".59" stop-color="#77abff" stop-opacity=".7"/><stop offset="1" stop-color="#c693ff" stop-opacity="0"/>
    </linearGradient>
    <path id="spark" d="M0 -1Q.09 -.09 1 0Q.09 .09 0 1Q-.09 .09 -1 0Q-.09 -.09 0 -1Z"/>
    <g id="comet">
      <ellipse rx="32" ry="14" fill="url(#bloom)"/>
      <path d="M0 -2.1L195 0L0 2.1Z" fill="url(#tail)" opacity=".39"/>
      <path d="M0 -1.1L223 0L0 1.1Z" fill="url(#tail)"/>
      <circle r="1.9" fill="white"/>
      <use xlink:href="#spark" transform="scale(9 4)" fill="white"/>
    </g>
    <g id="flare">
      <circle r="196" fill="url(#bloom)"/>
      <circle cy="35" r="109" fill="url(#veil)"/>
      <use xlink:href="#spark" fill="url(#opal)" transform="scale(129)" opacity=".15"/>
      <use xlink:href="#spark" fill="url(#opal)" transform="scale(115)" opacity=".28"/>
      <use xlink:href="#spark" fill="url(#opal)" transform="scale(107)"/>
      <use xlink:href="#spark" fill="url(#pearl)" transform="scale(103)"/>
      <use xlink:href="#spark" fill="white" transform="scale(51)" opacity=".78"/>
      <use xlink:href="#spark" fill="url(#mist)" transform="scale(206 15)"/>
      <use xlink:href="#spark" fill="url(#mist)" transform="scale(16 196)"/>
      <use xlink:href="#spark" fill="white" transform="translate(51 -53) scale(12)"/>
      <use xlink:href="#spark" fill="#adeaff" transform="translate(35 -68) scale(4)"/>
    </g>
  </defs>
  <g clip-path="url(#round)">
    <rect width="{W}" height="{H}" fill="url(#night)"/>
    <ellipse cx="522" cy="92" rx="387" ry="191" fill="url(#sky)" transform="rotate(-24 522 92)"/>
    <ellipse cx="551" cy="244" rx="518" ry="143" fill="url(#veil)" transform="rotate(-23 551 244)"/>
    <ellipse cx="558" cy="251" rx="590" ry="42" fill="url(#veil)" transform="rotate(-23 558 251)" opacity=".64"/>
    {stars()}
    {nova()}
    {meteors()}
    <g class="motion">{glints()}</g>
    <text x="58" y="99" font-family="{MONO}" font-size="14" fill="#98d9ff">{esc(PROMPT)}</text>
    <text x="54" y="178" font-family="{UI}" font-size="72" font-weight="800" letter-spacing="1" fill="url(#name)">{esc(NAME_TEXT)}</text>
    <text x="58" y="222" font-family="{UI}" font-size="20" font-weight="600" letter-spacing="5" fill="#c8cdff">{esc(TAGLINE)}</text>
    {actor()}
  </g>
  <rect x="1" y="1" width="{W - 2}" height="{H - 2}" rx="17" fill="none" stroke="url(#edge)" stroke-width="2"/>
</svg>
"""


if __name__ == "__main__":
    svg = build()
    (OUT / "banner.svg").write_text(svg, encoding="utf-8")
    print(f"banner.svg {len(svg.encode('utf-8')) / 1024:.0f} KiB")
