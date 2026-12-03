"""Illustrations for the 'gemini-live-translate' video. Run:  python tools/art_gemini_live_translate.py

Objects (people, earbud, headphones, earbud case, phone with a translate screen, word tiles, stopwatch,
balance, hourglass, magnifier, AI glasses) are drawn once in their own coordinates and placed with
translate+scale, so every scene can reuse them at any size.
"""
import math
import random

from artlib import appear, badge, bob, draw, fade, label, phone, pop, save, shadow, waves

SLUG = "gemini-live-translate"
GREEN = "#3ddc84"
RED = "#ff4d4d"
SAND = "#f2c66d"


def place(x: float, y: float, s: float, inner: str) -> str:
    return f'<g transform="translate({x} {y}) scale({s})">{inner}</g>'


# --- objects ------------------------------------------------------------------------------------

def earbud(led: bool = True) -> str:
    """A white earbud at (0,0) = centre of the head, about 52 wide and 90 tall."""
    dot = (f'<circle cx="0" cy="48" r="5" class="fa"><animate attributeName="opacity" values="1;0.2;1" '
           f'dur="0.9s" repeatCount="indefinite"/></circle>' if led else "")
    return (f'<rect x="-9" y="6" width="18" height="64" rx="9" fill="url(#steel)" stroke="#9a9aa6" stroke-width="2"/>'
            f'<ellipse cx="0" cy="0" rx="27" ry="24" fill="url(#steel)" stroke="#9a9aa6" stroke-width="2"/>'
            f'<ellipse cx="-6" cy="-2" rx="12" ry="10" fill="#2a2a33"/>'
            f'<ellipse cx="8" cy="-12" rx="8" ry="4" fill="#fff" opacity="0.8"/>{dot}')


def person(look: str = "right", shirt: str = "fa2", talking: bool = False, bud: bool = False,
           hair: str = "#2a1d18", skin: str = "#f2c6a0") -> str:
    """A standing person at (0,0) = feet centre, about 520 tall, facing `look`."""
    flip = "" if look == "right" else ' transform="scale(-1 1)"'
    if talking:
        mouth = (f'<ellipse cx="40" cy="-424" rx="12" ry="6" fill="#7a3f30">'
                 f'<animate attributeName="ry" values="3;11;5;12;4;9;3" dur="0.7s" repeatCount="indefinite"/></ellipse>')
    else:
        mouth = '<path d="M28 -426 q14 8 26 -2" fill="none" stroke="#7a3f30" stroke-width="5" stroke-linecap="round"/>'
    ear = f'<ellipse cx="-40" cy="-448" rx="13" ry="19" fill="#e8b48c"/>'
    if bud:
        ear += place(-44, -452, 0.5, earbud())
    return f"""<g{flip}>{shadow(0, 8, 120, 16)}
<rect x="-52" y="-230" width="42" height="236" rx="20" fill="#2b3550"/>
<rect x="10" y="-230" width="42" height="236" rx="20" fill="#2b3550"/>
<path d="M-82 -230 q0 -150 82 -158 q82 8 82 158 z" class="{shirt}"/>
<path d="M-40 -380 q40 20 80 0" fill="none" stroke="#000" stroke-opacity="0.2" stroke-width="8"/>
<path d="M60 -350 q60 40 64 120" fill="none" stroke="{skin}" stroke-width="30" stroke-linecap="round"/>
<path d="M-60 -350 q-40 60 -40 130" fill="none" stroke="{skin}" stroke-width="30" stroke-linecap="round"/>
<rect x="-16" y="-410" width="32" height="34" rx="10" fill="#e8b48c"/>
<circle cx="0" cy="-458" r="64" fill="{skin}"/>
<path d="M-64 -470 q4 -66 70 -64 q56 2 62 56 q-38 -26 -132 8 z" fill="{hair}"/>
<circle cx="34" cy="-458" r="8" fill="#1a1a1a"/>
{mouth}{ear}</g>"""


def mouth_xy(fx: float, fy: float, s: float, look: str = "right") -> tuple[float, float]:
    """Canvas point just in front of the mouth of a person placed at (fx, fy) with scale s."""
    d = 1 if look == "right" else -1
    return fx + d * 62 * s, fy - 424 * s


def ear_xy(fx: float, fy: float, s: float, look: str = "right") -> tuple[float, float]:
    d = 1 if look == "right" else -1
    return fx - d * 44 * s, fy - 452 * s


def buzz(x: float, y: float, s: float = 1, start: float = 1.0) -> str:
    """A small glow pulsing around an earbud, kept off the face."""
    return waves(x, y, "sa", 2, 16 * s, 46 * s, 1.2, 4, start=start)


def voice(x: float, y: float, d: int = 1, cls: str = "sa2", n: int = 3, step: float = 34, width: float = 9) -> str:
    """Sound arcs leaving a mouth at (x, y) in direction d (+1 right, -1 left)."""
    out = []
    for i in range(1, n + 1):
        r = step * i
        dx, dy = r * math.cos(math.radians(45)), r * math.sin(math.radians(45))
        sweep = 1 if d > 0 else 0
        out.append(f'<path d="M{x + d * dx:.0f} {y - dy:.0f} A{r} {r} 0 0 {sweep} {x + d * dx:.0f} {y + dy:.0f}" '
                   f'class="nf {cls}" stroke-width="{width}" stroke-linecap="round" opacity="0">'
                   f'<animate attributeName="opacity" values="0;1;0" begin="{i * 0.18}s" dur="1.1s" repeatCount="indefinite"/></path>')
    return "".join(out)


def tscreen(uid: str, a: str = "EN", b: str = "ES", begin: float = 0) -> str:
    """The Translate app screen, drawn in a 276x536 screen."""
    bars1 = "".join(f'<rect x="38" y="{156 + i * 30}" width="{w}" height="14" rx="7" fill="#fff" opacity="0.35"/>'
                    for i, w in enumerate((196, 160, 110)))
    bars2 = "".join(f'<rect x="38" y="{288 + i * 30}" width="0" height="14" rx="7" class="fa">'
                    f'<animate attributeName="width" from="0" to="{w}" begin="{begin + 0.4 + i * 0.4}s" dur="0.4s" fill="freeze"/></rect>'
                    for i, w in enumerate((190, 150, 120)))
    mic = ('<rect x="128" y="424" width="20" height="36" rx="10" fill="#0a0a0a"/>'
           '<path d="M118 446 a20 20 0 0 0 40 0" fill="none" stroke="#0a0a0a" stroke-width="6" stroke-linecap="round"/>'
           '<line x1="138" y1="466" x2="138" y2="478" stroke="#0a0a0a" stroke-width="6"/>')
    return (f'<clipPath id="{uid}sc"><rect x="0" y="0" width="276" height="536" rx="34"/></clipPath>'
            f'<g clip-path="url(#{uid}sc)">'
            f'<rect x="18" y="52" width="100" height="56" rx="28" class="fa2"/>'
            f'<text x="68" y="92" font-size="32" font-weight="700" text-anchor="middle" style="fill:#0a0a0a">{a}</text>'
            f'<rect x="158" y="52" width="100" height="56" rx="28" class="fa"/>'
            f'<text x="208" y="92" font-size="32" font-weight="700" text-anchor="middle" style="fill:#0a0a0a">{b}</text>'
            f'<path d="M126 72 h24 l-8 -8 M150 90 h-24 l8 8" fill="none" stroke="#fff" stroke-width="5" stroke-linecap="round"/>'
            f'<rect x="18" y="132" width="240" height="114" rx="18" fill="#fff" opacity="0.08"/>{bars1}'
            f'<rect x="18" y="264" width="240" height="114" rx="18" class="fa" opacity="0.16"/>{bars2}'
            f'{waves(138, 450, "sa", 3, 44, 92, 1.6, 4)}'
            f'<circle cx="138" cy="450" r="44" class="fa"/>{mic}</g>')


def tphone(uid: str, a: str = "EN", b: str = "ES", begin: float = 0) -> str:
    """A phone running Translate at (0,0), 300x560."""
    return shadow(150, 575, 150, 18) + phone(0, 0, 300, 560, tscreen(uid, a, b, begin))


def tile(text: str, w: float, kind: str = "paper") -> str:
    """A word tile centred at (0,0), w wide and 110 tall."""
    fill = 'fill="url(#paper)"' if kind == "paper" else f'class="{kind}"'
    return (f'<rect x="{-w / 2}" y="-47" width="{w}" height="110" rx="24" fill="#000" opacity="0.3"/>'
            f'<rect x="{-w / 2}" y="-55" width="{w}" height="110" rx="24" {fill}/>'
            f'<rect x="{-w / 2 + 14}" y="-45" width="{w - 28}" height="14" rx="7" fill="#fff" opacity="0.35"/>'
            f'<text x="0" y="20" font-size="58" font-weight="700" text-anchor="middle" style="fill:#111">{text}</text>')


def check(r: float = 40) -> str:
    return (f'<circle r="{r}" fill="{GREEN}"/><path d="M{-r * .45} 0 l{r * .3} {r * .35} l{r * .6} {-r * .7}" fill="none" '
            f'stroke="#fff" stroke-width="{r * .25}" stroke-linecap="round" stroke-linejoin="round"/>')


def cross(r: float = 40) -> str:
    return (f'<circle r="{r}" fill="{RED}"/><path d="M{-r * .4} {-r * .4} L{r * .4} {r * .4} M{r * .4} {-r * .4} L{-r * .4} {r * .4}" '
            f'stroke="#fff" stroke-width="{r * .25}" stroke-linecap="round"/>')


def headphones() -> str:
    """Over-ear headphones at (0,0) = centre between the cups, about 330 wide."""
    cup = lambda sx: (f'<g transform="scale({sx} 1)"><rect x="-168" y="-10" width="86" height="160" rx="40" fill="url(#metal)" '
                      f'stroke="#fff" stroke-opacity="0.3" stroke-width="3"/>'
                      f'<rect x="-96" y="4" width="30" height="132" rx="15" fill="#2a2a33"/>'
                      f'<circle cx="-125" cy="70" r="16" class="fa" opacity="0.8"/>'
                      f'<rect x="-156" y="2" width="10" height="60" rx="5" fill="#fff" opacity="0.15"/></g>')
    return (f'{shadow(0, 170, 190, 16)}'
            f'<path d="M-126 10 C-130 -210 130 -210 126 10" fill="none" stroke="url(#metal)" stroke-width="34" stroke-linecap="round"/>'
            f'<path d="M-110 -40 C-100 -170 100 -170 110 -40" fill="none" stroke="#fff" stroke-opacity="0.18" stroke-width="6"/>'
            f'{cup(1)}{cup(-1)}')


def case() -> str:
    """An earbud charging case at (0,0), about 250 wide, with two earbuds beside it."""
    return (f'{shadow(0, 95, 170, 16)}'
            f'<rect x="-120" y="-70" width="240" height="160" rx="70" fill="url(#steel)" stroke="#9a9aa6" stroke-width="3"/>'
            f'<line x1="-118" y1="-14" x2="118" y2="-14" stroke="#9a9aa6" stroke-width="4"/>'
            f'<rect x="-90" y="-60" width="120" height="14" rx="7" fill="#fff" opacity="0.7"/>'
            f'<circle cx="0" cy="40" r="8" class="fa"><animate attributeName="opacity" values="1;0.2;1" dur="1.2s" repeatCount="indefinite"/></circle>'
            f'{place(-170, -10, 1.2, earbud(False))}{place(170, -10, 1.2, earbud(False))}')


def stopwatch(secs: float, stroke: str, begin: float = 0.3, dial: float = 4) -> str:
    """A stopwatch at (0,0), radius 160. The hand really runs for `secs` seconds and stops."""
    ang = secs / dial * 360
    ticks = "".join(
        f'<line x1="0" y1="-128" x2="0" y2="{-112 if i % 4 == 0 else -120}" stroke="#222" stroke-width="{6 if i % 4 == 0 else 3}" '
        f'transform="rotate({i * 360 / (dial * 4)})"/>' for i in range(int(dial * 4)))
    frac = secs / dial
    return (f'{shadow(0, 180, 150, 16)}'
            f'<rect x="-24" y="-222" width="48" height="34" rx="9" fill="url(#steel)"/>'
            f'<rect x="-12" y="-192" width="24" height="34" fill="url(#metal)"/>'
            f'<rect x="96" y="-160" width="36" height="26" rx="7" fill="url(#steel)" transform="rotate(40)"/>'
            f'<circle r="162" fill="url(#metal)" stroke="#fff" stroke-opacity="0.3" stroke-width="4"/>'
            f'<circle r="140" fill="url(#paper)"/>{ticks}'
            f'<circle r="80" fill="none" {stroke} stroke-width="70" opacity="0.45" pathLength="1" stroke-dasharray="0 1" transform="rotate(-90)">'
            f'<animate attributeName="stroke-dasharray" from="0 1" to="{frac:.3f} 1" begin="{begin}s" dur="{secs}s" fill="freeze"/></circle>'
            f'<g><animateTransform attributeName="transform" type="rotate" from="0" to="{ang:.1f}" begin="{begin}s" dur="{secs}s" fill="freeze"/>'
            f'<line x1="0" y1="18" x2="0" y2="-124" stroke="#111" stroke-width="8" stroke-linecap="round"/></g>'
            f'<circle r="14" fill="#111"/>')


def hourglass() -> str:
    """An hourglass at (0,0), about 140 wide and 240 tall, sand running."""
    return (f'<rect x="-80" y="-122" width="160" height="22" rx="8" fill="#8a5a36"/>'
            f'<rect x="-80" y="100" width="160" height="22" rx="8" fill="#8a5a36"/>'
            f'<rect x="-70" y="-100" width="10" height="200" fill="#6b4a32"/><rect x="60" y="-100" width="10" height="200" fill="#6b4a32"/>'
            f'<path d="M-52 -100 H52 C52 -40 10 -14 6 0 C10 14 52 40 52 100 H-52 C-52 40 -10 14 -6 0 C-10 -14 -52 -40 -52 -100 Z" '
            f'fill="#fff" fill-opacity="0.18" stroke="#fff" stroke-opacity="0.5" stroke-width="4"/>'
            f'<g transform="translate(0 -6)"><g><animateTransform attributeName="transform" type="scale" values="1;0.25" dur="4s" fill="freeze"/>'
            f'<path d="M-42 -76 H42 L0 0 Z" fill="{SAND}"/></g></g>'
            f'<line x1="0" y1="-6" x2="0" y2="96" stroke="{SAND}" stroke-width="4" stroke-dasharray="8 6">'
            f'<animate attributeName="stroke-dashoffset" from="0" to="-28" dur="0.4s" repeatCount="indefinite"/></line>'
            f'<g transform="translate(0 98)"><g><animateTransform attributeName="transform" type="scale" values="0.3;1" dur="4s" fill="freeze"/>'
            f'<path d="M-46 0 Q0 -66 46 0 Z" fill="{SAND}"/></g></g>')


def bubble(x: float, y: float, w: float, h: float, tail_x: float, inner: str = "") -> str:
    """A white speech bubble with its tail pointing down at tail_x."""
    return (f'<rect x="{x}" y="{y + 8}" width="{w}" height="{h}" rx="40" fill="#000" opacity="0.3"/>'
            f'<path d="M{tail_x - 30} {y + h - 2} L{tail_x + 6} {y + h + 64} L{tail_x + 40} {y + h - 2} Z" fill="url(#paper)"/>'
            f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="40" fill="url(#paper)"/>{inner}')


def glasses(uid: str) -> str:
    """Smart glasses seen from the front at (0,0), about 820 wide. Translated captions in the right lens."""
    lens = lambda x: (f'<rect x="{x - 14}" y="-134" width="328" height="258" rx="86" fill="url(#metal)" stroke="#fff" stroke-opacity="0.3" stroke-width="4"/>'
                      f'<rect x="{x + 6}" y="-114" width="288" height="218" rx="70" fill="url(#screen)" opacity="0.92"/>'
                      f'<path d="M{x + 40} -80 q40 -20 90 -16" fill="none" stroke="#fff" stroke-opacity="0.25" stroke-width="10" stroke-linecap="round"/>')
    caps = "".join(
        f'<rect x="{90}" y="{-20 + i * 40}" width="0" height="18" rx="9" class="fa">'
        f'<animate attributeName="width" values="0;{w};{w};0" keyTimes="0;0.25;0.9;1" begin="{0.6 + i * 0.35}s" dur="3.2s" repeatCount="indefinite"/></rect>'
        for i, w in enumerate((200, 150)))
    return (f'{shadow(0, 190, 380, 22)}'
            f'<path d="M-440 -70 L-470 120" stroke="url(#metal)" stroke-width="40" stroke-linecap="round"/>'
            f'<path d="M440 -70 L470 120" stroke="url(#metal)" stroke-width="40" stroke-linecap="round"/>'
            f'{lens(-400)}{lens(86)}'
            f'<path d="M-90 -60 Q0 -110 90 -60" fill="none" stroke="url(#metal)" stroke-width="30" stroke-linecap="round"/>'
            f'<rect x="-440" y="-96" width="64" height="60" rx="18" fill="#1b1b22"/>'
            f'<rect x="376" y="-96" width="64" height="60" rx="18" fill="#1b1b22"/>'
            f'<circle cx="-408" cy="-66" r="17" fill="#000" stroke="#55555f" stroke-width="5"/>'
            f'<circle cx="-412" cy="-70" r="5" fill="#fff" opacity="0.6"/>'
            f'<circle cx="408" cy="-66" r="9" class="fa"><animate attributeName="opacity" values="1;0.2;1" dur="0.8s" repeatCount="indefinite"/></circle>'
            f'<g>{caps}</g>')


def magnifier() -> str:
    """A magnifying glass with the lens centred at (0,0), radius 120."""
    return (f'<line x1="88" y1="88" x2="190" y2="190" stroke="url(#metal)" stroke-width="40" stroke-linecap="round"/>'
            f'<circle r="120" fill="#fff" fill-opacity="0.08" stroke="url(#steel)" stroke-width="22"/>'
            f'<path d="M-70 -60 a90 90 0 0 1 50 -36" fill="none" stroke="#fff" stroke-opacity="0.5" stroke-width="10" stroke-linecap="round"/>')


def bars(x0: float, x1: float, y: float, hmax: float, cls: str, seed: int, step: float = 24, w: float = 14,
         begin: float = 0, grow: float = 0) -> str:
    """Live audio bars centred on y between x0 and x1. If grow > 0 the bars appear left to right over `grow` s."""
    rnd = random.Random(seed)
    out = []
    n = int((x1 - x0) / step)
    for i in range(n):
        x = x0 + i * step
        env = 0.35 + 0.65 * abs(math.sin(i / n * math.pi * 2.3 + seed))
        hs = [max(10, hmax * env * rnd.uniform(0.3, 1)) for _ in range(3)]
        vals = ";".join(f"{h:.0f}" for h in hs + hs[:1])
        ys = ";".join(f"{y - h / 2:.0f}" for h in hs + hs[:1])
        d = rnd.uniform(0.5, 0.9)
        b = begin + (i / n * grow if grow else 0)
        op = f'opacity="0">{fade(b, 0.1)}' if grow or begin else ">"
        out.append(f'<rect x="{x:.0f}" y="{y - hs[0] / 2:.0f}" width="{w}" height="{hs[0]:.0f}" rx="{w / 2}" class="{cls}" {op}'
                   f'<animate attributeName="height" values="{vals}" dur="{d:.2f}s" repeatCount="indefinite"/>'
                   f'<animate attributeName="y" values="{ys}" dur="{d:.2f}s" repeatCount="indefinite"/></rect>')
    return "".join(out)


def link(x0: float, y0: float, x1: float, y1: float, bend: float, cls: str = "sa", begin: float = 0) -> str:
    """A dashed, flowing sound path between two points."""
    mx, my = (x0 + x1) / 2, (y0 + y1) / 2 + bend
    return (f'<path d="M{x0:.0f} {y0:.0f} Q{mx:.0f} {my:.0f} {x1:.0f} {y1:.0f}" class="nf {cls}" stroke-width="9" '
            f'stroke-linecap="round" stroke-dasharray="4 22" opacity="0">{fade(begin)}'
            f'<animate attributeName="stroke-dashoffset" from="0" to="-52" dur="0.5s" repeatCount="indefinite"/></path>')


# --- scenes -------------------------------------------------------------------------------------

def conversation(uid: str, extra: str = "", phone_begin: float = 0.4) -> str:
    """Speaker on the left, listener with an earbud on the right, phone translating in between."""
    sx, lx, fy = 180, 820, 930
    mx, my = mouth_xy(sx, fy, 1)
    ex, ey = ear_xy(lx, fy, 1, "left")
    return (f'{place(sx, fy, 1, person("right", "fa2", talking=True))}'
            f'{place(lx, fy, 1, person("left", "fa", bud=True))}'
            f'{voice(mx + 8, my, 1, "sa2")}'
            f'{bob(place(410, 300, 0.6, tphone(uid, begin=phone_begin)), 8, 3)}'
            f'{link(410, my - 10, mx + 120, my, -10, "sa2", 0.2)}'
            f'{link(590, 380, ex - 30, ey - 20, -60, "sa", 0.9)}'
            f'{buzz(ex, ey, 1, 1.0)}{extra}')


# 1. Hook: a stranger's words, into your ear, in your language
save(SLUG, "hook", f"""
{conversation("h")}
{badge(500, 120, "LIVE TRANSLATE", 1.4)}
""")

# 2. Gemini 4 Live Translate in the Translate app, 70+ languages
greet = [("Hola", 150, 250), ("Bonjour", 150, 500), ("Ciao", 150, 750),
         ("Hallo", 850, 250), ("Olá", 850, 500), ("Merhaba", 850, 750)]
bubbles = "".join(
    pop(x, y, bubble(-115, -60, 230, 110, 60 if x < 500 else -60,
                     f'<text x="0" y="16" font-size="{46 if len(t) < 6 else 40}" font-weight="700" text-anchor="middle" style="fill:#111">{t}</text>'),
        0.5 + i * 0.25)
    for i, (t, x, y) in enumerate(greet))
save(SLUG, "app", f"""
{waves(500, 470, "sa", 3, 220, 470, 2.4, 6, 0.5)}
{place(325, 120, 1.17, tphone("a"))}
{bubbles}
{badge(500, 930, "70+ LANGUAGES", 2.1)}
""")

# 3. Works with any headphones, on Android and iPhone
save(SLUG, "headphones", f"""
{bob(place(400, 40, 0.67, tphone("hp")), 6, 3)}
{link(420, 330, 250, 580, -40, "sa", 0.3)}
{link(580, 330, 750, 600, -40, "sa", 0.6)}
{pop(250, 720, headphones(), 0.4)}
{pop(750, 730, case(), 0.8)}
{appear(label(500, 960, "Any headphones", 54, "fa"), 1.2)}
""")

# 4. How do you translate someone who hasn't finished talking?
sx, fy = 190, 930
mx, my = mouth_xy(sx, fy, 1)
save(SLUG, "question", f"""
{place(sx, fy, 1, person("right", "fa2", talking=True))}
{place(830, fy, 1, person("left", "fa", bud=True))}
{bars(mx + 30, 690, my, 110, "fa2", 3, grow=3.5)}
{pop(830, 290, '<circle r="70" class="fa"/><text y="42" font-size="120" font-weight="700" text-anchor="middle" style="fill:#0a0a0a">?</text>', 0.8)}
""")

# 5. Start before they stop, keep listening while you speak
sx, lx, fy, s = 140, 860, 560, 0.62
mx, my = mouth_xy(sx, fy, s)
ex, ey = ear_xy(lx, fy, s, "left")
lane = lambda y, cls: (f'<rect x="60" y="{y - 60}" width="880" height="120" rx="30" fill="#fff" fill-opacity="0.06" '
                       f'stroke="#fff" stroke-opacity="0.18" stroke-width="3"/>')
save(SLUG, "overlap", f"""
{place(sx, fy, s, person("right", "fa2", talking=True))}
{place(lx, fy, s, person("left", "fa", bud=True))}
{voice(mx + 6, my, 1, "sa2", 3, 24, 7)}
{buzz(ex, ey, 0.62, 1.3)}
{bob(place(410, 140, 0.6, tphone("o")), 6, 3)}
{lane(700, "fa2")}{lane(850, "fa")}
{bars(240, 920, 700, 80, "fa2", 5, begin=0.1, grow=3.2)}
{bars(240, 920, 850, 80, "fa", 9, begin=1.2, grow=3.2)}
{place(100, 700, 0.5, f'<circle r="60" class="fa2"/>' + voice(0, 0, 1, "sw", 2, 26, 9))}
{place(84, 850, 0.62, earbud())}
<line x1="240" y1="630" x2="240" y2="920" stroke="#fff" stroke-width="5" stroke-opacity="0.8">
  <animate attributeName="x1" from="240" to="920" begin="0.1s" dur="4.4s" fill="freeze"/>
  <animate attributeName="x2" from="240" to="920" begin="0.1s" dur="4.4s" fill="freeze"/>
</line>
""")

# 6. Old model: more than three seconds. New: under two
save(SLUG, "faster", f"""
{place(270, 420, 1, stopwatch(3.2, 'stroke="#8a8a96"', 0.3))}
{place(730, 420, 1, stopwatch(1.8, 'class="sa"', 0.3))}
{appear('<text x="270" y="760" font-size="110" text-anchor="middle" class="display" style="fill:#9a9aa6">3+ SEC</text>', 0.3)}
{appear('<text x="730" y="760" font-size="110" text-anchor="middle" class="display fa">&lt; 2 SEC</text>', 2.1)}
{pop(860, 290, check(46), 2.2)}
{badge(500, 900, "NEARLY HALF THE WAIT", 2.6)}
""")

# 7. Languages don't put words in the same order
circ = lambda c: f'<circle r="40" class="{c}"/>'
sq = lambda c: f'<rect x="-38" y="-38" width="76" height="76" rx="10" class="{c}"/>'
tri = '<path d="M0 -44 L44 36 L-44 36 Z" fill="#ffd23f"/>'
row = lambda x0, shapes, b: "".join(pop(x0 + i * 110, 230, s_, b + i * 0.2) for i, s_ in enumerate(shapes))
sx, lx, fy, s = 200, 800, 945, 0.8
save(SLUG, "order", f"""
{bubble(50, 140, 400, 180, 230)}{bubble(550, 140, 400, 180, 770)}
{row(140, [circ("fa"), sq("fa2"), tri], 0.3)}
{row(640, [circ("fa"), tri, sq("fa2")], 1.0)}
{draw("M250 300 C400 430 600 430 860 300", 1.8, 0.6, "nf sa2", 7, 'stroke-dasharray="1" opacity="0.9"')}
{draw("M360 300 C500 400 600 400 750 300", 2.0, 0.6, "nf", 7, 'stroke="#ffd23f"')}
{place(sx, fy, s, person("right", "fa2", talking=True))}
{place(lx, fy, s, person("left", "fa", talking=True, hair="#5a3825", skin="#c98d63"))}
""")

# 8. Hindi: "I eat an apple" becomes "I apple eat"
def sentence(y: float, moving: bool, begin: float = 1.2) -> str:
    t_i = place(220, y, 1, tile("I", 160))
    if not moving:
        return t_i + place(430, y, 1, tile("eat", 200, "fa2")) + place(710, y, 1, tile("an apple", 300))
    return (t_i + f'<g transform="translate(710 {y})">{tile("an apple", 300)}'
            f'<animateTransform attributeName="transform" type="translate" from="710 {y}" to="480 {y}" begin="{begin}s" dur="0.7s" fill="freeze"/></g>'
            f'<g transform="translate(430 {y})">{tile("eat", 200, "fa2")}'
            f'<animateTransform attributeName="transform" type="translate" values="430 {y};595 {y - 170};760 {y}" '
            f'begin="{begin}s" dur="0.9s" fill="freeze"/></g>')


save(SLUG, "hindi", f"""
{appear(label(140, 220, "English", 50, "fw", "start"), 0.1)}
{sentence(320, False)}
{appear(label(140, 560, "Hindi order", 50, "fa2", "start"), 0.6)}
{sentence(670, True)}
{draw("M430 760 Q595 860 760 760", 2.2, 0.5, "nf sa2", 8)}
{pop(760, 860, '<path d="M-20 -14 L0 10 L20 -14" fill="none" stroke-width="8" stroke-linecap="round" stroke-linejoin="round" class="sa2"/>', 2.6)}
""")

# 9. Too early: wrong guess. Too late: the conversation stalls
PX, PY = 500, 300
pan = lambda x, inner: (f'<g><animateTransform attributeName="transform" type="rotate" values="9 {x} {PY};-9 {x} {PY};9 {x} {PY}" '
                        f'dur="3.2s" repeatCount="indefinite"/>'
                        f'<line x1="{x - 120}" y1="{PY + 230}" x2="{x}" y2="{PY}" stroke="#c9c9d3" stroke-width="5"/>'
                        f'<line x1="{x + 120}" y1="{PY + 230}" x2="{x}" y2="{PY}" stroke="#c9c9d3" stroke-width="5"/>'
                        f'<g transform="translate({x} {PY + 150})">{inner}</g>'
                        f'<path d="M{x - 160} {PY + 226} h320 q-20 46 -160 46 q-140 0 -160 -46 z" fill="url(#steel)"/></g>')
early = place(0, 0, 1, tile("eat?", 200, "fa2")) + place(100, -50, 1, cross(34))
late = place(0, -18, 0.62, hourglass())
save(SLUG, "tradeoff", f"""
{shadow(500, 905, 220, 20)}
<path d="M380 900 L500 860 L620 900 Z" fill="url(#metal)"/>
<rect x="485" y="{PY}" width="30" height="570" rx="12" fill="url(#metal)"/>
<g><animateTransform attributeName="transform" type="rotate" values="-9 {PX} {PY};9 {PX} {PY};-9 {PX} {PY}" dur="3.2s" repeatCount="indefinite"/>
  <rect x="190" y="{PY - 14}" width="620" height="28" rx="14" fill="url(#steel)"/>
  {pan(200, early)}{pan(800, late)}
</g>
<circle cx="{PX}" cy="{PY}" r="26" class="fa"/>
{appear(label(200, 960, "Too early", 50, "fa2"), 0.3)}
{appear(label(800, 960, "Too late", 50, "fa"), 0.8)}
""")

# 10. More accurate, even for English and Hindi
row10 = (place(220, 200, 1, tile("I", 160)) + place(480, 200, 1, tile("an apple", 300))
         + place(760, 200, 1, tile("eat", 200, "fa2")))
checks = "".join(pop(x, 105, check(32), 1.0 + i * 0.3) for i, x in enumerate((220, 480, 760)))
save(SLUG, "accurate", f"""
{appear(row10, 0.1)}
{checks}
{bob(place(380, 330, 0.8, tphone("ac", "EN", "HI", 0.3)), 6, 3)}
{badge(500, 880, "MORE ACCURATE", 2.0)}
""")

# 11. Its voice sounded the most like the original speaker
def env_wave(x0: float, x1: float, y: float, amp: float, seed: int = 4) -> str:
    pts = []
    n = 120
    for i in range(n + 1):
        t = i / n
        e = math.sin(t * math.pi) * (0.55 + 0.45 * math.sin(t * 9 + seed))
        v = e * (math.sin(t * 61) * 0.7 + math.sin(t * 23 + 1) * 0.3)
        pts.append(f"{x0 + t * (x1 - x0):.0f} {y + amp * v:.1f}")
    return "M " + " L ".join(pts)


fy, s = 560, 0.62
mx, my = mouth_xy(150, fy, s)
ex, ey = ear_xy(850, fy, s, "left")
w1 = env_wave(290, 710, 230, 110)
w2 = env_wave(290, 710, 470, 110)
ties = "".join(f'<line x1="{x}" y1="300" x2="{x}" y2="400" stroke="#fff" stroke-opacity="0.35" stroke-width="4" stroke-dasharray="8 10" opacity="0">{fade(1.7 + k * 0.1)}</line>'
               for k, x in enumerate(range(340, 700, 60)))
save(SLUG, "voice", f"""
{place(150, fy, s, person("right", "fa2", talking=True))}
{place(850, fy, s, person("left", "fa", bud=True))}
{voice(mx + 6, my, 1, "sa2", 3, 24, 7)}
{draw(w1, 0.2, 1.2, "nf sa2", 8)}
{draw(w2, 1.0, 1.2, "nf sa", 8)}
{ties}
{buzz(ex, ey, 0.62, 1.6)}
{pop(500, 760, '<circle r="76" class="fa"/><path d="M-34 0 l22 24 l46 -50" fill="none" stroke="#0a0a0a" stroke-width="14" stroke-linecap="round" stroke-linejoin="round"/>', 2.2)}
{appear(label(500, 920, "Closest to the real voice", 50), 2.4)}
""")

# 12. A hidden SynthID watermark in every translation
rnd = random.Random(12)
marks = "".join(f'<rect x="{130 + c * 26}" y="{330 + r * 26}" width="16" height="16" rx="3" class="fa2"/>'
                for r in range(8) for c in range(28) if rnd.random() < 0.45)
mag_anim = 'values="270 440;730 440;270 440" dur="4.5s" repeatCount="indefinite"'
save(SLUG, "watermark", f"""
<defs><clipPath id="wmlens"><circle cx="0" cy="0" r="118">
  <animateTransform attributeName="transform" type="translate" {mag_anim}/></circle></clipPath></defs>
{bars(110, 900, 440, 230, "fa", 21)}
<g clip-path="url(#wmlens)"><rect x="0" y="0" width="1000" height="1000" class="fb" opacity="0.85"/>{marks}</g>
<g><animateTransform attributeName="transform" type="translate" {mag_anim}/>{magnifier()}</g>
{appear(label(500, 840, "Hidden SynthID watermark", 54, "fa2"), 0.5)}
""")

# 13. December 10: it comes to Google's AI glasses
save(SLUG, "glasses", f"""
{waves(500, 430, "sa", 3, 120, 470, 2.4, 5, 0.5)}
{bob(place(500, 430, 0.86, glasses("g")), 8, 3.4)}
{badge(500, 820, "DEC 10 · AI GLASSES", 1.0)}
""")

# 14. Payoff: under two seconds, your language, their voice
save(SLUG, "payoff", conversation("p", extra=place(500, 150, 0.42, stopwatch(1.8, 'class="sa"', 0.4))
                                   + appear(label(690, 175, "&lt; 2 sec", 64, "display fa", "start"), 2.3)))
