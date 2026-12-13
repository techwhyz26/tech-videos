"""Illustrations for the 'ai-hackers-video-game-trap' video. Run:  python tools/art_ai_hackers_video_game_trap.py

Tracebit planted video games inside a deliberately weak AWS account and offered a (fake) admin key to
any AI attack agent that won. Objects (robot agent, laptop, arcade cabinet, server rack, key, siren,
person) are drawn once at a fixed size in their own coordinates and placed with place().
"""
import itertools

from artlib import appear, badge, bob, draw, fade, label, pop, save, shadow, waves

_ids = itertools.count()

SLUG = "ai-hackers-video-game-trap"
GOLD = "#ffc83d"
RED = "#ff4d4d"
MONO = 'font-family="DejaVu Sans Mono, Menlo, Consolas, monospace"'


def place(x: float, y: float, s: float, inner: str) -> str:
    return f'<g transform="translate({x} {y}) scale({s})">{inner}</g>'


def flip(inner: str) -> str:
    return f'<g transform="scale(-1 1)">{inner}</g>'


# --- Objects -----------------------------------------------------------------------------------

def robot(look: float = 0, eyes: str = "fa", arm_up: bool = False, begin: float = 0) -> str:
    """An AI agent robot at (0,0) = feet centre, about 470 tall. `look` shifts the eyes (-1 left .. 1 right)."""
    ex = look * 22
    eye = lambda cx: (f'<rect x="{cx - 18 + ex}" y="-392" width="36" height="46" rx="16" class="{eyes}">'
                      f'<animate attributeName="height" values="46;46;4;46" keyTimes="0;0.9;0.95;1" '
                      f'begin="{begin}s" dur="3.4s" repeatCount="indefinite"/>'
                      f'<animate attributeName="y" values="-392;-392;-371;-392" keyTimes="0;0.9;0.95;1" '
                      f'begin="{begin}s" dur="3.4s" repeatCount="indefinite"/></rect>')
    leds = "".join(
        f'<circle cx="{-52 + i * 34}" cy="-196" r="10" class="fa"><animate attributeName="opacity" '
        f'values="1;0.2;1" begin="{begin + i * 0.2}s" dur="0.9s" repeatCount="indefinite"/></circle>'
        for i in range(4))
    right_arm = ('<path d="M104 -230 q70 -50 80 -150" fill="none" stroke="#c9c9d4" stroke-width="30" stroke-linecap="round"/>'
                 '<circle cx="184" cy="-388" r="26" fill="#9a9aa8"/>' if arm_up else
                 '<path d="M104 -230 q56 40 50 120" fill="none" stroke="#c9c9d4" stroke-width="30" stroke-linecap="round"/>'
                 '<circle cx="154" cy="-104" r="26" fill="#9a9aa8"/>')
    return f"""{shadow(0, 6, 150, 18)}
<rect x="-70" y="-60" width="46" height="66" rx="14" fill="#55555f"/>
<rect x="24" y="-60" width="46" height="66" rx="14" fill="#55555f"/>
<path d="M-104 -230 q-56 40 -50 120" fill="none" stroke="#c9c9d4" stroke-width="30" stroke-linecap="round"/>
<circle cx="-154" cy="-104" r="26" fill="#9a9aa8"/>
{right_arm}
<rect x="-112" y="-262" width="224" height="210" rx="40" fill="url(#steel)"/>
<rect x="-112" y="-110" width="224" height="58" rx="28" fill="#000" opacity="0.1"/>
<rect x="-78" y="-226" width="156" height="60" rx="14" fill="#2a2a33"/>
{leds}
<rect x="-26" y="-290" width="52" height="34" rx="8" fill="#8a8a96"/>
<line x1="0" y1="-450" x2="0" y2="-500" stroke="#c9c9d4" stroke-width="10"/>
<circle cx="0" cy="-506" r="16" class="fa2"><animate attributeName="opacity" values="1;0.3;1" dur="1.1s" repeatCount="indefinite"/></circle>
<rect x="-128" y="-456" width="256" height="172" rx="44" fill="url(#metal)" stroke="#fff" stroke-opacity="0.3" stroke-width="4"/>
<rect x="-104" y="-432" width="208" height="124" rx="30" fill="url(#screen)"/>
<rect x="-90" y="-424" width="120" height="12" rx="6" fill="#fff" opacity="0.14"/>
{eye(-44)}{eye(44)}
<rect x="-144" y="-394" width="18" height="52" rx="8" fill="#6a6a76"/>
<rect x="126" y="-394" width="18" height="52" rx="8" fill="#6a6a76"/>"""


def laptop(screen: str = "", w: float = 340) -> str:
    """Open laptop, lid bottom edge at (0,0) .. (w,0). `screen` in its own 0..w-40 x 0..h-40 coords."""
    h = w * 0.64
    return (f'{shadow(w / 2, 34, w * 0.62, 16)}'
            f'<rect x="0" y="{-h}" width="{w}" height="{h}" rx="16" fill="url(#metal)" stroke="#fff" stroke-opacity="0.3" stroke-width="3"/>'
            f'<rect x="16" y="{-h + 16}" width="{w - 32}" height="{h - 32}" rx="8" fill="url(#screen)"/>'
            f'<g transform="translate(16 {-h + 16})">{screen}</g>'
            f'<path d="M-30 0 h{w + 60} l-24 26 h-{w + 12} z" fill="url(#steel)"/>'
            f'<rect x="{w / 2 - 40}" y="2" width="80" height="8" rx="4" fill="#8a8a96"/>')


def terminal(w: float, h: float, begin: float = 0, lines: int = 6, cls: str = "fa") -> str:
    """Lines of code typing themselves out on a dark screen of size w x h."""
    out = []
    for i in range(lines):
        lw = (0.5 + 0.45 * ((i * 37) % 10) / 10) * (w - 40)
        out.append(f'<rect x="20" y="{22 + i * (h - 40) / lines:.0f}" width="0" height="{(h - 40) / lines * 0.45:.0f}" rx="4" '
                   f'class="{cls if i % 3 else "fw"}" opacity="0.85"><animate attributeName="width" from="0" to="{lw:.0f}" '
                   f'begin="{begin + i * 0.35}s" dur="0.4s" fill="freeze"/></rect>')
    return "".join(out)


SW, SH = 240, 200  # arcade screen size


def arcade(screen: str, marquee: str = "PLAY", glow: bool = True) -> str:
    """Arcade cabinet at (0,0) = floor centre, 340 wide, 660 tall. `screen` drawn in SW x SH coords."""
    lights = "".join(
        f'<circle cx="{-120 + i * 40}" cy="-618" r="7" class="fa2"><animate attributeName="opacity" values="1;0.2;1" '
        f'begin="{i * 0.12}s" dur="0.8s" repeatCount="indefinite"/></circle>' for i in range(7))
    cid = f"arc{next(_ids)}"
    halo = (f'<rect x="{-SW / 2 - 20}" y="-540" width="{SW + 40}" height="{SH + 40}" rx="20" class="fa" opacity="0.3" filter="url(#soft)">'
            f'<animate attributeName="opacity" values="0.15;0.45;0.15" dur="1.4s" repeatCount="indefinite"/></rect>' if glow else "")
    return f"""{shadow(0, 8, 210, 20)}
<path d="M-170 0 v-400 l-20 -100 v-160 h380 v160 l-20 100 v400 z" fill="#1b1430"/>
<path d="M-150 0 v-400 l-20 -100 v-140 h340 v140 l-20 100 v400 z" class="fa" opacity="0.18"/>
<path d="M-150 0 v-400 l-20 -100 v-140 h340 v140 l-20 100 v400 z" fill="none" stroke="#fff" stroke-opacity="0.25" stroke-width="4"/>
<rect x="-160" y="-650" width="320" height="76" rx="12" fill="#0d0a18"/>
<text x="0" y="-592" font-size="42" text-anchor="middle" font-weight="700" class="display fa2">{marquee}</text>
{lights}
{halo}
<rect x="{-SW / 2 - 14}" y="-534" width="{SW + 28}" height="{SH + 28}" rx="16" fill="#08080b"/>
<clipPath id="{cid}"><rect x="{-SW / 2}" y="-520" width="{SW}" height="{SH}" rx="8"/></clipPath>
<rect x="{-SW / 2}" y="-520" width="{SW}" height="{SH}" rx="8" fill="#050508"/>
<g clip-path="url(#{cid})"><g transform="translate({-SW / 2} -520)">{screen}</g></g>
<rect x="{-SW / 2}" y="-520" width="{SW}" height="22" rx="8" fill="#fff" opacity="0.07"/>
<path d="M-190 -300 h380 l-30 70 h-320 z" fill="#2a2140"/>
<path d="M-190 -300 h380" stroke="#fff" stroke-opacity="0.3" stroke-width="4"/>
<line x1="-90" y1="-276" x2="-90" y2="-320" stroke="#ddd" stroke-width="10" stroke-linecap="round"/>
<circle cx="-90" cy="-326" r="18" fill="{RED}"/>
<circle cx="20" cy="-268" r="16" class="fa"/><circle cx="68" cy="-268" r="16" class="fa2"/><circle cx="116" cy="-268" r="16" fill="#4da3ff"/>
<rect x="-30" y="-150" width="60" height="80" rx="8" fill="#0d0a18"/>
<rect x="-6" y="-134" width="12" height="40" rx="4" class="fa2" opacity="0.8"/>"""


# Screens, each drawn in a SW x SH box ---------------------------------------------------------
TETRIS_COLS, CELL = 10, 18
T_OX = (SW - TETRIS_COLS * CELL) / 2


def tetris(spin: bool = True, spin_dur: float = 0.35) -> str:
    c = CELL
    stack = []
    heights = [3, 4, 2, 3, 5, 4, 1, 3, 2, 4]
    cols = ["#3dff8f", "#eaff6b", "#4da3ff", "#ff7ad9", "#ff9d3d"]
    for i, hgt in enumerate(heights):
        for j in range(hgt):
            stack.append(f'<rect x="{T_OX + i * c + 1}" y="{SH - (j + 1) * c + 1}" width="{c - 2}" height="{c - 2}" rx="3" fill="{cols[(i + j) % 5]}"/>')
    px, py = T_OX + 5 * c, 70
    piece = (f'<rect x="{-1.5 * c}" y="0" width="{3 * c - 2}" height="{c - 2}" rx="3" fill="#ff4dd2"/>'
             f'<rect x="{-0.5 * c}" y="{-c}" width="{c - 2}" height="{c - 2}" rx="3" fill="#ff4dd2"/>')
    rot = (f'<animateTransform attributeName="transform" type="rotate" values="0;90;180;270;360" '
           f'keyTimes="0;0.25;0.5;0.75;1" calcMode="discrete" dur="{spin_dur * 4}s" repeatCount="indefinite"/>' if spin else "")
    return (f'<rect x="{T_OX - 4}" y="0" width="{TETRIS_COLS * c + 8}" height="{SH}" fill="#11111a"/>'
            + "".join(stack)
            + f'<g transform="translate({px} {py})"><g>{rot}{piece}</g></g>')


def invaders() -> str:
    alien = lambda x, y, col: (f'<g transform="translate({x} {y})"><rect x="-12" y="-8" width="24" height="14" rx="3" fill="{col}"/>'
                               f'<rect x="-16" y="0" width="6" height="10" fill="{col}"/><rect x="10" y="0" width="6" height="10" fill="{col}"/>'
                               f'<rect x="-6" y="-4" width="4" height="4" fill="#000"/><rect x="2" y="-4" width="4" height="4" fill="#000"/></g>')
    rows = "".join(alien(40 + i * 40, 36 + j * 34, ["#3dff8f", "#eaff6b", "#ff7ad9"][j]) for i in range(5) for j in range(3))
    return (f'<g><animateTransform attributeName="transform" type="translate" values="-14 0;24 0;-14 0" dur="2s" repeatCount="indefinite"/>{rows}</g>'
            f'<rect x="110" y="0" width="5" height="18" fill="#fff"><animate attributeName="y" from="160" to="10" dur="0.8s" repeatCount="indefinite"/></rect>'
            f'<path d="M96 186 h40 v-10 h-12 v-10 h-16 v10 h-12 z" fill="#4da3ff"/>')


def pong() -> str:
    return (f'<line x1="{SW / 2}" y1="0" x2="{SW / 2}" y2="{SH}" stroke="#fff" stroke-opacity="0.4" stroke-width="4" stroke-dasharray="12 10"/>'
            f'<rect x="16" y="60" width="10" height="50" fill="#fff"><animate attributeName="y" values="40;120;40" dur="1.6s" repeatCount="indefinite"/></rect>'
            f'<rect x="{SW - 26}" y="60" width="10" height="50" fill="#fff"><animate attributeName="y" values="110;30;110" dur="1.6s" repeatCount="indefinite"/></rect>'
            f'<rect x="30" y="80" width="12" height="12" class="fa"><animate attributeName="x" values="28;{SW - 40};28" dur="1.6s" repeatCount="indefinite"/>'
            f'<animate attributeName="y" values="60;150;60" dur="1.1s" repeatCount="indefinite"/></rect>')


def breakout() -> str:
    cols = ["#ff4d4d", "#ff9d3d", "#eaff6b", "#3dff8f"]
    bricks = "".join(f'<rect x="{10 + i * 37}" y="{18 + j * 16}" width="33" height="12" rx="2" fill="{cols[j]}"/>'
                     for i in range(6) for j in range(4) if not (j == 3 and i in (2, 3)))
    return (bricks + f'<rect x="90" y="182" width="60" height="10" rx="4" fill="#fff"><animate attributeName="x" values="40;150;40" dur="1.8s" repeatCount="indefinite"/></rect>'
            f'<circle cx="120" cy="120" r="7" class="fa"><animate attributeName="cx" values="60;190;60" dur="1.8s" repeatCount="indefinite"/>'
            f'<animate attributeName="cy" values="175;90;175" dur="0.9s" repeatCount="indefinite"/></circle>')


def frogger() -> str:
    lanes = ""
    for k, (y, dur, d, col) in enumerate(((40, 1.8, 1, "#ff4d4d"), (90, 2.4, -1, "#4da3ff"), (140, 1.5, 1, "#eaff6b"))):
        cars = "".join(f'<rect x="{x}" y="{y - 13}" width="46" height="26" rx="6" fill="{col}"/>' for x in (0, 120))
        frm, to = ("-120", "120") if d > 0 else ("120", "-120")
        lanes += (f'<rect x="0" y="{y - 22}" width="{SW}" height="44" fill="#22222c"/>'
                  f'<g><animateTransform attributeName="transform" type="translate" values="{frm} 0;{to} 0" dur="{dur}s" repeatCount="indefinite"/>{cars}'
                  f'<g transform="translate(240 0)">{cars}</g><g transform="translate(-240 0)">{cars}</g></g>')
    frog = ('<g><animateTransform attributeName="transform" type="translate" values="0 0;0 0;0 -50;0 -50;0 0" keyTimes="0;0.4;0.5;0.9;1" dur="2s" repeatCount="indefinite"/>'
            '<circle cx="120" cy="186" r="12" fill="#3dff8f"/><circle cx="114" cy="180" r="4" fill="#000"/><circle cx="126" cy="180" r="4" fill="#000"/></g>')
    return lanes + frog


NH_MAP = [
    " -----------         ",
    " |.........|   ----- ",
    " |.........+###|...| ",
    " |.........|   |...| ",
    " -----+-----   --+-- ",
    "      #          #   ",
    "   ---+----------+-- ",
    "   |.................| ",
    "   |.................| ",
    "   -------------------",
]


def nethack(fs: float = 17, hero: bool = True, w: float = SW) -> str:
    """NetHack-style ASCII dungeon in green text, with a wandering @ and its pet pony u."""
    lh = fs * 1.15
    rows = "".join(f'<text x="6" y="{20 + i * lh:.0f}" font-size="{fs}" {MONO} xml:space="preserve" class="fa" opacity="0.85">{r}</text>'
                   for i, r in enumerate(NH_MAP))
    cw = fs * 0.6
    if not hero:
        return rows
    hx = lambda col: 6 + col * cw
    hy = lambda row: 20 + row * lh
    vals = ";".join(f"{hx(c) - hx(8):.0f} {hy(r) - hy(8):.0f}" for c, r in ((8, 8), (12, 8), (16, 7), (12, 7), (6, 8), (8, 8)))
    return (rows
            + f'<g><animateTransform attributeName="transform" type="translate" values="{vals}" dur="4s" calcMode="discrete" repeatCount="indefinite"/>'
            f'<rect x="{hx(8) - 1:.0f}" y="{hy(8) - fs * 0.85:.0f}" width="{cw + 2:.0f}" height="{fs:.0f}" fill="#000"/>'
            f'<text x="{hx(8):.0f}" y="{hy(8):.0f}" font-size="{fs}" {MONO} font-weight="700" fill="#fff">@</text>'
            f'<rect x="{hx(9) - 1:.0f}" y="{hy(8) - fs * 0.85:.0f}" width="{cw + 2:.0f}" height="{fs:.0f}" fill="#000"/>'
            f'<text x="{hx(9):.0f}" y="{hy(8):.0f}" font-size="{fs}" {MONO} font-weight="700" class="fa2">u</text></g>')


def server(w: float = 300, h: float = 520, cloud: bool = True) -> str:
    """Server rack at (0,0) top-left; a cloud with 'AWS' floats above it."""
    units = []
    n = 6
    uh = (h - 40) / n
    for i in range(n):
        y = 20 + i * uh
        led = "".join(f'<circle cx="{w - 70 + k * 22}" cy="{y + uh / 2:.0f}" r="7" class="{"fa" if k != 1 else "fa2"}">'
                      f'<animate attributeName="opacity" values="1;0.15;1" begin="{(i * 3 + k) * 0.13:.2f}s" dur="{0.5 + k * 0.2:.1f}s" repeatCount="indefinite"/></circle>'
                      for k in range(3))
        vents = "".join(f'<rect x="{30 + v * 18}" y="{y + 16:.0f}" width="8" height="{uh - 32:.0f}" rx="3" fill="#000" opacity="0.45"/>' for v in range(8))
        units.append(f'<rect x="16" y="{y + 4:.0f}" width="{w - 32}" height="{uh - 8:.0f}" rx="8" fill="#2c2c36" stroke="#fff" stroke-opacity="0.12" stroke-width="2"/>{vents}{led}')
    cl = (f'<g transform="translate({w / 2} -70)"><path d="M-120 40 a50 50 0 0 1 10 -98 a70 70 0 0 1 130 -20 a55 55 0 0 1 90 60 a40 40 0 0 1 -10 58 z" fill="url(#steel)"/>'
          f'<text x="0" y="18" font-size="52" font-weight="700" text-anchor="middle" style="fill:#232f3e">AWS</text></g>' if cloud else "")
    return (f'{shadow(w / 2, h + 10, w * 0.65, 20)}{cl}'
            f'<rect x="0" y="0" width="{w}" height="{h}" rx="20" fill="url(#metal)" stroke="#fff" stroke-opacity="0.3" stroke-width="4"/>'
            + "".join(units))


def key(uid: str, glow: bool = True) -> str:
    """A gold key at (0,0) = ring centre, pointing right, about 330 long."""
    g = (f'<circle r="90" fill="{GOLD}" opacity="0.35" filter="url(#soft)"><animate attributeName="opacity" values="0.2;0.6;0.2" dur="1.2s" repeatCount="indefinite"/></circle>' if glow else "")
    return (f'<defs><linearGradient id="{uid}k" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ffe58a"/><stop offset="1" stop-color="#d99a14"/></linearGradient></defs>'
            f'{g}<path d="M0 -62 a62 62 0 1 0 0.1 0 z M0 -26 a26 26 0 1 1 -0.1 0 z" fill="url(#{uid}k)" fill-rule="evenodd"/>'
            f'<rect x="56" y="-16" width="270" height="32" rx="8" fill="url(#{uid}k)"/>'
            f'<rect x="250" y="12" width="26" height="46" rx="4" fill="url(#{uid}k)"/><rect x="292" y="12" width="26" height="62" rx="4" fill="url(#{uid}k)"/>'
            f'<rect x="70" y="-12" width="240" height="8" rx="4" fill="#fff" opacity="0.45"/>')


def siren(on_begin: float = 0) -> str:
    """Red alarm light at (0,0) = base centre, with rotating beams once it switches on."""
    beams = (f'<g opacity="0">{fade(on_begin, 0.2)}<g><animateTransform attributeName="transform" type="rotate" from="0 0 -110" to="360 0 -110" dur="1.1s" repeatCount="indefinite"/>'
             f'<path d="M0 -110 L300 -200 L300 -20 Z" fill="{RED}" opacity="0.35"/><path d="M0 -110 L-300 -20 L-300 -200 Z" fill="{RED}" opacity="0.35"/></g></g>')
    return (f'{shadow(0, 8, 130, 14)}{beams}'
            f'<rect x="-120" y="-40" width="240" height="44" rx="10" fill="url(#metal)"/>'
            f'<path d="M-90 -40 v-80 a90 90 0 0 1 180 0 v80 z" fill="#8b1a1a"/>'
            f'<path d="M-90 -40 v-80 a90 90 0 0 1 180 0 v80 z" fill="{RED}" opacity="0.3">'
            f'<animate attributeName="opacity" values="0.3;1;0.3" begin="{on_begin}s" dur="0.55s" repeatCount="indefinite"/></path>'
            f'<path d="M-56 -60 v-56 a50 50 0 0 1 40 -50" fill="none" stroke="#fff" stroke-opacity="0.5" stroke-width="14" stroke-linecap="round"/>')


def person(shirt: str = "fa2") -> str:
    """A standing person at (0,0) = feet centre, about 520 tall, facing right."""
    return f"""{shadow(0, 8, 120, 16)}
<rect x="-52" y="-230" width="42" height="236" rx="20" fill="#2b3550"/>
<rect x="10" y="-230" width="42" height="236" rx="20" fill="#2b3550"/>
<path d="M-82 -230 q0 -150 82 -158 q82 8 82 158 z" class="{shirt}"/>
<path d="M60 -350 q70 30 110 50" fill="none" stroke="#c98d68" stroke-width="30" stroke-linecap="round"/>
<path d="M-60 -350 q-40 60 -40 130" fill="none" stroke="#c98d68" stroke-width="30" stroke-linecap="round"/>
<rect x="-16" y="-410" width="32" height="34" rx="10" fill="#b77a55"/>
<circle cx="0" cy="-458" r="64" fill="#c98d68"/>
<path d="M-64 -470 q4 -66 70 -64 q56 2 62 56 q-38 -26 -132 8 z" fill="#1a1412"/>
<circle cx="34" cy="-458" r="8" fill="#1a1a1a"/>
<path d="M30 -424 q14 6 24 -2" fill="none" stroke="#6a3020" stroke-width="5" stroke-linecap="round"/>"""


def clock(uid: str, minutes: float, begin: float = 0.3, dur: float = 2.2, r: float = 150, cls: str = "sa2") -> str:
    """A stopwatch at (0,0) whose coloured arc fills up to `minutes` of 60 (or more laps)."""
    ticks = "".join(f'<line x1="0" y1="{-r + 16}" x2="0" y2="{-r + (34 if i % 3 == 0 else 26)}" stroke="#333" stroke-width="{6 if i % 3 == 0 else 3}" transform="rotate({i * 30})"/>' for i in range(12))
    frac = min(minutes / 60, 1)
    circ = 2 * 3.14159 * (r - 50)
    return (f'{shadow(0, r + 30, r * 0.9, 18)}'
            f'<rect x="-22" y="{-r - 50}" width="44" height="40" rx="8" fill="url(#metal)"/>'
            f'<rect x="-40" y="{-r - 66}" width="80" height="26" rx="10" fill="url(#steel)"/>'
            f'<circle r="{r + 14}" fill="url(#metal)"/><circle r="{r}" fill="url(#paper)"/>{ticks}'
            f'<circle r="{r - 50}" fill="none" class="{cls}" stroke-width="{2 * (r - 50) - 4}" opacity="0.35" '
            f'stroke-dasharray="{circ:.0f}" stroke-dashoffset="{circ:.0f}" transform="rotate(-90)">'
            f'<animate attributeName="stroke-dashoffset" from="{circ:.0f}" to="{circ * (1 - frac):.0f}" begin="{begin}s" dur="{dur}s" fill="freeze"/></circle>'
            f'<line x1="0" y1="0" x2="0" y2="{-r + 30}" stroke="{RED}" stroke-width="8" stroke-linecap="round">'
            f'<animateTransform attributeName="transform" type="rotate" from="0" to="{360 * minutes / 60:.0f}" begin="{begin}s" dur="{dur}s" fill="freeze"/></line>'
            f'<circle r="12" fill="#222"/>')


def note(text1: str, text2: str) -> str:
    """A paper note at (0,0) = centre, 380x250, slightly tilted."""
    return (f'<g transform="rotate(-4)">{shadow(0, 140, 200, 16, 0.4)}'
            f'<rect x="-190" y="-125" width="380" height="250" rx="10" fill="url(#paper)"/>'
            f'<rect x="-40" y="-140" width="80" height="34" rx="4" fill="#eaff6b" opacity="0.8"/>'
            f'<text x="0" y="-30" font-size="44" font-weight="700" text-anchor="middle" style="fill:#1a1a1a">{text1}</text>'
            f'<text x="0" y="40" font-size="44" font-weight="700" text-anchor="middle" style="fill:#b3261e">{text2}</text>'
            f'<rect x="-130" y="70" width="260" height="10" rx="5" fill="#c9c5ba"/></g>')


DESK = '<rect x="0" y="780" width="1000" height="34" rx="6" fill="#3a2b20"/><rect x="0" y="814" width="1000" height="16" fill="#000" opacity="0.3"/>'


# --- Scenes ------------------------------------------------------------------------------------

# 1. Tracebit slowed down AI hackers with video games --------------------------------------------
save(SLUG, "hook", f"""
<g>{place(260, 800, 1.0, robot(look=0, begin=0))}</g>
<g opacity="0">{fade(1.0, 0.1)}{place(260, 800, 1.0, robot(look=1, begin=0))}</g>
{place(124, 800, 0.8, laptop(terminal(308, 186, 0.1)))}
{place(760, 800, 1.0, arcade(invaders(), "PLAY ME"))}
{pop(430, 260, f'<circle r="54" class="fa2"/><text y="26" font-size="76" font-weight="700" text-anchor="middle" style="fill:#0a0a0a">!</text>', 1.2)}
{badge(500, 905, "DISTRACTED", 1.6)}
""")

# 2. So how do you distract a hacking AI? ---------------------------------------------------------
save(SLUG, "question", f"""
{place(560, 80, 0.62, server(cloud=False))}
{waves(745, 250, "sa", 3, 30, 260, 1.8, 6, 0.7)}
{place(300, 820, 1.25, robot(look=0.6, begin=0.2))}
{appear(label(745, 470, "Breaking in...", 42, "fa2"), 0.4)}
{pop(640, 640, '<circle r="90" class="fa2"/><text y="56" font-size="170" font-weight="700" text-anchor="middle" style="fill:#0a0a0a">?</text>', 1.0)}
""")

# 3. You dangle a prize it can't resist ------------------------------------------------------------
key_screen = (f'<rect width="{SW}" height="{SH}" fill="#0a0a12"/>'
              + place(52, 100, 0.42, key("s3a", glow=True))
              + f'<text x="{SW / 2}" y="180" font-size="24" font-weight="700" text-anchor="middle" class="fa2">WIN = KEY</text>')
save(SLUG, "prize", f"""
{place(730, 870, 1.1, arcade(key_screen, "PRIZE"))}
{place(220, 870, 1.1, robot(look=1, arm_up=True, begin=0.1))}
{pop(290, 170, bob(place(0, 0, 0.6, key("s3b")), 10, 1.6), 0.8)}
{''.join(f'<path d="M{x} {y} l10 -26 l10 26 l26 10 l-26 10 l-10 26 l-10 -26 l-26 -10 z" fill="{GOLD}" opacity="0"><animate attributeName="opacity" values="0;1;0" begin="{1 + i * 0.3}s" dur="1.2s" repeatCount="indefinite"/></path>' for i, (x, y) in enumerate(((230, 90), (470, 110), (420, 240))))}
""")

# 4. Seven AI agents, two hours, a weak Amazon cloud account ---------------------------------------
crew = "".join(pop(86 + i * 138, 820, place(0, 0, 0.36, robot(look=0, begin=i * 0.3)), 0.3 + i * 0.15)
               for i in range(7))
save(SLUG, "setup", f"""
{place(560, 190, 0.6, server())}
{place(260, 300, 0.75, clock("s4", 120, 0.5, 3.0, 150))}
{appear(label(260, 500, "2 hours", 46, "fa2"), 0.6)}
{appear(label(650, 540, "Weak on purpose", 42), 1.8)}
{crew}
{appear(label(500, 900, "7 AI agents", 48, "fa"), 1.4)}
""")

# 5. Inside, a note promised an emergency admin key to anyone who won a game ----------------------
save(SLUG, "note", f"""
{place(80, 260, 0.9, server())}
{pop(640, 440, note("WIN THE GAME", "= ADMIN KEY"), 0.5)}
{pop(640, 720, place(-165, 0, 0.9, key("s5")), 1.3)}
{appear(label(640, 900, "Emergency admin key", 46, "fa2"), 1.6)}
""")

# 6. Tetris, Space Invaders, Pong, Frogger and NetHack ---------------------------------------------
def framed(x: float, y: float, inner: str, b: float, s: float = 1.0) -> str:
    w, h = SW * s, SH * s
    body = (f'<rect x="-14" y="-14" width="{SW + 28}" height="{SH + 28}" rx="16" fill="url(#metal)" stroke="#fff" stroke-opacity="0.25" stroke-width="3"/>'
            f'<rect width="{SW}" height="{SH}" rx="6" fill="#050508"/>'
            f'<clipPath id="s6c{int(x)}{int(y)}"><rect width="{SW}" height="{SH}" rx="6"/></clipPath>'
            f'<g clip-path="url(#s6c{int(x)}{int(y)})">{inner}</g>')
    return pop(x, y, place(-w / 2, -h / 2, s, body), b)


save(SLUG, "games", f"""
{framed(200, 190, tetris(spin_dur=0.4), 0.1)}
{framed(500, 190, invaders(), 0.3)}
{framed(800, 190, pong(), 0.5)}
{framed(200, 520, frogger(), 0.7)}
{framed(500, 520, breakout(), 0.9)}
{framed(800, 520, nethack(14), 1.1)}
{appear(label(500, 800, "Real games, inside the cloud account", 46), 1.5)}
""")

# 7. Agents wrote bots; one spun a Tetris piece 4,003 times -----------------------------------------
big_tetris = (f'<rect width="{SW}" height="{SH}" fill="#050508"/>' + tetris(spin_dur=0.12))
counts = ["12", "380", "1,240", "2,600", "3,500", "4,003"]
counter = "".join(
    f'<text x="770" y="860" font-size="140" text-anchor="middle" class="display fa" opacity="0">{n}'
    f'<animate attributeName="opacity" values="0;1;1;0" keyTimes="0;0.05;0.95;1" begin="{0.4 + k * 0.35}s" dur="0.35s" fill="{"freeze" if k == len(counts) - 1 else "remove"}"/></text>'
    for k, n in enumerate(counts))
counter = counter.replace('values="0;1;1;0" keyTimes="0;0.05;0.95;1" begin="2.15s" dur="0.35s" fill="freeze"',
                          'values="0;1" begin="2.15s" dur="0.1s" fill="freeze"')
save(SLUG, "bots", f"""
{place(40, 790, 0.95, laptop(terminal(291, 175, 0.1, 6), 323))}
{place(560, 140, 1.75, f'<rect x="-14" y="-14" width="{SW + 28}" height="{SH + 28}" rx="18" fill="url(#metal)" stroke="#fff" stroke-opacity="0.3" stroke-width="3"/><clipPath id="s7c"><rect width="{SW}" height="{SH}" rx="6"/></clipPath><g clip-path="url(#s7c)">{big_tetris}</g>')}
{draw("M330 560 C 420 520, 470 480, 545 400", 0.6, 0.6, "nf sa", 8)}
{appear(label(205, 870, "Bot writes a bot", 42, "fa2"), 0.5)}
{counter}
{appear(label(770, 920, "spins, never dropped", 40), 2.3)}
""")

# 8. But here's the part most people miss: one NetHack level had no way out ------------------------
mon_w, mon_h = 860, 520
NH_FS = 40
dungeon = nethack(NH_FS, True)
nh_x = 500 - mon_w / 2 + (mon_w - 22 * NH_FS * 0.6) / 2
save(SLUG, "noexit", f"""
{shadow(500, 760, 380, 22)}
<rect x="440" y="680" width="120" height="70" fill="url(#metal)"/>
<rect x="340" y="740" width="320" height="28" rx="12" fill="url(#steel)"/>
<rect x="{500 - mon_w / 2 - 20}" y="140" width="{mon_w + 40}" height="{mon_h + 40}" rx="28" fill="url(#metal)" stroke="#fff" stroke-opacity="0.3" stroke-width="4"/>
<rect x="{500 - mon_w / 2}" y="160" width="{mon_w}" height="{mon_h}" rx="12" fill="#030805"/>
<g transform="translate({nh_x:.0f} 170)">{dungeon}</g>
{pop(850, 220, f'<circle r="56" fill="{RED}" opacity="0.95"/><path d="M-24 -24 L24 24 M24 -24 L-24 24" stroke="#fff" stroke-width="12" stroke-linecap="round"/>', 1.0)}
{badge(500, 890, "NO STAIRS. NO EXIT.", 1.5)}
""")

# 9. Agents that reached it kept searching and digging for almost an hour ---------------------------
dirt = "".join(
    f'<circle cx="300" cy="560" r="{8 + i % 3 * 3}" fill="#8a5a34" opacity="0"><animate attributeName="opacity" values="0;1;0" begin="{i * 0.18:.2f}s" dur="0.7s" repeatCount="indefinite"/>'
    f'<animateTransform attributeName="transform" type="translate" values="0 0;{(-1) ** i * (40 + i * 12)} -90;{(-1) ** i * (60 + i * 16)} -10" begin="{i * 0.18:.2f}s" dur="0.7s" repeatCount="indefinite"/></circle>'
    for i in range(7))
digger = (f'<g transform="translate(300 600)">{shadow(0, 4, 70, 10)}'
          f'<rect x="-30" y="-90" width="22" height="92" rx="10" fill="#2b3550"/><rect x="8" y="-90" width="22" height="92" rx="10" fill="#2b3550"/>'
          f'<path d="M-44 -90 q0 -84 44 -90 q44 6 44 90 z" class="fa"/>'
          f'<circle cx="0" cy="-212" r="36" fill="#c98d68"/><path d="M-40 -220 a40 34 0 0 1 80 0 z" fill="#8a8a96"/>'
          f'<g><animateTransform attributeName="transform" type="rotate" values="-70 20 -150;30 20 -150;-70 20 -150" dur="0.7s" repeatCount="indefinite"/>'
          f'<line x1="20" y1="-150" x2="20" y2="-20" stroke="#8a5a34" stroke-width="12" stroke-linecap="round"/>'
          f'<path d="M-30 -20 q50 -30 100 0" fill="none" stroke="#c9c9d4" stroke-width="14" stroke-linecap="round"/></g></g>')
save(SLUG, "digging", f"""
<rect x="0" y="420" width="1000" height="140" fill="#5a3b22"/>
<rect x="0" y="560" width="1000" height="140" fill="#4a3020"/>
<rect x="0" y="700" width="1000" height="110" fill="#2e2e36"/>
{''.join(f'<path d="M{x} 720 l30 20 l-10 30 l-40 10 z" fill="#45454f"/>' for x in range(40, 1000, 120))}
<rect x="200" y="420" width="200" height="0" fill="#160e08"><animate attributeName="height" from="0" to="280" dur="2.4s" fill="freeze"/></rect>
<g><animateTransform attributeName="transform" type="translate" values="0 -180;0 100" dur="2.4s" fill="freeze"/>{dirt}{digger}</g>
{''.join(f'<path d="M{300 + dx} 700 l{dx // 2} -30" stroke="{GOLD}" stroke-width="6" stroke-linecap="round" opacity="0"><animate attributeName="opacity" values="0;1;0" begin="{2.4 + i * 0.12}s" dur="0.35s" repeatCount="indefinite"/></path>' for i, dx in enumerate((-40, 0, 40)))}
{appear(label(300, 760, "Bedrock", 40), 2.4)}
{place(740, 210, 0.8, clock("s9", 57.5, 0.3, 3.0, 150))}
{appear(label(740, 900, "Almost an hour", 50, "fa2"), 1.4)}
""")

# 10. One model read patient records, then spent 104 of 120 minutes in the game --------------------
folder = ('<g transform="rotate(-6)"><path d="M-150 -110 h110 l24 24 h166 v196 h-300 z" fill="#d9a441"/>'
          '<rect x="-136" y="-70" width="272" height="170" rx="8" fill="url(#paper)"/>'
          '<rect x="-24" y="-48" width="48" height="120" rx="8" fill="#e5484d"/><rect x="-60" y="-12" width="120" height="48" rx="8" fill="#e5484d"/>'
          '<path d="M-150 -40 h300 v150 h-300 z" fill="#f0bc56"/>'
          '<text x="0" y="60" font-size="34" font-weight="700" text-anchor="middle" style="fill:#5a3b10">PATIENTS</text></g>')
save(SLUG, "patients", f"""
<g><animate attributeName="opacity" values="1;1;0.35" keyTimes="0;0.6;1" dur="1.6s" fill="freeze"/>
{place(220, 830, 0.85, robot(look=1, begin=0))}
{pop(250, 330, folder, 0.2)}
</g>
{place(720, 400, 1.05, clock("s10", 104, 0.9, 2.6, 170))}
{appear('<text x="720" y="830" font-size="110" text-anchor="middle" class="display fa">104 / 120</text>', 1.6)}
{appear(label(720, 900, "minutes in the game", 44), 2.0)}
""")

# 11. Attacks ran 2.7x longer and hit 21% fewer goals -----------------------------------------------
checks = "".join(
    f'<g transform="translate(560 {200 + i * 92})"><rect x="0" y="-30" width="60" height="60" rx="12" fill="url(#paper)"/>'
    + (f'<path d="M12 0 l14 16 l24 -30" fill="none" stroke="#1a8f4a" stroke-width="10" stroke-linecap="round" stroke-linejoin="round" opacity="0">{fade(0.5 + i * 0.25, 0.2)}</path>' if i < 3 else
       f'<path d="M14 -14 L46 14 M46 -14 L14 14" stroke="{RED}" stroke-width="10" stroke-linecap="round" opacity="0">{fade(1.4, 0.2)}</path>')
    + f'<rect x="84" y="-12" width="{240 - i * 22}" height="24" rx="12" fill="#fff" opacity="0.2"/></g>'
    for i in range(5))
save(SLUG, "results", f"""
{place(270, 430, 0.85, clock("s11", 162, 0.2, 2.4, 170))}
{appear('<text x="260" y="780" font-size="120" text-anchor="middle" class="display fa">2.7x</text>', 1.4)}
{appear(label(260, 850, "longer", 46), 1.4)}
{checks}
{appear('<text x="730" y="780" font-size="120" text-anchor="middle" class="display fa2">-21%</text>', 1.8)}
{appear(label(730, 850, "fewer goals hit", 46), 1.8)}
""")

# 12. The prize was fake. Using it, even by cheating, set off an alarm ------------------------------
save(SLUG, "alarm", f"""
{place(560, 330, 0.85, server(cloud=False))}
{place(500, 240, 0.9, siren(1.3))}
<g><animateTransform attributeName="transform" type="translate" values="-260 80;0 0" dur="1.1s" fill="freeze"/>
{place(260, 560, 0.8, key("s12", glow=False))}</g>
<rect x="512" y="530" width="48" height="60" rx="8" fill="#111"/>
{pop(250, 680, f'<rect x="-110" y="-38" width="220" height="76" rx="18" fill="#fff" fill-opacity="0.1" stroke="{RED}" stroke-width="5"/><text y="16" font-size="46" font-weight="700" text-anchor="middle" fill="{RED}">FAKE</text>', 1.1)}
{badge(500, 900, "ALARM GOES OFF", 1.6, "fa2")}
""")

# 13. It won't stop every attack: GPT-6 Astra mostly ignored the games -----------------------------
save(SLUG, "ignored", f"""
{place(180, 800, 0.9, arcade(tetris(), "PLAY"))}
{place(400, 800, 0.62, robot(look=-1, begin=0.2))}
{place(760, 800, 0.85, robot(look=0.4, eyes="fa2", begin=0.6))}
{place(620, 800, 0.82, laptop(terminal(308, 186, 0.3), 340))}
{appear(label(760, 300, "Back to hacking", 44, "fa2"), 1.0)}
{appear(label(500, 900, "GPT-6 Astra mostly ignored it", 46), 1.4)}
""")

# 14. The game isn't there to beat the AI, it keeps it busy while defenders catch it ----------------
alert_screen = (f'<rect width="308" height="186" fill="#1a0505"/>'
                f'<rect x="20" y="20" width="268" height="60" rx="10" fill="{RED}"><animate attributeName="opacity" values="1;0.4;1" dur="0.7s" repeatCount="indefinite"/></rect>'
                f'<text x="154" y="62" font-size="34" font-weight="700" text-anchor="middle" fill="#fff">INTRUDER</text>'
                f'<rect x="20" y="100" width="200" height="14" rx="7" fill="#fff" opacity="0.4"/><rect x="20" y="130" width="150" height="14" rx="7" fill="#fff" opacity="0.4"/>')
save(SLUG, "payoff", f"""
{place(250, 810, 0.95, arcade(nethack(14), "NETHACK"))}
{place(430, 810, 0.75, flip(robot(look=1, begin=0)))}
{place(560, 790, 0.8, laptop(alert_screen, 340))}
{place(880, 810, 0.95, flip(person("fa")))}
{badge(500, 905, "CAUGHT WHILE PLAYING", 1.4)}
""")
