"""Illustrations for the 'mars-odyssey-no-fuel-gauge' video. Run:  python tools/art_mars_odyssey_no_fuel_gauge.py

Objects (the Odyssey orbiter, Mars, Earth, the Sun, a reaction wheel, the hydrazine tank, a pressure
dial, a ground dish, a rover, an engineer) are drawn once in their own coordinates and placed with
translate+scale, so every scene reuses them.
"""
import math
import random

from artlib import appear, badge, bob, draw, fade, label, pop, save, shadow, waves

SLUG = "mars-odyssey-no-fuel-gauge"
GREEN = "#3ddc84"
RED = "#ff4d4d"
ICE = "#bfe8ff"

GRAD = """<defs>
<linearGradient id="odyFoil" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#ffe08a"/><stop offset="0.5" stop-color="#d79d2c"/><stop offset="1" stop-color="#8f5f12"/></linearGradient>
<linearGradient id="odyPanel" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#3550a8"/><stop offset="1" stop-color="#0b1440"/></linearGradient>
<radialGradient id="odyMars" cx="0.38" cy="0.32" r="0.8"><stop offset="0" stop-color="#f08a4b"/><stop offset="0.55" stop-color="#c1440e"/><stop offset="1" stop-color="#5a1a06"/></radialGradient>
<linearGradient id="odyGround" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#d9642a"/><stop offset="1" stop-color="#7a2a0c"/></linearGradient>
<radialGradient id="odyEarth" cx="0.38" cy="0.35" r="0.75"><stop offset="0" stop-color="#5ab0ff"/><stop offset="0.6" stop-color="#1a5bb0"/><stop offset="1" stop-color="#08214d"/></radialGradient>
<radialGradient id="odySun" cx="0.5" cy="0.5" r="0.5"><stop offset="0" stop-color="#fffbe0"/><stop offset="0.5" stop-color="#ffd23f"/><stop offset="1" stop-color="#ff8a00"/></radialGradient>
<radialGradient id="odyTank" cx="0.35" cy="0.3" r="0.8"><stop offset="0" stop-color="#ffffff"/><stop offset="0.45" stop-color="#c4c6d2"/><stop offset="1" stop-color="#5d5f6c"/></radialGradient>
<linearGradient id="odyShade" x1="0" y1="0" x2="1" y2="0.4"><stop offset="0.5" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity="0.6"/></linearGradient>
<linearGradient id="odyPuff" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#ffffff"/><stop offset="1" stop-color="#ffffff" stop-opacity="0"/></linearGradient>
<radialGradient id="odyFadeG" gradientUnits="userSpaceOnUse" cx="500" cy="760" r="470"><stop offset="0.5" stop-color="#fff"/><stop offset="1" stop-color="#000"/></radialGradient>
<mask id="odyFade" maskUnits="userSpaceOnUse" x="0" y="0" width="1000" height="1000"><rect x="0" y="0" width="1000" height="1000" fill="url(#odyFadeG)"/></mask>
</defs>"""


def place(x: float, y: float, s: float, inner: str, rot: float = 0) -> str:
    r = f" rotate({rot})" if rot else ""
    return f'<g transform="translate({x} {y}){r} scale({s})">{inner}</g>'


def spin(cx: float, cy: float, dur: float, inner: str, reverse: bool = False) -> str:
    to = -360 if reverse else 360
    return (f'<g><animateTransform attributeName="transform" type="rotate" from="0 {cx} {cy}" to="{to} {cx} {cy}" '
            f'dur="{dur}s" repeatCount="indefinite"/>{inner}</g>')


def stars(n: int = 40, seed: int = 3, y0: float = 20, y1: float = 980) -> str:
    rnd = random.Random(seed)
    out = []
    for i in range(n):
        x, y, r = rnd.uniform(20, 980), rnd.uniform(y0, y1), rnd.choice((2, 2.5, 3, 4))
        tw = (f'<animate attributeName="opacity" values="0.9;0.2;0.9" begin="{rnd.uniform(0, 2):.2f}s" '
              f'dur="{rnd.uniform(1.4, 2.6):.2f}s" repeatCount="indefinite"/>') if i % 3 == 0 else ""
        out.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{r}" fill="#fff" opacity="0.6">{tw}</circle>')
    return "".join(out)


# ---------------------------------------------------------------------------------------------
# Objects
# ---------------------------------------------------------------------------------------------
NOZZLES = ((-95, -85, -1, -1), (95, -85, 1, -1), (-95, 85, -1, 1), (95, 85, 1, 1))


def puff(x: float, y: float, dx: int, dy: int, begin: float, period: float = 1.2) -> str:
    """A short white thruster puff leaving a nozzle diagonally."""
    ang = math.degrees(math.atan2(dy, dx))
    return (f'<g transform="translate({x} {y}) rotate({ang:.0f})"><g opacity="0">'
            f'<animate attributeName="opacity" values="0;1;0;0" keyTimes="0;0.08;0.35;1" begin="{begin}s" dur="{period}s" repeatCount="indefinite"/>'
            f'<animateTransform attributeName="transform" type="scale" values="0.3;1.2;1.4;1.4" keyTimes="0;0.15;0.35;1" begin="{begin}s" dur="{period}s" repeatCount="indefinite"/>'
            f'<path d="M6 -12 L130 -34 Q150 0 130 34 L6 12 Z" fill="url(#odyPuff)"/>'
            f'<ellipse cx="40" cy="0" rx="40" ry="14" fill="#fff" opacity="0.9"/></g></g>')


def odyssey(lit: bool = True, puffs: tuple = (), window: str = "") -> str:
    """Mars Odyssey at (0,0) = centre of the body. Solar array to the left (x -430), high-gain dish on
    top (y -230), long instrument boom to the right (x 400), camera underneath. About 830 x 330."""
    cells = "".join(
        f'<rect x="{-430 + k * 102}" y="-75" width="96" height="150" rx="5" fill="url(#odyPanel)" stroke="#8aa0d6" stroke-width="4"/>'
        f'<path d="M{-430 + k * 102 + 32} -75 v150 M{-430 + k * 102 + 64} -75 v150 M{-430 + k * 102} -25 h96 M{-430 + k * 102} 25 h96" '
        f'stroke="#000" stroke-opacity="0.4" stroke-width="3"/>'
        f'<polygon points="{-424 + k * 102},-71 {-394 + k * 102},-71 {-414 + k * 102},71 {-426 + k * 102},71" fill="#fff" opacity="0.1"/>'
        for k in range(3))
    dim = "" if lit else '<rect x="-430" y="-75" width="300" height="150" fill="#000" opacity="0.45"/>'
    led = ""
    if lit:
        led = (f'<circle cx="-50" cy="-40" r="9" fill="{GREEN}"><animate attributeName="opacity" values="1;0.2;1" dur="0.9s" repeatCount="indefinite"/></circle>'
               f'<circle cx="-24" cy="-40" r="9" class="fa"><animate attributeName="opacity" values="0.2;1;0.2" dur="1.3s" repeatCount="indefinite"/></circle>')
    else:
        led = '<circle cx="-50" cy="-40" r="9" fill="#333"/><circle cx="-24" cy="-40" r="9" fill="#333"/>'
    nozzles = "".join(
        f'<g transform="translate({x} {y}) rotate({math.degrees(math.atan2(dy, dx)):.0f})"><path d="M-4 -7 L16 -12 L16 12 L-4 7 Z" fill="#55555f"/></g>'
        for x, y, dx, dy in NOZZLES)
    pf = "".join(puff(x, y, dx, dy, b) for (x, y, dx, dy), b in puffs)
    return f"""{pf}
<rect x="-132" y="-8" width="40" height="16" fill="#9a9aa6"/>
{cells}{dim}
<line x1="95" y1="-20" x2="350" y2="-20" stroke="#c9cbd6" stroke-width="10"/>
<line x1="95" y1="-20" x2="350" y2="-20" stroke="#fff" stroke-opacity="0.5" stroke-width="3"/>
<rect x="340" y="-48" width="60" height="56" rx="10" fill="url(#steel)"/><rect x="392" y="-44" width="8" height="48" fill="#000" opacity="0.25"/>
<line x1="30" y1="-85" x2="30" y2="-160" stroke="#c9cbd6" stroke-width="12"/>
<path d="M-50 -170 Q30 -110 110 -170 Z" fill="url(#steel)"/>
<ellipse cx="30" cy="-170" rx="80" ry="14" fill="#e8e6dc" stroke="#9a9aa6" stroke-width="3"/>
<line x1="30" y1="-170" x2="30" y2="-226" stroke="#c9cbd6" stroke-width="6"/><circle cx="30" cy="-228" r="9" fill="#9a9aa6"/>
{nozzles}
<rect x="-95" y="-85" width="190" height="170" rx="12" fill="url(#odyFoil)" stroke="#5c3d0a" stroke-width="3"/>
<path d="M-82 -50 l34 10 l26 -12 l34 14 l30 -8 l30 10 M-84 40 l30 -8 l34 12 l28 -10 l34 8 l32 -6" fill="none" stroke="#5c3d0a" stroke-opacity="0.45" stroke-width="3"/>
<rect x="-95" y="-85" width="190" height="24" rx="10" fill="url(#steel)"/>
<rect x="-90" y="-60" width="12" height="140" rx="6" fill="#fff" opacity="0.2"/>
{window}
{led}
<rect x="-34" y="85" width="68" height="34" rx="6" fill="url(#metal)"/><ellipse cx="0" cy="121" rx="22" ry="7" fill="#111"/>
<circle cx="0" cy="121" r="5" fill="#7fd8ff"/>"""


def mars(cx: float, cy: float, r: float, uid: str) -> str:
    """Mars: a rusty sphere with drifting craters, a polar ice cap and a soft atmosphere rim."""
    rnd = random.Random(uid)
    craters = "".join(
        f'<circle cx="{rnd.uniform(-1.6, 1.0) * r:.0f}" cy="{rnd.uniform(-0.8, 0.85) * r:.0f}" r="{rnd.uniform(0.04, 0.12) * r:.0f}" '
        f'fill="#5a1a06" opacity="{rnd.uniform(0.25, 0.5):.2f}"/>' for _ in range(22))
    streaks = (f'<path d="M{-1.4 * r:.0f} {0.1 * r:.0f} q{0.5 * r:.0f} {-0.2 * r:.0f} {1.1 * r:.0f} {-0.05 * r:.0f} q{0.4 * r:.0f} {0.1 * r:.0f} {0.9 * r:.0f} {0.25 * r:.0f}" '
               f'fill="none" stroke="#4a1404" stroke-opacity="0.45" stroke-width="{0.07 * r:.0f}" stroke-linecap="round"/>')
    return f"""<g transform="translate({cx} {cy})">
<circle r="{r * 1.06:.0f}" fill="#ff8a4b" opacity="0.28" filter="url(#soft)"/>
<clipPath id="{uid}c"><circle r="{r}"/></clipPath>
<circle r="{r}" fill="url(#odyMars)"/>
<g clip-path="url(#{uid}c)"><g><animateTransform attributeName="transform" type="translate" from="0 0" to="{0.6 * r:.0f} 0" dur="14s" repeatCount="indefinite"/>{craters}{streaks}</g>
<ellipse cx="{-0.1 * r:.0f}" cy="{-0.98 * r:.0f}" rx="{0.42 * r:.0f}" ry="{0.16 * r:.0f}" fill="#fff" opacity="0.85"/></g>
<circle r="{r}" fill="url(#odyShade)"/></g>"""


def earth(cx: float, cy: float, r: float) -> str:
    return (f'<g transform="translate({cx} {cy})"><circle r="{r * 1.2:.0f}" fill="#4aa3ff" opacity="0.3" filter="url(#soft)"/>'
            f'<circle r="{r}" fill="url(#odyEarth)"/>'
            f'<path d="M{-0.6 * r:.0f} {-0.4 * r:.0f} q{0.3 * r:.0f} {-0.3 * r:.0f} {0.6 * r:.0f} {-0.1 * r:.0f} q{0.1 * r:.0f} {0.4 * r:.0f} {-0.3 * r:.0f} {0.6 * r:.0f} z '
            f'M{0.15 * r:.0f} {0.2 * r:.0f} q{0.4 * r:.0f} {-0.1 * r:.0f} {0.5 * r:.0f} {0.25 * r:.0f} q{-0.2 * r:.0f} {0.35 * r:.0f} {-0.45 * r:.0f} {0.2 * r:.0f} z" fill="#3ddc84" opacity="0.8"/>'
            f'<circle r="{r}" fill="url(#odyShade)"/></g>')


def sun(cx: float, cy: float, r: float) -> str:
    rays = "".join(
        f'<line x1="0" y1="{-r * 1.25:.0f}" x2="0" y2="{-r * 1.6:.0f}" stroke="#ffd23f" stroke-width="{r * 0.12:.0f}" stroke-linecap="round" transform="rotate({k * 30})"/>'
        for k in range(12))
    return (f'<g transform="translate({cx} {cy})"><circle r="{r * 1.5:.0f}" fill="#ffd23f" opacity="0.35" filter="url(#soft)"/>'
            f'{spin(0, 0, 12, rays)}<circle r="{r}" fill="url(#odySun)"/></g>')


def wheel(r: float = 100, dur: float = 0.6, dead: bool = False, stop_at: float | None = None) -> str:
    """A reaction wheel at (0,0): steel housing, heavy dark rotor with spokes. `stop_at` makes it
    spin down and stop at that time."""
    spokes = "".join(
        f'<line x1="0" y1="0" x2="{r * 0.78 * math.cos(a):.1f}" y2="{r * 0.78 * math.sin(a):.1f}" stroke="#c9cbd6" stroke-width="{r * 0.1:.1f}" stroke-linecap="round"/>'
        for a in (k * math.pi / 3 for k in range(6)))
    rotor = (f'<circle r="{r * 0.9:.1f}" fill="url(#metal)" stroke="#7a7a86" stroke-width="{r * 0.06:.1f}"/>{spokes}'
             f'<circle cx="{r * 0.72:.1f}" cy="0" r="{r * 0.09:.1f}" class="fa2"/>'
             f'<circle r="{r * 0.22:.1f}" fill="url(#steel)"/>')
    if dead:
        moving = rotor
    elif stop_at is not None:
        moving = (f'<g><animateTransform attributeName="transform" type="rotate" values="0;1800;2160" keyTimes="0;0.6;1" '
                  f'calcMode="spline" keySplines="0 0 1 1;0.1 0.6 0.3 1" dur="{stop_at}s" fill="freeze"/>{rotor}</g>')
    else:
        moving = spin(0, 0, dur, rotor)
    return (f'{shadow(0, r * 1.2, r * 0.9, r * 0.12, 0.5)}'
            f'<circle r="{r * 1.08:.1f}" fill="url(#steel)"/><circle r="{r * 1.08:.1f}" fill="none" stroke="#fff" stroke-opacity="0.6" stroke-width="3"/>'
            f'{moving}<path d="M{-r * 0.75:.0f} {-r * 0.6:.0f} a{r:.0f} {r:.0f} 0 0 1 {r * 0.6:.0f} {-r * 0.35:.0f}" fill="none" stroke="#fff" stroke-opacity="0.35" stroke-width="{r * 0.06:.1f}" stroke-linecap="round"/>')


def cross(begin: float, s: float = 1) -> str:
    return (f'<circle r="{60 * s}" fill="{RED}"/><path d="M{-26 * s} {-26 * s} L{26 * s} {26 * s} M{26 * s} {-26 * s} L{-26 * s} {26 * s}" '
            f'stroke="#fff" stroke-width="{13 * s}" stroke-linecap="round"/>')


def check(s: float = 1) -> str:
    return (f'<circle r="{44 * s}" fill="{GREEN}"/><path d="M{-20 * s} 0 l{13 * s} {15 * s} l{27 * s} {-30 * s}" fill="none" stroke="#fff" '
            f'stroke-width="{10 * s}" stroke-linecap="round" stroke-linejoin="round"/>')


def tank(level_drop: float | None = None) -> str:
    """The hydrazine tank at (0,0): a titanium sphere r=200 with a weld band, mounting struts and pipe."""
    return f"""{shadow(0, 250, 200, 24)}
<path d="M-150 150 L-190 250 M150 150 L190 250" stroke="#8d8d99" stroke-width="18" stroke-linecap="round"/>
<path d="M0 200 v40 h150 v30" fill="none" stroke="#c9cbd6" stroke-width="16" stroke-linejoin="round"/>
<circle r="200" fill="url(#odyTank)"/>
<ellipse cx="0" cy="0" rx="200" ry="40" fill="none" stroke="#6d6f7c" stroke-width="10"/>
<ellipse cx="0" cy="0" rx="200" ry="40" fill="none" stroke="#fff" stroke-opacity="0.35" stroke-width="3" transform="translate(0 -6)"/>
<ellipse cx="-70" cy="-110" rx="60" ry="34" fill="#fff" opacity="0.45" transform="rotate(-30 -70 -110)"/>
<rect x="-22" y="-222" width="44" height="30" rx="6" fill="url(#metal)"/>
<text x="0" y="110" font-size="50" font-weight="700" text-anchor="middle" style="fill:#2a2a33">N2H4</text>"""


def dial(cx: float, cy: float, r: float, frm: float, to: float, begin: float, dur: float, wobble: bool = False) -> str:
    """A round pressure dial; needle angle -120 (empty) .. +120 (full)."""
    ticks = "".join(
        f'<line x1="0" y1="{-r * 0.86:.0f}" x2="0" y2="{-r * (0.74 if k % 2 == 0 else 0.8):.0f}" stroke="#2a2a33" stroke-width="{r * 0.03:.1f}" '
        f'stroke-linecap="round" transform="rotate({-120 + k * 20})"/>' for k in range(13))
    a0, a1 = -120, -80
    red = (f'<path d="M{r * 0.8 * math.sin(math.radians(a0)):.1f} {-r * 0.8 * math.cos(math.radians(a0)):.1f} '
           f'A{r * 0.8:.1f} {r * 0.8:.1f} 0 0 1 {r * 0.8 * math.sin(math.radians(a1)):.1f} {-r * 0.8 * math.cos(math.radians(a1)):.1f}" '
           f'fill="none" stroke="{RED}" stroke-width="{r * 0.1:.1f}"/>')
    if wobble:
        anim = (f'<animateTransform attributeName="transform" type="rotate" values="-100;90;-40;60;-110;20;-100" '
                f'dur="2.4s" repeatCount="indefinite"/>')
    else:
        anim = (f'<animateTransform attributeName="transform" type="rotate" from="{frm}" to="{to}" begin="{begin}s" dur="{dur}s" '
                f'calcMode="spline" keyTimes="0;1" keySplines="0.6 0 0.4 1" fill="freeze"/>')
    return f"""<g transform="translate({cx} {cy})">
{shadow(0, r * 1.12, r * 0.8, r * 0.08)}
<circle r="{r * 1.1:.0f}" fill="url(#metal)" stroke="#fff" stroke-opacity="0.3" stroke-width="4"/>
<circle r="{r:.0f}" fill="url(#paper)"/>
{red}{ticks}
<g transform="rotate({frm})">{anim}
<path d="M{-r * 0.05:.1f} 0 L0 {-r * 0.78:.0f} L{r * 0.05:.1f} 0 Z" fill="{RED}"/></g>
<circle r="{r * 0.1:.0f}" fill="#2a2a33"/>
<path d="M{-r * 0.75:.0f} {-r * 0.3:.0f} A{r * 0.8:.0f} {r * 0.8:.0f} 0 0 1 {-r * 0.2:.0f} {-r * 0.78:.0f}" fill="none" stroke="#fff" stroke-opacity="0.6" stroke-width="{r * 0.05:.1f}" stroke-linecap="round"/></g>"""


def ground_dish() -> str:
    """A big deep-space antenna at (0,0) = base centre, dish tilted up-right. About 420 tall."""
    return f"""{shadow(0, 8, 180, 18)}
<path d="M-70 0 L-30 -170 L30 -170 L70 0 Z" fill="url(#steel)"/>
<path d="M-50 -60 L50 -60 M-40 -115 L40 -115" stroke="#8d8d99" stroke-width="8"/>
<rect x="-90" y="-12" width="180" height="20" rx="6" fill="#55555f"/>
<g transform="translate(0 -200) rotate(35)">
<rect x="-26" y="-10" width="52" height="40" rx="6" fill="#8d8d99"/>
<path d="M-200 -40 Q0 90 200 -40 Z" fill="url(#steel)"/>
<ellipse cx="0" cy="-40" rx="200" ry="34" fill="#e8e6dc" stroke="#9a9aa6" stroke-width="4"/>
<path d="M-150 -40 L0 -170 L150 -40" fill="none" stroke="#c9cbd6" stroke-width="6"/><circle cx="0" cy="-172" r="12" fill="#9a9aa6"/></g>"""


def rover() -> str:
    """A six-wheeled rover at (0,0) = ground under its middle. About 300 wide."""
    wheels = "".join(f'<circle cx="{x}" cy="-28" r="28" fill="#2a2a33" stroke="#8d8d99" stroke-width="6"/>' for x in (-110, 0, 110))
    return f"""{shadow(0, 2, 170, 14)}
<path d="M-110 -28 L-55 -80 L0 -28 M55 -80 L110 -28" stroke="#9a9aa6" stroke-width="10" fill="none"/>
{wheels}
<rect x="-120" y="-130" width="240" height="60" rx="10" fill="url(#steel)"/>
<rect x="-120" y="-90" width="240" height="20" rx="6" fill="#000" opacity="0.15"/>
<line x1="70" y1="-130" x2="70" y2="-220" stroke="#c9cbd6" stroke-width="10"/>
<rect x="44" y="-252" width="64" height="36" rx="8" fill="url(#metal)"/><circle cx="92" cy="-234" r="8" fill="#7fd8ff"/>
<line x1="-60" y1="-130" x2="-60" y2="-180" stroke="#c9cbd6" stroke-width="6"/><circle cx="-60" cy="-184" r="9" class="fa"/>"""


def person() -> str:
    """An engineer standing at (0,0) = feet centre, looking right, about 520 tall."""
    return f"""{shadow(0, 8, 120, 16)}
<rect x="-52" y="-230" width="42" height="236" rx="20" fill="#2b3550"/>
<rect x="10" y="-230" width="42" height="236" rx="20" fill="#2b3550"/>
<path d="M-82 -230 q0 -150 82 -158 q82 8 82 158 z" fill="#e9e9ef"/>
<path d="M-6 -386 l6 40 l6 -40 z" fill="#3a4a70"/>
<path d="M60 -350 q70 20 110 70" fill="none" stroke="#f2c6a0" stroke-width="30" stroke-linecap="round"/>
<path d="M-60 -350 q-40 60 -40 130" fill="none" stroke="#f2c6a0" stroke-width="30" stroke-linecap="round"/>
<rect x="-16" y="-410" width="32" height="34" rx="10" fill="#e8b48c"/>
<circle cx="0" cy="-458" r="64" fill="#f2c6a0"/>
<path d="M-64 -470 q4 -66 70 -64 q56 2 62 56 q-38 -26 -132 8 z" fill="#2a1d18"/>
<circle cx="34" cy="-458" r="8" fill="#1a1a1a"/>
<path d="M30 -424 q14 6 24 -2" fill="none" stroke="#7a3f30" stroke-width="5" stroke-linecap="round"/>"""


def arc_arrow(cx: float, cy: float, r: float, a0: float, a1: float, cls: str, width: float, begin: float) -> str:
    """A curved arrow around (cx, cy) from angle a0 to a1 (degrees, 0 = up, clockwise positive)."""
    p = lambda a: (cx + r * math.sin(math.radians(a)), cy - r * math.cos(math.radians(a)))
    (x0, y0), (x1, y1) = p(a0), p(a1)
    sweep = 1 if a1 > a0 else 0
    large = 1 if abs(a1 - a0) > 180 else 0
    d = f"M{x0:.0f} {y0:.0f} A{r} {r} 0 {large} {sweep} {x1:.0f} {y1:.0f}"
    # arrow head tangent at the end
    t = math.radians(a1)
    dirx, diry = (math.cos(t), math.sin(t)) if sweep else (-math.cos(t), -math.sin(t))
    hx, hy = x1 + dirx * width * 2.2, y1 + diry * width * 2.2
    nx, ny = -diry, dirx
    head = (f'<polygon points="{hx:.0f},{hy:.0f} {x1 + nx * width * 1.6:.0f},{y1 + ny * width * 1.6:.0f} '
            f'{x1 - nx * width * 1.6:.0f},{y1 - ny * width * 1.6:.0f}" class="{cls.replace("s", "f", 1)}" opacity="0">{fade(begin + 0.5, 0.15)}</polygon>')
    return draw(d, begin, 0.6, f"nf {cls}", width) + head


# ---------------------------------------------------------------------------------------------
# Scenes
# ---------------------------------------------------------------------------------------------

# 1. NASA just shut down Mars Odyssey after 25 years circling Mars. It ran out of fuel. ------------
ORX, ORY = 330, 95
orbit_path = f"M{500 + ORX} 500 A{ORX} {ORY} 0 0 1 {500 - ORX} 500 A{ORX} {ORY} 0 0 1 {500 + ORX} 500"
save(SLUG, "shutdown", f"""{GRAD}
{stars(46, 1)}
<path d="M{500 - ORX} 500 A{ORX} {ORY} 0 0 0 {500 + ORX} 500" class="nf sw" stroke-width="4" stroke-dasharray="14 14" opacity="0.35"/>
{mars(500, 500, 230, "s1m")}
<path d="M{500 + ORX} 500 A{ORX} {ORY} 0 0 1 {500 - ORX} 500" class="nf sw" stroke-width="4" stroke-dasharray="14 14" opacity="0.5"/>
<g><animateMotion path="{orbit_path}" begin="-0.6s" dur="12s" repeatCount="indefinite"/>
<animate attributeName="opacity" values="1;1;0;0;1;1" keyTimes="0;0.6;0.62;0.88;0.9;1" begin="-0.6s" dur="12s" repeatCount="indefinite"/>
{place(0, 0, 0.3, odyssey(puffs=(((95, 85, 1, 1), 0.2),)))}</g>
{badge(500, 880, "25 YEARS AT MARS", 1.0)}
""")

# 2. So why does a spacecraft that just coasts around Mars need fuel at all? ---------------------
save(SLUG, "question", f"""{GRAD}
{stars(36, 2, 20, 700)}
<g mask="url(#odyFade)"><circle cx="500" cy="2050" r="1300" fill="#ff8a4b" opacity="0.3" filter="url(#soft)"/>
<circle cx="500" cy="2050" r="1270" fill="url(#odyMars)"/>
<ellipse cx="300" cy="830" rx="90" ry="18" fill="#5a1a06" opacity="0.4"/><ellipse cx="720" cy="860" rx="60" ry="12" fill="#5a1a06" opacity="0.4"/>
<ellipse cx="520" cy="930" rx="120" ry="22" fill="#5a1a06" opacity="0.35"/></g>
<g><animateTransform attributeName="transform" type="translate" values="-40 0;40 0" dur="5s" fill="freeze"/>
{bob(place(470, 420, 0.78, odyssey()), 10, 3.4)}</g>
{pop(820, 170, '<circle r="88" class="fa"/><text y="50" font-size="150" font-weight="700" text-anchor="middle" style="fill:#0a0a0a">?</text>', 1.0)}
""")

# 3. Because staying in orbit is free, but turning to point the right way is not. -----------------
small_orbit = f"M460 430 A200 66 0 0 1 60 430 A200 66 0 0 1 460 430"
save(SLUG, "free", f"""{GRAD}
{stars(30, 3)}
<line x1="500" y1="120" x2="500" y2="720" stroke="#fff" stroke-opacity="0.15" stroke-width="4" stroke-dasharray="12 12"/>
<path d="M60 430 A200 66 0 0 0 460 430" class="nf sw" stroke-width="4" stroke-dasharray="12 12" opacity="0.35"/>
{mars(260, 430, 130, "s3m")}
<path d="M460 430 A200 66 0 0 1 60 430" class="nf sw" stroke-width="4" stroke-dasharray="12 12" opacity="0.5"/>
<g><animateMotion path="{small_orbit}" dur="4s" repeatCount="indefinite"/>
<animate attributeName="opacity" values="1;1;0;0;1;1" keyTimes="0;0.66;0.68;0.82;0.84;1" dur="4s" repeatCount="indefinite"/>
{place(0, 0, 0.1, odyssey())}</g>
<g transform="translate(750 430)"><g>
<animateTransform attributeName="transform" type="rotate" values="0;-28;-28;20;20;0" keyTimes="0;0.2;0.45;0.65;0.9;1" dur="4s" repeatCount="indefinite"/>
{place(0, 0, 0.33, odyssey(puffs=(((95, -85, 1, -1), 0.0), ((-95, 85, -1, 1), 0.0))))}</g></g>
{arc_arrow(750, 430, 190, -50, 50, "sa2", 10, 0.6)}
{appear(label(260, 780, "Orbiting: free", 48, "fa"), 0.4)}
{appear(label(750, 780, "Turning: fuel", 48, "fa2"), 1.2)}
""")

# 4. It has to aim its dish at Earth, its solar panels at the Sun, and its camera at Mars. --------
OX, OY, OS = 520, 470, 0.62
dish = (OX + 30 * OS, OY - 175 * OS)
panel_c = (OX - 280 * OS, OY)
cam = (OX, OY + 122 * OS)
beam = lambda a, b, cls, t: (f'<line x1="{a[0]:.0f}" y1="{a[1]:.0f}" x2="{b[0]:.0f}" y2="{b[1]:.0f}" class="{cls}" stroke-width="7" '
                             f'stroke-dasharray="18 14" opacity="0">{fade(t, 0.3)}'
                             f'<animate attributeName="stroke-dashoffset" from="0" to="-64" dur="0.6s" repeatCount="indefinite"/></line>')
save(SLUG, "aim", f"""{GRAD}
{stars(30, 4, 20, 600)}
<g mask="url(#odyFade)"><circle cx="500" cy="2100" r="1300" fill="url(#odyMars)"/>
<ellipse cx="230" cy="880" rx="80" ry="14" fill="#5a1a06" opacity="0.4"/><ellipse cx="760" cy="910" rx="110" ry="18" fill="#5a1a06" opacity="0.4"/></g>
<path d="M{cam[0] - 18} {cam[1] + 4} L{cam[0] - 150} 840 L{cam[0] + 150} 840 L{cam[0] + 18} {cam[1] + 4} Z" fill="#7fd8ff" opacity="0">
<animate attributeName="opacity" values="0;0.35;0.15;0.35" keyTimes="0;0.2;0.6;1" begin="1.4s" dur="1.6s" fill="freeze"/></path>
{sun(140, 170, 70)}
{earth(870, 150, 58)}
{''.join(beam((140 + 40 * k, 220 + 20 * k), (panel_c[0] - 40 + 40 * k, panel_c[1] - 40 + 20 * k), "sa2", 0.9) for k in range(3))}
{beam(dish, (840, 180), "sa", 0.3)}
{place(OX, OY, OS, odyssey())}
{appear(label(140, 310, "Sun", 44, "fa2"), 0.9)}
{appear(label(870, 270, "Earth", 44, "fa"), 0.3)}
""")

# 5. To turn without fuel, it spins heavy wheels inside itself. ----------------------------------
wheels4 = "".join(place(x, y, 1, wheel(95, d)) for x, y, d in ((360, 310, 0.5), (640, 310, 0.6), (360, 590, 0.55), (640, 590, 0.45)))
save(SLUG, "wheels", f"""{GRAD}
{shadow(500, 800, 360, 26)}
<rect x="60" y="390" width="120" height="120" fill="url(#odyPanel)" stroke="#8aa0d6" stroke-width="4"/>
<rect x="180" y="440" width="30" height="20" fill="#9a9aa6"/>
<line x1="560" y1="160" x2="560" y2="90" stroke="#c9cbd6" stroke-width="14"/>
<path d="M440 90 Q560 150 680 90 Z" fill="url(#steel)"/><ellipse cx="560" cy="90" rx="120" ry="18" fill="#e8e6dc" stroke="#9a9aa6" stroke-width="3"/>
<rect x="200" y="150" width="600" height="610" rx="24" fill="url(#odyFoil)" stroke="#5c3d0a" stroke-width="4"/>
<rect x="200" y="150" width="600" height="44" rx="20" fill="url(#steel)"/>
<rect x="232" y="196" width="536" height="536" rx="18" fill="#0d0d12"/>
<rect x="232" y="196" width="536" height="536" rx="18" fill="none" stroke="#000" stroke-width="8" opacity="0.6"/>
<path d="M232 220 l40 -24 h40 l-30 30 l28 20 l-36 30 l22 40 z" fill="url(#odyFoil)" opacity="0.9"/>
<path d="M768 700 l-30 32 h-50 l34 -26 l-24 -26 z" fill="url(#odyFoil)" opacity="0.9"/>
<g opacity="0">{fade(0.3, 0.4)}{wheels4}</g>
{appear(label(500, 880, "Reaction wheels", 52, "fa"), 1.0)}
""")

# 6. Spin a wheel one way, and the whole spacecraft slowly turns the other way. -----------------
big_wheel_window = (f'<rect x="-80" y="-58" width="160" height="136" rx="10" fill="#0d0d12"/>'
                    f'{place(0, 10, 0.6, wheel(100, 0.35))}')
save(SLUG, "spin", f"""{GRAD}
{stars(36, 6, 20, 820)}
<g transform="translate(500 440)"><g>
<animateTransform attributeName="transform" type="rotate" from="0" to="-50" begin="0.4s" dur="4.5s" fill="freeze"/>
{place(0, 0, 0.78, odyssey(window=big_wheel_window))}</g></g>
{arc_arrow(500, 448, 85, -150, 140, "sa2", 9, 0.2)}
{arc_arrow(500, 440, 360, 60, -60, "sa", 13, 0.8)}
{appear(label(500, 900, "Wheel one way, craft the other", 50), 1.2)}
""")

# 7. It needs three wheels, one for each direction. And it launched with four. -------------------
axes = [((500, 430), (500, 170), "sa"), ((500, 430), (760, 590), "sa"), ((500, 430), (240, 590), "sa")]
axis_lines = "".join(draw(f"M{a[0]} {a[1]} L{b[0]} {b[1]}", 0.2 + i * 0.2, 0.4, "nf sw", 6, 'stroke-dasharray="1" opacity="0.5"')
                     for i, (a, b, _) in enumerate(axes))
w_top = f'<g transform="scale(1 0.38)">{wheel(90, 0.5)}</g>'
w_right = f'<g transform="rotate(-58) scale(0.38 1)">{wheel(90, 0.55)}</g>'
w_left = f'<g transform="rotate(58) scale(0.38 1)">{wheel(90, 0.45)}</g>'
save(SLUG, "three", f"""{GRAD}
<rect x="400" y="340" width="200" height="180" rx="16" fill="url(#odyFoil)" stroke="#5c3d0a" stroke-width="4" opacity="0.9"/>
<rect x="400" y="340" width="200" height="30" rx="14" fill="url(#steel)"/>
{axis_lines}
{pop(500, 170, w_top, 0.3)}
{pop(760, 590, w_right, 0.5)}
{pop(240, 590, w_left, 0.7)}
<g opacity="0">{fade(1.5, 0.4, 0.55)}<g transform="translate(500 700) scale(0.62)">{wheel(90, 0, dead=True)}</g></g>
{appear(label(500, 828, "Spare", 40, "fw"), 1.7)}
{badge(500, 915, "3 NEEDED, 4 ON BOARD", 2.0)}
""")

# 8. One wheel failed years ago. Then last month, a second one stopped. ---------------------------
save(SLUG, "failed", f"""{GRAD}
{place(290, 270, 1, wheel(120, 0, dead=True))}
{place(710, 270, 1, wheel(120, 0, stop_at=2.0))}
{place(290, 640, 1, wheel(120, 0.5))}
{place(710, 640, 1, wheel(120, 0.6))}
<rect x="160" y="140" width="260" height="260" rx="130" fill="#000" opacity="0.35"/>
{pop(390, 160, cross(0), 0.4)}
<circle cx="710" cy="270" r="130" fill="#000" opacity="0">{fade(2.0, 0.3, 0.35)}</circle>
{pop(810, 160, cross(0), 2.0)}
{pop(390, 530, check(), 0.8)}
{pop(810, 530, check(), 1.0)}
{badge(500, 900, "ONLY 2 LEFT", 2.4)}
""")

# 9. With only two wheels, it had to steer with tiny thruster puffs, burning hydrazine fuel. ------
save(SLUG, "thrusters", f"""{GRAD}
{stars(36, 9, 20, 800)}
<g transform="translate(520 470)"><g>
<animateTransform attributeName="transform" type="rotate" values="0;-8;0;8;0" dur="2.4s" repeatCount="indefinite"/>
{place(0, 0, 0.82, odyssey(puffs=(((95, -85, 1, -1), 0.2), ((-95, 85, -1, 1), 0.2), ((-95, -85, -1, -1), 0.8), ((95, 85, 1, 1), 0.8))))}
</g></g>
{appear(label(500, 880, "Every turn burns hydrazine", 52, "fa2"), 1.0)}
""")

# 10. But here's the part most people miss. Odyssey has no fuel gauge. ---------------------------
save(SLUG, "nogauge", f"""{GRAD}
{place(360, 430, 1, tank())}
<path d="M560 430 h90" stroke="#c9cbd6" stroke-width="16" stroke-dasharray="20 14"/>
{dial(760, 430, 150, -100, -100, 0, 0.1, wobble=True)}
<text x="760" y="530" font-size="80" font-weight="700" text-anchor="middle" style="fill:#2a2a33">?</text>
{pop(870, 280, cross(0, 0.9), 1.2)}
{badge(500, 890, "NO FUEL GAUGE", 1.6)}
""")

# 11. Engineers had to work out how much was left from clues instead. ----------------------------
chart_line = "M480 470 L540 440 L600 455 L660 410 L720 430 L780 380 L840 395 L880 360"
pressure_line = "M480 300 L560 302 L640 305 L720 308 L800 311 L880 316"
save(SLUG, "clues", f"""{GRAD}
{shadow(670, 760, 330, 22)}
<rect x="640" y="620" width="60" height="120" fill="url(#metal)"/><rect x="560" y="730" width="220" height="24" rx="10" fill="url(#metal)"/>
<rect x="420" y="170" width="500" height="460" rx="24" fill="url(#metal)" stroke="#fff" stroke-opacity="0.3" stroke-width="4"/>
<rect x="444" y="194" width="452" height="412" rx="14" fill="url(#screen)"/>
<text x="470" y="250" font-size="40" class="fa">Tank pressure</text>
<path d="M470 520 H890 M470 520 V270" stroke="#fff" stroke-opacity="0.25" stroke-width="3"/>
{draw(pressure_line, 0.3, 1.0, "nf sa", 8)}
{draw(chart_line, 0.9, 1.2, "nf sa2", 8)}
<text x="470" y="580" font-size="40" class="fa2">Thruster firings</text>
{''.join(f'<circle cx="{x}" cy="{y}" r="9" class="fa2" opacity="0">{fade(1.0 + i * 0.15, 0.1)}</circle>' for i, (x, y) in enumerate(((540, 440), (660, 410), (780, 380), (880, 360))))}
{place(230, 880, 1.0, person())}
""")

# 12. On December sixth, the tank pressure suddenly dropped. Maybe a day or two of fuel left. -----
save(SLUG, "pressure", f"""{GRAD}
<circle cx="500" cy="420" r="380" fill="{RED}" opacity="0">
<animate attributeName="opacity" values="0;0.25;0.08;0.25" begin="1.6s" dur="1.2s" repeatCount="indefinite"/></circle>
{dial(500, 420, 300, 40, -112, 0.5, 1.4)}
<text x="500" y="610" font-size="92" text-anchor="middle" class="display" style="fill:#2a2a33">DEC 6</text>
{badge(500, 905, "A DAY OR TWO LEFT", 2.0)}
""")

# 13. So on December seventh, NASA sent its final command. ---------------------------------------
sig_path = "M345 420 L735 215"
signal = "".join(
    f'<circle r="16" class="fa" opacity="0"><animateMotion path="{sig_path}" begin="{0.3 + k * 0.35}s" dur="1.2s" fill="freeze"/>'
    f'<animate attributeName="opacity" values="0;1;1;0" keyTimes="0;0.1;0.9;1" begin="{0.3 + k * 0.35}s" dur="1.2s" fill="freeze"/></circle>'
    for k in range(4))
off = (f'<g opacity="0">{fade(1.9, 0.3)}{place(780, 200, 0.3, odyssey(lit=False))}</g>')
save(SLUG, "command", f"""{GRAD}
{stars(40, 13, 20, 560)}
{shadow(500, 830, 440, 24)}
<path d="M60 820 Q60 715 500 705 Q940 715 940 820 Q940 840 900 840 H100 Q60 840 60 820 Z" fill="#2f5a2a"/>
<path d="M60 790 Q80 717 500 705 Q920 717 940 790" fill="none" stroke="#4f8a46" stroke-width="8"/>
{place(240, 760, 1.0, ground_dish())}
{signal}
<g>{place(780, 200, 0.3, odyssey())}<animate attributeName="opacity" from="1" to="0" begin="1.9s" dur="0.3s" fill="freeze"/></g>
{off}
{badge(500, 890, "FINAL COMMAND", 1.2)}
""")

# 14. It circled Mars more than 100,000 times, relayed photos from rovers, and found ice underground.
ice = "".join(
    f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="{ICE}" opacity="0">{fade(1.6 + i * 0.08, 0.3, 0.9)}</ellipse>'
    for i, (x, y, rx, ry) in enumerate(((120, 760, 70, 20), (290, 780, 90, 22), (470, 755, 60, 18), (640, 785, 100, 24), (840, 765, 80, 20))))
relay_dots = lambda path, b: "".join(
    f'<circle r="11" class="fa" opacity="0"><animateMotion path="{path}" begin="{b + k * 0.3}s" dur="0.9s" repeatCount="indefinite"/>'
    f'<animate attributeName="opacity" values="0;1;1;0" keyTimes="0;0.1;0.85;1" begin="{b + k * 0.3}s" dur="0.9s" repeatCount="indefinite"/></circle>'
    for k in range(3))
save(SLUG, "legacy", f"""{GRAD}
{stars(30, 14, 180, 560)}
<text x="500" y="125" font-size="104" text-anchor="middle" class="display fa" opacity="0">{fade(0.2)}100,000 ORBITS</text>
{shadow(500, 835, 450, 22)}
<clipPath id="s14g"><rect x="40" y="600" width="920" height="225" rx="36"/></clipPath>
<g clip-path="url(#s14g)"><path d="M0 640 Q250 615 500 635 T1000 630 V840 H0 Z" fill="url(#odyGround)"/>
<path d="M0 700 H1000 V840 H0 Z" fill="#000" opacity="0.18"/>
{ice}</g>
{place(300, 640, 0.9, rover())}
{relay_dots("M380 420 L640 330", 0.6)}
{relay_dots("M760 300 L960 190", 0.9)}
{place(700, 330, 0.3, odyssey())}
{appear(label(500, 900, "Ice hiding under the ground", 48, "fa"), 1.8)}
""")

# 15. So Odyssey is still circling Mars. It just can't turn to face home anymore. ----------------
save(SLUG, "adrift", f"""{GRAD}
{stars(46, 15)}
{mars(180, 680, 140, "s15m")}
{earth(850, 160, 54)}
<g transform="translate(560 460)"><g>
<animateTransform attributeName="transform" type="rotate" from="10" to="60" dur="6s" fill="freeze"/>
<line x1="20" y1="-120" x2="20" y2="-520" stroke="#fff" stroke-width="6" stroke-dasharray="16 14" opacity="0.45"/>
{place(0, 0, 0.62, odyssey(lit=False))}</g></g>
{pop(850, 160, '<circle r="80" fill="none" stroke="#ff4d4d" stroke-width="8" stroke-dasharray="14 10"/>', 1.4)}
{appear(label(560, 900, "Can't turn toward home", 52), 1.6)}
""")
