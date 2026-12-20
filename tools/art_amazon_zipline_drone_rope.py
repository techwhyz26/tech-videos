"""Illustrations for the 'amazon-zipline-drone-rope' video. Run:  python tools/art_amazon_zipline_drone_rope.py

Objects (Zipline's P2 aircraft, the droid on its tether, Amazon's own MK30 drone, a house, a patio table,
a cardboard box, an Amazon Now site, the Dallas skyline, a stylised person) are drawn once in their own
coordinates and placed with place(), so every scene reuses the same things.
"""
from artlib import appear, badge, bob, fade, label, pop, save, shadow

SLUG = "amazon-zipline-drone-rope"
CARD = "#c8955a"
GREEN = "#3ddc84"
SKY = "#8fd3ff"

EXTRA_DEFS = """<defs>
<linearGradient id="hull" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ffffff"/><stop offset="0.6" stop-color="#e3e7ef"/><stop offset="1" stop-color="#a9b1c2"/></linearGradient>
<linearGradient id="hulld" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#c9cfdb"/><stop offset="1" stop-color="#7e8798"/></linearGradient>
<linearGradient id="wood" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#b98350"/><stop offset="1" stop-color="#6e4422"/></linearGradient>
<linearGradient id="wall" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#f1e6d2"/><stop offset="1" stop-color="#c9b89a"/></linearGradient>
<linearGradient id="roof" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#c25a46"/><stop offset="1" stop-color="#7a2f24"/></linearGradient>
<linearGradient id="glass" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#bfe6ff"/><stop offset="1" stop-color="#3a7bb8"/></linearGradient>
<linearGradient id="grass" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#4fbf6a"/><stop offset="1" stop-color="#23703a"/></linearGradient>
<linearGradient id="card" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#e0b07a"/><stop offset="1" stop-color="#a8733e"/></linearGradient>
<linearGradient id="tower" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#3a4a66"/><stop offset="1" stop-color="#1c2538"/></linearGradient>
<linearGradient id="store" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#e8ecf2"/><stop offset="1" stop-color="#a7afbd"/></linearGradient>
</defs>"""


def place(x: float, y: float, s: float, inner: str) -> str:
    return f'<g transform="translate({x} {y}) scale({s})">{inner}</g>'


def scene(name: str, body: str) -> None:
    save(SLUG, name, EXTRA_DEFS + body)


# ---------------------------------------------------------------------------------------------
def rotor(cx: float, cy: float, r: float, dur: float = 0.14) -> str:
    """A lift rotor seen almost edge-on: a blurred disc with a blade flicking round."""
    return (f'<line x1="{cx}" y1="{cy}" x2="{cx}" y2="{cy + 26}" stroke="#7e8798" stroke-width="9"/>'
            f'<ellipse cx="{cx}" cy="{cy}" rx="{r}" ry="{r * 0.16:.1f}" fill="#fff" opacity="0.22"/>'
            f'<g transform="translate({cx} {cy})"><g><animateTransform attributeName="transform" type="scale" '
            f'values="1 1;0.05 1;-1 1;0.05 1;1 1" dur="{dur}s" repeatCount="indefinite"/>'
            f'<rect x="{-r}" y="-4" width="{2 * r}" height="8" rx="4" fill="#2a2f3a"/></g></g>'
            f'<circle cx="{cx}" cy="{cy}" r="7" fill="#2a2f3a"/>')


def zip_drone() -> str:
    """Zipline's P2 aircraft, seen from the side and a little below. (0,0) = belly hatch where the tether
    leaves. Fits in x -410..340, y -200..130."""
    return f"""
<polygon points="-40,-52 60,-52 175,-150 95,-150" fill="url(#hulld)"/>
<rect x="-70" y="-162" width="420" height="20" rx="10" fill="#b3bac8"/>
{rotor(-40, -182, 80)}{rotor(300, -182, 80)}
<path d="M-260 -5 C-260 -60 -190 -82 -100 -82 L150 -72 C215 -68 262 -45 300 -24 L300 8 C240 30 150 42 -100 42 C-205 42 -260 30 -260 -5 z" fill="url(#hull)" stroke="#8a93a5" stroke-width="3"/>
<path d="M-250 4 C-180 18 100 22 300 -6" class="nf sa" stroke-width="10" stroke-linecap="round"/>
<ellipse cx="-222" cy="-22" rx="22" ry="14" fill="#0b1220"/><circle cx="-228" cy="-27" r="5" fill="#fff" opacity="0.7"/>
<polygon points="250,-40 292,-140 326,-140 312,-26" fill="url(#hull)" stroke="#8a93a5" stroke-width="3"/>
<g transform="translate(326 -8)"><ellipse rx="9" ry="62" fill="#fff" opacity="0.22"/>
  <g><animateTransform attributeName="transform" type="scale" values="1 1;1 0.05;1 -1;1 0.05;1 1" dur="0.12s" repeatCount="indefinite"/>
  <rect x="-4" y="-62" width="8" height="124" rx="4" fill="#2a2f3a"/></g></g>
<rect x="-34" y="30" width="68" height="16" rx="6" fill="#4a5160"/>
<polygon points="-60,8 40,8 -95,118 -195,118" fill="url(#hull)" stroke="#8a93a5" stroke-width="3"/>
<rect x="-370" y="106" width="450" height="24" rx="12" fill="url(#hulld)"/>
{rotor(-325, 84, 88)}{rotor(40, 84, 88)}
<circle cx="-372" cy="118" r="6" fill="#ff5a5a"><animate attributeName="opacity" values="1;0.1;1" dur="1s" repeatCount="indefinite"/></circle>
"""


def fan(cx: float, cy: float, r: float = 38, dur: float = 0.22) -> str:
    return (f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="#1d222c" stroke="#d6dbe4" stroke-width="8"/>'
            f'<g transform="translate({cx} {cy})"><g><animateTransform attributeName="transform" type="rotate" '
            f'from="0" to="360" dur="{dur}s" repeatCount="indefinite"/>'
            + "".join(f'<path d="M0 0 L{r * 0.85:.0f} -8 L{r * 0.85:.0f} 8 z" fill="#8a93a5" transform="rotate({k * 90})"/>' for k in range(4))
            + f'</g><circle r="8" fill="#d6dbe4"/></g>')


def droid(uid: str, with_box: bool = True) -> str:
    """The delivery droid: a white pod with two ducted fans. (0,0) = centre, tether ring at (0,-98).
    Fits in x -135..135, y -105..95."""
    body = "M0 -90 C60 -90 80 -40 80 10 C80 60 50 95 0 95 C-50 95 -80 60 -80 10 C-80 -40 -60 -90 0 -90 z"
    box = (f'<rect x="-34" y="58" width="68" height="26" rx="4" fill="url(#card)"/>' if with_box else "")
    return f"""
<line x1="-80" y1="10" x2="-100" y2="10" stroke="#a9b1c2" stroke-width="12"/>
<line x1="80" y1="10" x2="100" y2="10" stroke="#a9b1c2" stroke-width="12"/>
{fan(-100, 10)}{fan(100, 10)}
<clipPath id="dr{uid}"><path d="{body}"/></clipPath>
<path d="{body}" fill="url(#hull)" stroke="#8a93a5" stroke-width="3"/>
<g clip-path="url(#dr{uid})"><rect x="-90" y="-8" width="180" height="20" class="fa"/>
  <path d="M-60 52 Q0 70 60 52 L60 120 L-60 120 z" fill="#3a4150"/>{box}</g>
<path d="M-40 -70 Q-55 -40 -55 -10" class="nf" stroke="#fff" stroke-width="8" stroke-linecap="round" opacity="0.8"/>
<circle cx="0" cy="-42" r="13" fill="#0b1220"/><circle cx="-4" cy="-46" r="4" fill="#fff" opacity="0.8"/>
<circle cx="0" cy="-98" r="9" fill="none" stroke="#d6dbe4" stroke-width="5"/>
"""


def mk30() -> str:
    """Amazon's own MK30-style drone: a hexagonal frame of six rotors around a pod. (0,0) = pod centre.
    Fits in x -275..275, y -80..90 (box hangs below separately)."""
    import math
    pts = [(220 * math.cos(math.radians(a)), 70 * math.sin(math.radians(a))) for a in range(0, 360, 60)]
    ring = " ".join(f"{x:.0f},{y:.0f}" for x, y in pts)
    back = "".join(rotor(x, y - 30, 58, 0.13) for x, y in pts if y < 1)
    front = "".join(rotor(x, y - 30, 58, 0.13) for x, y in pts if y >= 1)
    return f"""{back}
<polygon points="{ring}" fill="none" stroke="#2c3646" stroke-width="22" stroke-linejoin="round"/>
<polygon points="{ring}" fill="none" stroke="#6d7c94" stroke-width="10" stroke-linejoin="round"/>
<rect x="-70" y="-36" width="140" height="76" rx="30" fill="url(#hulld)" stroke="#4a5160" stroke-width="3"/>
<rect x="-50" y="-6" width="100" height="12" rx="6" class="fa2"/>
{front}"""


def box(s: float = 1) -> str:
    """A cardboard box, (0,0) = centre of its front face (100x80)."""
    return (f'<g transform="scale({s})"><polygon points="-50,-40 -26,-62 74,-62 50,-40" fill="#e9c08e"/>'
            f'<polygon points="50,-40 74,-62 74,18 50,40" fill="#9c6a38"/>'
            f'<rect x="-50" y="-40" width="100" height="80" fill="url(#card)"/>'
            f'<rect x="-8" y="-40" width="16" height="80" fill="#e8d3a8" opacity="0.8"/>'
            f'<polygon points="-8,-40 8,-40 32,-62 16,-62" fill="#f3e3c0" opacity="0.8"/></g>')


def house() -> str:
    """A small house; (0,0) = ground centre. Fits in x -250..250, y -390..0."""
    win = lambda x: (f'<rect x="{x}" y="-170" width="80" height="70" rx="6" fill="url(#glass)" stroke="#fff" stroke-width="6"/>'
                     f'<line x1="{x + 40}" y1="-170" x2="{x + 40}" y2="-100" stroke="#fff" stroke-width="5"/>')
    return f"""{shadow(0, 4, 240, 18)}
<rect x="130" y="-360" width="44" height="90" fill="#8c3b2e"/>
<rect x="-200" y="-230" width="400" height="230" fill="url(#wall)"/>
<polygon points="-245,-222 0,-385 245,-222" fill="url(#roof)"/>
<rect x="-245" y="-232" width="490" height="16" rx="6" fill="#5e2219"/>
{win(-170)}{win(90)}
<rect x="-42" y="-140" width="84" height="140" rx="6" fill="#6b3f22"/>
<circle cx="24" cy="-70" r="7" fill="#e8b84a"/>
<rect x="-70" y="-14" width="140" height="14" fill="#9a8f80"/>
"""


def table(uid: str, target: bool = True) -> str:
    """A round patio table; (0,0) = ground centre, top at y=-150. Target rings pulse on the top."""
    rings = ""
    if target:
        rings = "".join(
            f'<ellipse cx="0" cy="-152" rx="{30 + k * 40}" ry="{9 + k * 12}" class="nf sa" stroke-width="6" opacity="0.9">'
            f'<animate attributeName="opacity" values="0.9;0.2;0.9" dur="1.2s" begin="{k * 0.2:.1f}s" repeatCount="indefinite"/></ellipse>'
            for k in range(3))
    return f"""{shadow(0, 4, 170, 16)}
<rect x="-12" y="-150" width="24" height="150" fill="#4a3018"/>
<path d="M-90 0 L0 -40 L90 0" class="nf" stroke="#4a3018" stroke-width="14" stroke-linecap="round"/>
<ellipse cx="0" cy="-138" rx="170" ry="50" fill="#5e3a1c"/>
<ellipse cx="0" cy="-150" rx="170" ry="50" fill="url(#wood)"/>
<ellipse cx="-40" cy="-162" rx="90" ry="18" fill="#fff" opacity="0.12"/>
{rings}"""


def chair(flip: bool = False) -> str:
    sx = -1 if flip else 1
    return (f'<g transform="scale({sx} 1)">{shadow(0, 4, 70, 10, 0.4)}'
            f'<rect x="-50" y="-170" width="16" height="170" rx="6" fill="#4a3018"/>'
            f'<rect x="-50" y="-180" width="20" height="110" rx="8" fill="url(#wood)"/>'
            f'<rect x="-50" y="-84" width="110" height="18" rx="6" fill="url(#wood)"/>'
            f'<rect x="46" y="-70" width="14" height="70" rx="6" fill="#4a3018"/></g>')


def person(colour: str = "#3a76f0", reach: bool = True) -> str:
    """A stylised person, (0,0) = feet. About 300 tall. Arms up when reaching."""
    arms = ('<path d="M-36 -200 Q-80 -260 -70 -330" class="nf" stroke="#e0a27c" stroke-width="24" stroke-linecap="round"/>'
            '<path d="M36 -200 Q80 -260 70 -330" class="nf" stroke="#e0a27c" stroke-width="24" stroke-linecap="round"/>'
            if reach else
            '<path d="M-40 -200 L-60 -110" class="nf" stroke="#e0a27c" stroke-width="24" stroke-linecap="round"/>'
            '<path d="M40 -200 L60 -110" class="nf" stroke="#e0a27c" stroke-width="24" stroke-linecap="round"/>')
    return f"""{shadow(0, 2, 90, 12)}
<rect x="-32" y="-110" width="26" height="110" rx="12" fill="#2a3448"/>
<rect x="6" y="-110" width="26" height="110" rx="12" fill="#2a3448"/>
{arms}
<rect x="-46" y="-230" width="92" height="130" rx="34" fill="{colour}"/>
<circle cx="0" cy="-272" r="40" fill="#e0a27c"/>
<path d="M-40 -282 Q-36 -322 0 -318 Q40 -320 40 -282 Q20 -300 -40 -282 z" fill="#3a2418"/>
<circle cx="-14" cy="-282" r="5" fill="#1a1a1a"/><circle cx="14" cy="-282" r="5" fill="#1a1a1a"/>
<ellipse cx="0" cy="-256" rx="9" ry="11" fill="#7a3a2a"/>
"""


def bracket(x: float, y0: float, y1: float, cls: str = "sw", width: float = 6) -> str:
    """A vertical measuring line with end ticks."""
    return (f'<line x1="{x}" y1="{y0}" x2="{x}" y2="{y1}" class="{cls}" stroke-width="{width}" stroke-dasharray="14 10"/>'
            f'<line x1="{x - 22}" y1="{y0}" x2="{x + 22}" y2="{y0}" class="{cls}" stroke-width="{width}" stroke-linecap="round"/>'
            f'<line x1="{x - 22}" y1="{y1}" x2="{x + 22}" y2="{y1}" class="{cls}" stroke-width="{width}" stroke-linecap="round"/>')


def ground(y: float = 940) -> str:
    return f'<rect x="0" y="{y}" width="1000" height="{1000 - y}" fill="url(#grass)"/>'


def clouds() -> str:
    def cloud(x, y, s, dur, dx):
        return (f'<g opacity="0.16"><animateTransform attributeName="transform" type="translate" values="0 0;{dx} 0;0 0" dur="{dur}s" repeatCount="indefinite"/>'
                f'<g transform="translate({x} {y}) scale({s})"><ellipse cx="0" cy="0" rx="110" ry="40" fill="#fff"/>'
                f'<ellipse cx="-40" cy="-28" rx="60" ry="44" fill="#fff"/><ellipse cx="40" cy="-34" rx="70" ry="52" fill="#fff"/></g></g>')
    return cloud(150, 330, 1.0, 14, 60) + cloud(850, 560, 0.8, 12, -50)


def tether(x: float, y0: float, y1: float, anim: str = "") -> str:
    return f'<line x1="{x}" y1="{y0}" x2="{x}" y2="{y1}" stroke="#e9edf3" stroke-width="5">{anim}</line>'


CHECK = f'<circle r="48" fill="{GREEN}"/><path d="M-20 0 l14 16 l28 -32" fill="none" stroke="#fff" stroke-width="11" stroke-linecap="round" stroke-linejoin="round"/>'


# 1. Hook: Amazon's new delivery drones never land. They hover about three hundred feet up. --------------
def hook_body(uid: str) -> str:
    sway = '<animateTransform attributeName="transform" type="translate" values="0 0;0 18;0 0" dur="3s" repeatCount="indefinite"/>'
    return f"""{clouds()}
<text x="500" y="112" font-size="92" text-anchor="middle" class="display fw">AMAZON DRONES</text>
<text x="500" y="214" font-size="100" text-anchor="middle" class="display fa">NEVER LAND</text>
{ground(950)}
{place(230, 955, 0.58, house())}
{place(640, 952, 0.42, table(uid))}
<line x1="560" y1="430" x2="560" y2="640" stroke="#e9edf3" stroke-width="5">
  <animate attributeName="y2" values="640;658;640" dur="3s" repeatCount="indefinite"/></line>
<g>{sway}{place(560, 700, 0.6, droid(uid))}</g>
{bob(place(560, 410, 0.85, zip_drone()), 8, 3)}
{bracket(945, 430, 945, "sa", 6)}
<text x="915" y="705" font-size="54" text-anchor="end" class="display fa">300 FT</text>
"""


scene("hook", hook_body("h"))

# 2. So how does your order get down? ----------------------------------------------------------------
scene("question", f"""{clouds()}
{ground(950)}
{place(320, 955, 1.0, house())}
{bob(place(770, 175, 0.36, zip_drone()), 6, 3)}
<line x1="770" y1="200" x2="770" y2="940" class="sw" stroke-width="5" stroke-dasharray="10 16" opacity="0.45"/>
{bob(place(770, 560, 1.1, box()), 14, 2.4)}
{pop(770, 400, '<circle r="62" class="fa"/><text y="40" font-size="110" font-weight="700" text-anchor="middle" style="fill:#0a0a0a">?</text>', 0.6)}
""")

# 3. A little robot rides down a rope with it. -----------------------------------------------------------
scene("answer", f"""
{bob(place(500, 105, 0.4, zip_drone()), 5, 3)}
<line x1="500" y1="122" x2="500" y2="243" stroke="#e9edf3" stroke-width="6">
  <animate attributeName="y2" from="243" to="483" dur="2.6s" fill="freeze" calcMode="spline" keySplines="0.3 0 0.4 1" keyTimes="0;1"/></line>
<g><animateTransform attributeName="transform" type="translate" from="0 0" to="0 240" dur="2.6s" fill="freeze" calcMode="spline" keySplines="0.3 0 0.4 1" keyTimes="0;1"/>
  {place(500, 400, 1.6, droid("a"))}</g>
{appear('<text x="500" y="930" font-size="96" text-anchor="middle" class="display fa">THE DROID</text>', 0.5)}
""")

# 4. Amazon signed Zipline for its thirty-minute orders. --------------------------------------------------
store = f"""{shadow(0, 4, 250, 18)}
<rect x="-230" y="-290" width="460" height="290" rx="8" fill="url(#store)"/>
<rect x="-230" y="-300" width="460" height="22" rx="6" fill="#5a6273"/>
<rect x="-190" y="-260" width="380" height="66" rx="10" fill="#14181f"/>
<text x="0" y="-213" font-size="44" font-weight="700" text-anchor="middle" class="fa">AMAZON NOW</text>
<rect x="-180" y="-160" width="160" height="160" fill="#4a5160"/>
{''.join(f'<line x1="-180" y1="{-150 + k * 20}" x2="-20" y2="{-150 + k * 20}" stroke="#6d7586" stroke-width="5"/>' for k in range(8))}
<rect x="40" y="-160" width="140" height="100" rx="6" fill="url(#glass)" stroke="#fff" stroke-width="6"/>
<rect x="-60" y="-330" width="120" height="30" rx="6" fill="#3a4150"/>
<circle cx="0" cy="-330" r="0"/>"""
hand = ('<g transform="translate(0 0)"><line x1="0" y1="0" x2="0" y2="-110" stroke="#16161c" stroke-width="12" stroke-linecap="round">'
        '<animateTransform attributeName="transform" type="rotate" from="0" to="360" dur="3s" repeatCount="indefinite"/></line></g>')
ticks = "".join(f'<line x1="0" y1="-128" x2="0" y2="-112" stroke="#16161c" stroke-width="7" transform="rotate({k * 30})"/>' for k in range(12))
clock = (f'{shadow(0, 175, 140, 16)}<circle r="150" fill="#3a4150"/><circle r="136" fill="url(#paper)"/>{ticks}'
         f'<path d="M0 0 L0 -136 A136 136 0 0 1 0 136 z" class="fa" opacity="0.35"/>'
         f'<text y="70" font-size="54" font-weight="700" text-anchor="middle" style="fill:#16161c">30 MIN</text>{hand}<circle r="12" fill="#16161c"/>')
scene("deal", f"""
<text x="500" y="112" font-size="84" text-anchor="middle" class="display fw">AMAZON + ZIPLINE</text>
{ground(950)}
{place(300, 955, 1.0, store)}
<g><animateTransform attributeName="transform" type="translate" values="0 0;90 -250" dur="2.8s" fill="freeze" calcMode="spline" keySplines="0.4 0 0.3 1" keyTimes="0;1"/>
  {place(300, 560, 0.42, zip_drone())}</g>
{pop(760, 640, clock, 0.6)}
""")

# 5. Amazon's own drone drops boxes from thirteen feet. Zipline's never comes down. -------------------------
fall = ('<g><animateTransform attributeName="transform" type="translate" values="0 0;0 0;0 128;0 112;0 128" '
        'keyTimes="0;0.3;0.7;0.85;1" dur="1.6s" fill="freeze"/>' + place(250, 790, 0.75, box()) + '</g>')
scene("compare", f"""
<line x1="500" y1="250" x2="500" y2="950" class="sw" stroke-width="4" stroke-dasharray="10 14" opacity="0.4"/>
<text x="250" y="150" font-size="60" text-anchor="middle" class="display fa2">AMAZON: 13 FT</text>
<text x="750" y="150" font-size="60" text-anchor="middle" class="display fa">ZIPLINE: 300 FT</text>
{ground(950)}
{fall}
{bob(place(250, 720, 0.6, mk30()), 6, 1.6)}
{bracket(60, 720, 945, "sa2", 6)}
<line x1="750" y1="350" x2="750" y2="760" stroke="#e9edf3" stroke-width="4">
  <animate attributeName="y2" values="760;774;760" dur="3s" repeatCount="indefinite"/></line>
<g><animateTransform attributeName="transform" type="translate" values="0 0;0 14;0 0" dur="3s" repeatCount="indefinite"/>{place(750, 812, 0.5, droid("c"))}</g>
{bob(place(760, 320, 0.42, zip_drone()), 6, 3)}
{bracket(955, 340, 945, "sa", 6)}
""")

# 6. The droid isn't dangling. It steers itself with fans. ------------------------------------------------
wind = "".join(
    f'<path d="M{x0} {y} H{x1}" class="nf sw" stroke-width="8" stroke-linecap="round" stroke-dasharray="40 50" opacity="0.5">'
    f'<animate attributeName="stroke-dashoffset" from="0" to="{-90 if x1 < x0 else 90}" dur="0.4s" repeatCount="indefinite"/></path>'
    for x0, x1, y in ((170, 40, 470), (170, 60, 530), (830, 960, 470), (830, 940, 530)))
scene("fans", f"""
{wind}
<g><animateTransform attributeName="transform" type="translate" values="0 0;46 0;-46 0;0 0" dur="2.6s" repeatCount="indefinite"/>
  <line x1="500" y1="-10" x2="500" y2="250" stroke="#e9edf3" stroke-width="8"/>
  <g transform="translate(500 490)"><g><animateTransform attributeName="transform" type="rotate" values="0;-6;6;0" dur="2.6s" repeatCount="indefinite"/>
    <g transform="scale(2.4)">{droid("f")}</g></g></g>
</g>
{appear('<text x="500" y="900" font-size="92" text-anchor="middle" class="display fa">STEERS ITSELF</text>', 0.6)}
""")

# 7. It can hit a spot as small as a patio table. ---------------------------------------------------------
scene("table", f"""
{ground(890)}
<text x="500" y="975" font-size="76" text-anchor="middle" class="display fw">PATIO TABLE</text>
{place(150, 900, 0.9, chair())}
{place(850, 900, 0.9, chair(True))}
{place(500, 905, 1.6, table("t"))}
<line x1="500" y1="0" x2="500" y2="215" stroke="#e9edf3" stroke-width="5">
  <animate attributeName="y2" from="215" to="485" dur="2.6s" fill="freeze" calcMode="spline" keySplines="0.3 0 0.4 1" keyTimes="0;1"/></line>
<g><animateTransform attributeName="transform" type="translate" from="0 0" to="0 270" dur="2.6s" fill="freeze" calcMode="spline" keySplines="0.3 0 0.4 1" keyTimes="0;1"/>
  {place(500, 300, 0.9, droid("t"))}</g>
""")

# 8. It sets your package down, then zips back up. --------------------------------------------------------
lift = '<animateTransform attributeName="transform" type="translate" from="0 0" to="0 -760" begin="1.7s" dur="0.9s" fill="freeze" calcMode="spline" keySplines="0.5 0 0.8 0.6" keyTimes="0;1"/>'
scene("drop", f"""
{place(500, 1080, 2.3, table("d", target=False))}
<line x1="420" y1="0" x2="420" y2="430" stroke="#e9edf3" stroke-width="7">
  <animate attributeName="y2" from="430" to="-330" begin="1.7s" dur="0.9s" fill="freeze" calcMode="spline" keySplines="0.5 0 0.8 0.6" keyTimes="0;1"/></line>
<g><animateTransform attributeName="transform" type="translate" from="-90 -10" to="60 0" begin="0.5s" dur="0.8s" fill="freeze"/>
  {place(600, 650, 1.25, box())}</g>
<g>{lift}{place(420, 560, 1.35, droid("d", with_box=False))}</g>
{pop(820, 420, CHECK, 2.3)}
""")

# 9. Zipline says it did a million deliveries around Dallas this year. ------------------------------------
def skyline() -> str:
    blds = [(40, 230), (120, 330), (210, 260), (300, 420), (400, 300), (480, 380), (580, 250), (880, 290)]
    out = []
    for x, h in blds:
        out.append(f'<rect x="{x}" y="{950 - h}" width="86" height="{h}" fill="url(#tower)"/>')
        out.append("".join(
            f'<rect x="{x + 14 + c * 24}" y="{950 - h + 20 + r * 34}" width="12" height="16" fill="#ffd77a" opacity="{0.35 + ((x + r * 7 + c * 3) % 5) * 0.12:.2f}"/>'
            for r in range(int((h - 40) / 34)) for c in range(3)))
    reunion = ('<rect x="752" y="610" width="30" height="340" fill="#2a3448"/>'
               '<circle cx="767" cy="590" r="62" fill="#2a3448"/>'
               + "".join(f'<circle cx="{767 + dx}" cy="{590 + dy}" r="6" fill="#ffd77a">'
                         f'<animate attributeName="opacity" values="1;0.2;1" dur="1.4s" begin="{(i % 5) * 0.25:.2f}s" repeatCount="indefinite"/></circle>'
                         for i, (dx, dy) in enumerate([(-40, -20), (-20, -40), (0, -48), (20, -40), (40, -20), (-48, 4), (-24, -8), (0, -12), (24, -8), (48, 4), (-36, 30), (0, 26), (36, 30)])))
    return "".join(out) + reunion


fleet = "".join(
    f'<g><animateMotion path="M{x0} {y} H{x1}" dur="{d}s" begin="{b}s" repeatCount="indefinite"/>'
    f'<g transform="scale({s * (1 if x1 > x0 else -1)} {s})">{zip_drone()}</g></g>'
    for x0, x1, y, d, b, s in ((-120, 1120, 300, 6, 0, 0.16), (1120, -120, 400, 7, -2, 0.13),
                               (-120, 1120, 490, 5.5, -3, 0.12), (1120, -120, 250, 8, -5, 0.11), (-120, 1120, 560, 6.5, -1.5, 0.1)))
scene("million", f"""
{skyline()}
<rect x="0" y="946" width="1000" height="54" fill="#141b2a"/>
{fleet}
{badge(500, 130, "1,000,000+", 0.4)}
{appear('<text x="500" y="230" font-size="52" text-anchor="middle" class="fw">deliveries around Dallas in 2026</text>', 0.8)}
""")

# 10. So your next order may come down a rope. -------------------------------------------------------------
porch = f"""
<rect x="0" y="380" width="420" height="570" fill="url(#wall)"/>
<rect x="150" y="560" width="170" height="390" rx="8" fill="#6b3f22"/>
<circle cx="292" cy="760" r="10" fill="#e8b84a"/>
<rect x="30" y="480" width="90" height="150" rx="6" fill="url(#glass)" stroke="#fff" stroke-width="6"/>
<rect x="0" y="360" width="440" height="28" fill="#5e2219"/>
<rect x="100" y="930" width="300" height="20" fill="#9a8f80"/>"""
scene("payoff", f"""
<text x="40" y="112" font-size="96" text-anchor="start" class="display fa">DOWN A ROPE</text>
{porch}
{ground(950)}
<line x1="790" y1="0" x2="790" y2="200" stroke="#e9edf3" stroke-width="5">
  <animate attributeName="y2" from="200" to="440" dur="2.4s" fill="freeze" calcMode="spline" keySplines="0.3 0 0.4 1" keyTimes="0;1"/></line>
<g><animateTransform attributeName="transform" type="translate" from="0 0" to="0 240" dur="2.4s" fill="freeze" calcMode="spline" keySplines="0.3 0 0.4 1" keyTimes="0;1"/>
  {place(790, 280, 0.8, droid("p"))}</g>
{place(790, 950, 1.0, person("#3a76f0"))}
""")

# 11. Loop: Send this to the friend who'd try to catch it, because ... (same picture as the hook) -------------
scene("loop", hook_body("l"))
