"""Illustrations for the 'china-orbital-interceptor' video. Run:  python tools/art_china_orbital_interceptor.py

Objects (the Shiyan-33 satellite, the interceptor, the missile, the Earth) are drawn once at a fixed
size in their own coordinates and placed with translate+scale, so every scene reuses them.
"""
import math
import random

from artlib import appear, badge, bob, draw, fade, label, pop, save, shadow, waves

SLUG = "china-orbital-interceptor"
GREEN = "#3ddc84"

# Extra gradients used by the objects below (same content in every scene).
GRAD = """<defs>
<linearGradient id="cioPanel" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#2b3f8f"/><stop offset="1" stop-color="#0b1440"/></linearGradient>
<linearGradient id="cioFoil" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#ffe08a"/><stop offset="0.5" stop-color="#d79d2c"/><stop offset="1" stop-color="#8f5f12"/></linearGradient>
<linearGradient id="cioWhite" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#ffffff"/><stop offset="1" stop-color="#b8bac6"/></linearGradient>
<linearGradient id="cioFlame" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ffffff"/><stop offset="0.3" stop-color="#ffd23f"/><stop offset="0.75" stop-color="#ff6a00"/><stop offset="1" stop-color="#ff2a00" stop-opacity="0"/></linearGradient>
<linearGradient id="cioFlameH" x1="1" y1="0" x2="0" y2="0"><stop offset="0" stop-color="#ffffff"/><stop offset="0.3" stop-color="#ffd23f"/><stop offset="0.75" stop-color="#ff6a00"/><stop offset="1" stop-color="#ff2a00" stop-opacity="0"/></linearGradient>
<radialGradient id="cioEarth" cx="0.38" cy="0.35" r="0.75"><stop offset="0" stop-color="#4aa3ff"/><stop offset="0.6" stop-color="#1a5bb0"/><stop offset="1" stop-color="#08214d"/></radialGradient>
<linearGradient id="cioEarthH" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#3a8be0"/><stop offset="0.25" stop-color="#14498f"/><stop offset="1" stop-color="#06173a"/></linearGradient>
<linearGradient id="cioShade" x1="0" y1="0" x2="1" y2="0.3"><stop offset="0.45" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity="0.55"/></linearGradient>
</defs>"""


def place(x: float, y: float, s: float, inner: str, rot: float = 0) -> str:
    r = f" rotate({rot})" if rot else ""
    return f'<g transform="translate({x} {y}){r} scale({s})">{inner}</g>'


def stars(n: int = 40, seed: int = 3, y0: float = 20, y1: float = 980) -> str:
    rnd = random.Random(seed)
    out = []
    for i in range(n):
        x, y, r = rnd.uniform(20, 980), rnd.uniform(y0, y1), rnd.choice((2, 2.5, 3, 4))
        tw = (f'<animate attributeName="opacity" values="0.9;0.2;0.9" begin="{rnd.uniform(0, 2):.2f}s" '
              f'dur="{rnd.uniform(1.4, 2.6):.2f}s" repeatCount="indefinite"/>') if i % 3 == 0 else ""
        out.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{r}" fill="#fff" opacity="0.7">{tw}</circle>')
    return "".join(out)


def panel(x0: float) -> str:
    """One solar wing, 240x140, left edge at x0."""
    grid = "".join(f"M{x0 + k * 40} -70 v140 " for k in range(1, 6)) + f"M{x0} -23 h240 M{x0} 23 h240"
    return (f'<rect x="{x0}" y="-70" width="240" height="140" rx="6" fill="url(#cioPanel)" stroke="#8aa0d6" stroke-width="4"/>'
            f'<path d="{grid}" stroke="#000" stroke-opacity="0.4" stroke-width="3"/>'
            f'<polygon points="{x0 + 20},-66 {x0 + 90},-66 {x0 + 30},66 {x0 + 4},66" fill="#fff" opacity="0.08"/>')


def satellite(thrust: bool = False, led: str = "fa") -> str:
    """Shiyan-33 style satellite at (0,0): two solar wings, gold foil body, dish, star trackers,
    adapter ring underneath and gimballed thrusters. About 660 wide, 260 tall."""
    puff = ""
    if thrust:
        puff = "".join(
            f'<g transform="translate({x} 118)"><path d="M-9 0 Q0 60 9 0 Z" fill="url(#cioFlame)">'
            f'<animateTransform attributeName="transform" type="scale" values="1 1;0.8 1.4;1 1" dur="0.16s" repeatCount="indefinite"/></path></g>'
            for x in (-58, 58))
    return f"""{puff}
<rect x="-92" y="-7" width="24" height="14" fill="#9a9aa6"/><rect x="68" y="-7" width="24" height="14" fill="#9a9aa6"/>
{panel(-332)}{panel(92)}
<line x1="-30" y1="-92" x2="-30" y2="-122" stroke="#c9cbd6" stroke-width="8"/>
<path d="M-86 -136 Q-30 -96 26 -136 Z" fill="url(#steel)"/><path d="M-80 -135 Q-30 -104 20 -135" fill="none" stroke="#fff" stroke-opacity="0.6" stroke-width="3"/>
<ellipse cx="-30" cy="-136" rx="56" ry="9" fill="#e8e6dc" stroke="#9a9aa6" stroke-width="3"/>
<rect x="26" y="-124" width="22" height="34" rx="4" fill="url(#steel)"/><ellipse cx="37" cy="-124" rx="11" ry="4" fill="#111"/>
<rect x="52" y="-114" width="18" height="24" rx="4" fill="url(#steel)"/><ellipse cx="61" cy="-114" rx="9" ry="3" fill="#111"/>
<rect x="-72" y="-92" width="144" height="184" rx="10" fill="url(#cioFoil)" stroke="#5c3d0a" stroke-width="3"/>
<path d="M-60 -60 l30 8 l24 -10 l30 12 l30 -6 M-62 30 l26 -6 l30 10 l26 -8 l32 6" fill="none" stroke="#5c3d0a" stroke-opacity="0.45" stroke-width="3"/>
<rect x="-46" y="-36" width="92" height="52" rx="6" fill="url(#metal)"/>
<circle cx="-24" cy="-10" r="7" class="{led}"><animate attributeName="opacity" values="1;0.2;1" dur="0.9s" repeatCount="indefinite"/></circle>
<circle cx="0" cy="-10" r="7" fill="{GREEN}"><animate attributeName="opacity" values="0.2;1;0.2" dur="1.3s" repeatCount="indefinite"/></circle>
<rect x="-30" y="2" width="60" height="6" rx="3" fill="#fff" opacity="0.25"/>
<rect x="-70" y="-90" width="10" height="180" rx="5" fill="#fff" opacity="0.18"/>
<path d="M-70 92 l-6 24 h28 l-6 -24 z" fill="#55555f"/><path d="M46 92 l-6 24 h28 l-6 -24 z" fill="#55555f"/>
<rect x="-44" y="92" width="88" height="16" fill="url(#steel)"/>
<ellipse cx="0" cy="108" rx="44" ry="8" fill="#6d6d78"/>"""


def mini_sat() -> str:
    """Tiny satellite, about 120 wide, for constellations."""
    return ('<rect x="-60" y="-13" width="42" height="26" rx="3" fill="url(#cioPanel)" stroke="#8aa0d6" stroke-width="2.5"/>'
            '<rect x="18" y="-13" width="42" height="26" rx="3" fill="url(#cioPanel)" stroke="#8aa0d6" stroke-width="2.5"/>'
            '<rect x="-16" y="-17" width="32" height="34" rx="5" fill="url(#cioFoil)"/>'
            '<circle cx="0" cy="-2" r="5" class="fa"/>')


def interceptor(flame: bool = True) -> str:
    """The kill vehicle, pointing along +x at (0,0). About 250 long with its flame."""
    f = ""
    if flame:
        f = ('<g transform="translate(-62 0)"><path d="M0 -13 L-100 0 L0 13 Z" fill="url(#cioFlameH)">'
             '<animateTransform attributeName="transform" type="scale" values="1 1;1.35 0.85;1 1" dur="0.18s" repeatCount="indefinite"/></path></g>')
    return f"""{f}
<path d="M-60 -20 l-16 -16 h24 l10 16 z M-60 20 l-16 16 h24 l10 -16 z" fill="#55555f"/>
<rect x="-64" y="-20" width="106" height="40" rx="8" fill="url(#steel)"/>
<rect x="-22" y="-20" width="12" height="40" class="fa"/>
<rect x="-6" y="-31" width="18" height="11" rx="2" fill="#55555f"/><rect x="-6" y="20" width="18" height="11" rx="2" fill="#55555f"/>
<path d="M40 -20 L94 -7 Q102 0 94 7 L40 20 Z" fill="url(#metal)"/>
<circle cx="90" cy="0" r="7" fill="#7fd8ff" filter="url(#glow)"/>
<rect x="-60" y="-16" width="96" height="7" rx="3" fill="#fff" opacity="0.5"/>"""


def missile(flame: bool = True, band: str = "#2a2a33", fins: str = "fa") -> str:
    """A rocket standing on (0,0), nose up at y=-392. The flame hangs below."""
    f = ""
    if flame:
        f = ('<ellipse cx="0" cy="60" rx="70" ry="90" class="fa2" opacity="0.35" filter="url(#soft)"/>'
             '<path d="M-22 10 Q0 280 22 10 Z" fill="url(#cioFlame)">'
             '<animateTransform attributeName="transform" type="scale" values="1 1;0.85 1.2;1 1" dur="0.16s" repeatCount="indefinite"/></path>')
    return f"""{f}
<path d="M-18 0 h36 l6 14 h-48 z" fill="#55555f"/>
<path d="M-28 -6 L-64 26 L-64 -36 L-28 -96 Z" class="{fins}"/><path d="M28 -6 L64 26 L64 -36 L28 -96 Z" class="{fins}"/>
<rect x="-28" y="-300" width="56" height="300" fill="url(#cioWhite)"/>
<path d="M-28 -300 Q-28 -362 0 -392 Q28 -362 28 -300 Z" fill="url(#cioWhite)"/>
<path d="M-12 -370 Q0 -386 0 -392 Q8 -382 12 -370 Z" fill="#2a2a33"/>
<rect x="-28" y="-232" width="56" height="14" fill="{band}"/><rect x="-28" y="-120" width="56" height="8" fill="{band}"/>
<rect x="8" y="-300" width="20" height="300" fill="#000" opacity="0.1"/>"""


def smoke(x: float, y: float, s: float = 1, n: int = 5) -> str:
    """Puffs of exhaust billowing out below a point."""
    out = []
    for i in range(n):
        b = i * 0.9 / n
        out.append(f'<circle cx="{x}" cy="{y}" r="{18 * s}" fill="#d9d9e0" opacity="0">'
                   f'<animate attributeName="r" from="{18 * s}" to="{60 * s}" begin="{b:.2f}s" dur="0.9s" repeatCount="indefinite"/>'
                   f'<animate attributeName="cy" from="{y}" to="{y + 70 * s}" begin="{b:.2f}s" dur="0.9s" repeatCount="indefinite"/>'
                   f'<animate attributeName="opacity" values="0;0.45;0" begin="{b:.2f}s" dur="0.9s" repeatCount="indefinite"/></circle>')
    return "".join(out)


def blob(cx: float, cy: float, rad: float, rnd: random.Random) -> str:
    pts = []
    for k in range(9):
        a = k / 9 * 2 * math.pi
        rr = rad * rnd.uniform(0.6, 1.15)
        pts.append((cx + rr * math.cos(a), cy + rr * 0.8 * math.sin(a)))
    d = f"M{(pts[0][0] + pts[-1][0]) / 2:.0f} {(pts[0][1] + pts[-1][1]) / 2:.0f}"
    for i, p in enumerate(pts):
        q = pts[(i + 1) % len(pts)]
        d += f" Q{p[0]:.0f} {p[1]:.0f} {(p[0] + q[0]) / 2:.0f} {(p[1] + q[1]) / 2:.0f}"
    return d + "Z"


def land(w: float, h: float, seed: int = 5) -> str:
    rnd = random.Random(seed)
    return " ".join(blob(rnd.uniform(0, w), rnd.uniform(0.1 * h, 0.9 * h), rnd.uniform(0.07, 0.14) * h, rnd)
                    for _ in range(7))


def globe(cx: float, cy: float, r: float, uid: str) -> str:
    """The Earth as a ball with drifting continents and a glowing atmosphere."""
    d = land(2 * r, 2 * r)
    lands = (f'<path d="{d}" fill="#3f9b5a" transform="translate({cx - r} {cy - r})"/>'
             f'<path d="{d}" fill="#3f9b5a" transform="translate({cx + r} {cy - r})"/>')
    return f"""<circle cx="{cx}" cy="{cy}" r="{r + 26}" fill="#5fb4ff" opacity="0.25" filter="url(#soft)"/>
<clipPath id="{uid}g"><circle cx="{cx}" cy="{cy}" r="{r}"/></clipPath>
<circle cx="{cx}" cy="{cy}" r="{r}" fill="url(#cioEarth)"/>
<g clip-path="url(#{uid}g)"><g><animateTransform attributeName="transform" type="translate" from="0 0" to="{-2 * r} 0" dur="24s" repeatCount="indefinite"/>{lands}</g>
<circle cx="{cx}" cy="{cy}" r="{r}" fill="url(#cioShade)"/></g>
<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="#9fd6ff" stroke-width="6" opacity="0.7"/>"""


def horizon(cy: float, r: float, uid: str) -> str:
    """The curved edge of the Earth seen from orbit, circle centred at (500, cy)."""
    d = land(1000, 300, 9)
    return f"""<circle cx="500" cy="{cy}" r="{r + 30}" fill="#5fb4ff" opacity="0.3" filter="url(#soft)"/>
<clipPath id="{uid}h"><circle cx="500" cy="{cy}" r="{r}"/></clipPath>
<circle cx="500" cy="{cy}" r="{r}" fill="url(#cioEarthH)"/>
<g clip-path="url(#{uid}h)"><path d="{d}" fill="#3f9b5a" opacity="0.8" transform="translate(0 {cy - r})"/></g>
<circle cx="500" cy="{cy}" r="{r}" fill="none" stroke="#9fd6ff" stroke-width="7" opacity="0.8"/>"""


def surface_y(x: float, cy: float, r: float) -> float:
    return cy - math.sqrt(r * r - (x - 500) ** 2)


def fly(path: str, begin: float, dur: float, inner: str, s: float = 1) -> str:
    """Move `inner` (drawn pointing along +x) along a path, turning with it."""
    return (f'<g opacity="0">{fade(begin, 0.15)}<g><animateMotion path="{path}" begin="{begin}s" dur="{dur}s" '
            f'fill="freeze" rotate="auto" calcMode="spline" keyPoints="0;1" keyTimes="0;1" keySplines="0.3 0 0.6 1"/>'
            f'<g transform="scale({s})">{inner}</g></g></g>')


def rise(dy: float, dur: float, inner: str, begin: float = 0) -> str:
    return (f'<g><animateTransform attributeName="transform" type="translate" from="0 0" to="0 {-dy}" '
            f'begin="{begin}s" dur="{dur}s" fill="freeze"/>{inner}</g>')


def crosshair(cx: float, cy: float, r: float, begin: float, cls: str = "sa") -> str:
    ticks = "".join(f'<line x1="0" y1="{-r - 18}" x2="0" y2="{-r + 16}" class="{cls}" stroke-width="7" stroke-linecap="round" transform="rotate({a})"/>'
                    for a in (0, 90, 180, 270))
    inner = (f'<g><animateTransform attributeName="transform" type="rotate" from="0" to="90" dur="2.4s" repeatCount="indefinite"/>'
             f'<circle r="{r}" class="nf {cls}" stroke-width="6" stroke-dasharray="18 12"/>{ticks}</g>')
    return pop(cx, cy, inner, begin)


def dashed(d: str, begin: float, dur: float = 0.8, cls: str = "sw", width: float = 5) -> str:
    """A dashed track that appears and then crawls along."""
    return (f'<path d="{d}" class="nf {cls}" stroke-width="{width}" stroke-dasharray="16 14" stroke-linecap="round" opacity="0">'
            f'{fade(begin, dur)}<animate attributeName="stroke-dashoffset" from="0" to="-60" dur="0.8s" repeatCount="indefinite"/></path>')


def qmark(x: float, y: float, size: float, begin: float, rot: float = 0, cls: str = "fa2") -> str:
    return pop(x, y, f'<text y="{size * 0.35:.0f}" font-size="{size}" text-anchor="middle" class="display {cls}" '
                     f'transform="rotate({rot})" filter="url(#glow)">?</text>', begin)


def S(name: str, body: str) -> None:
    save(SLUG, name, GRAD + body)


# 1. A satellite fires at a missile climbing from Earth ------------------------------------------
HC, HR = 1750, 1000
mx = 300
S("hook", f"""
{stars(36, 1, 150, 700)}
{horizon(HC, HR, "s1")}
<line x1="{mx}" y1="{surface_y(mx, HC, HR):.0f}" x2="{mx}" y2="{surface_y(mx, HC, HR):.0f}" stroke="#e6e6ee" stroke-width="30" stroke-linecap="round" opacity="0.4">
  <animate attributeName="y1" from="{surface_y(mx, HC, HR):.0f}" to="{surface_y(mx, HC, HR) - 200:.0f}" dur="4s" fill="freeze"/></line>
{rise(200, 4, place(mx, surface_y(mx, HC, HR), 0.6, missile()))}
{bob(place(720, 210, 0.5, satellite(thrust=True)), 6, 3)}
{dashed("M690 270 Q520 330 350 470", 0.8, 0.6, "sa")}
{crosshair(mx, 470, 70, 1.4)}
{fly("M690 270 Q520 330 345 468", 1.0, 1.9, interceptor(), 0.75)}
{badge(500, 82, "FIRED FROM ORBIT", 1.8)}
""")

# 2. So how do you hit a rocket from space? -------------------------------------------------------
HC2 = 1850
S("question", f"""
{stars(40, 2, 40, 820)}
{horizon(HC2, HR, "s2")}
{place(700, surface_y(700, HC2, HR), 0.3, missile())}
{bob(place(320, 250, 0.72, satellite()), 8, 3.4)}
{draw("M400 370 L690 720", 0.4, 1.0, "nf sw", 5, 'stroke-dasharray="1" opacity="0.6"')}
{qmark(720, 420, 300, 1.2, 10)}
""")

# 3. An interceptor, basically a big bullet, fired from the satellite ----------------------------
S("answer", f"""
{stars(30, 3, 450, 980)}
{place(160, 880, 0.4, missile())}
{dashed("M500 420 L500 520 Q480 640 300 720", 0.5, 0.4, "sa", 4)}
{fly("M500 400 L500 520 Q480 640 305 718", 0.6, 1.8, interceptor(), 0.95)}
{bob(place(500, 290, 1.0, satellite(thrust=True)), 5, 3)}
{badge(720, 880, "A BIG BULLET", 1.6)}
""")

# 4. The satellite: Shiyan-33, tested in October -------------------------------------------------
S("shiyan", f"""
{stars(50, 4)}
{shadow(500, 640, 360, 30, 0.35)}
<g><animateTransform attributeName="transform" type="rotate" values="-3 500 420;3 500 420;-3 500 420" dur="6s" repeatCount="indefinite"/>
{bob(place(500, 420, 1.25, satellite()), 8, 3)}</g>
{appear('<text x="500" y="770" font-size="130" text-anchor="middle" class="display fa2">SHIYAN-33</text>', 0.5)}
{badge(500, 890, "TESTED IN OCTOBER", 1.3)}
""")


# 5. Photos from another satellite about 50 km away: about 10 m wide ----------------------------
def imager() -> str:
    """An imaging satellite at (0,0) with its telescope pointing along +x."""
    return f"""<rect x="-40" y="-150" width="80" height="96" rx="5" fill="url(#cioPanel)" stroke="#8aa0d6" stroke-width="3"/>
<path d="M-40 -118 h80 M-40 -86 h80 M0 -150 v96" stroke="#000" stroke-opacity="0.4" stroke-width="3"/>
<rect x="-6" y="-56" width="12" height="20" fill="#9a9aa6"/>
<rect x="-70" y="-38" width="120" height="76" rx="8" fill="url(#metal)" stroke="#fff" stroke-opacity="0.3" stroke-width="3"/>
<rect x="40" y="-30" width="96" height="60" rx="6" fill="url(#steel)"/>
<rect x="132" y="-34" width="16" height="68" rx="4" fill="#55555f"/>
<ellipse cx="148" cy="0" rx="8" ry="30" fill="#0b1440"/><ellipse cx="148" cy="-8" rx="4" ry="12" fill="#7fd8ff" opacity="0.8"/>
<circle cx="-40" cy="-14" r="6" fill="{GREEN}"><animate attributeName="opacity" values="1;0.2;1" dur="0.8s" repeatCount="indefinite"/></circle>"""


flash = "".join(f'<rect x="380" y="420" width="520" height="260" rx="10" fill="#fff" opacity="0">'
                f'<animate attributeName="opacity" values="0;0.55;0" begin="{b}s" dur="0.35s" fill="freeze"/></rect>' for b in (1.2, 2.6))
brackets = "".join(f'<path d="M{x} {y + dy * 50} L{x} {y} L{x + dx * 50} {y}" class="nf sa2" stroke-width="8" stroke-linecap="round"/>'
                   for x, y, dx, dy in ((380, 420, 1, 1), (900, 420, -1, 1), (380, 680, 1, -1), (900, 680, -1, -1)))
S("photo", f"""
{stars(40, 5)}
{bob(place(640, 560, 0.72, satellite()), 5, 3.4)}
<g opacity="0">{fade(0.6)}<animate attributeName="opacity" values="1;0.5;1" begin="0.9s" dur="1s" repeatCount="indefinite"/>{brackets}</g>
{flash}
{place(150, 190, 1.15, imager(), 36)}
{dashed("M300 300 L380 420", 0.4, 0.5, "sw", 4)}
{appear(label(190, 500, "about 50 km", 46), 0.8)}
{draw("M402 740 H878 M402 720 V760 M878 720 V760", 1.6, 0.6, "nf sa", 6)}
{appear('<text x="640" y="850" font-size="100" text-anchor="middle" class="display fa">10 m</text>', 2.0)}
""")


# 6. Other satellites spot the launch and send its path ----------------------------------------
def sensor_sat() -> str:
    """An early-warning satellite at (0,0) with a big sensor pointing down."""
    return """<rect x="-200" y="-30" width="130" height="60" rx="5" fill="url(#cioPanel)" stroke="#8aa0d6" stroke-width="3"/>
<path d="M-168 -30 v60 M-135 -30 v60 M-102 -30 v60" stroke="#000" stroke-opacity="0.4" stroke-width="3"/>
<rect x="-70" y="-6" width="20" height="12" fill="#9a9aa6"/>
<rect x="-50" y="-50" width="100" height="90" rx="8" fill="url(#cioFoil)" stroke="#5c3d0a" stroke-width="3"/>
<rect x="-28" y="40" width="56" height="44" rx="4" fill="url(#steel)"/>
<ellipse cx="0" cy="84" rx="28" ry="8" fill="#0b1440"/>"""


HC6 = 1800
my6 = surface_y(640, HC6, HR)
S("detect", f"""
{stars(30, 6, 140, 760)}
{horizon(HC6, HR, "s6")}
<polygon points="220,330 520,{my6 - 40:.0f} 760,{my6 - 40:.0f}" class="fa" opacity="0.12">
  <animate attributeName="opacity" values="0.08;0.3;0.08" dur="1.1s" repeatCount="indefinite"/></polygon>
{smoke(640, my6, 0.8)}
{rise(110, 4, place(640, my6, 0.42, missile()))}
{crosshair(640, my6 - 160, 60, 0.9)}
{place(220, 250, 0.9, sensor_sat())}
{waves(250, 210, "sa2", 3, 20, 180, 1.6, 6, 0.85, 1.3)}
{draw("M300 200 Q520 110 700 180", 1.3, 0.6, "nf sa2", 6, 'stroke-dasharray="1"')}
<circle r="12" class="fa2" opacity="0">{fade(1.9, 0.1)}<animateMotion path="M300 200 Q520 110 700 180" begin="1.9s" dur="0.9s" repeatCount="indefinite"/></circle>
{bob(place(790, 200, 0.36, satellite()), 5, 3)}
{badge(500, 82, "LAUNCH SPOTTED", 0.9)}
""")

# 7. The interceptor aims for the missile while its engines are still burning --------------------
S("boost", f"""
{stars(30, 7, 20, 600)}
{smoke(270, 800, 1.2)}
{rise(40, 4, place(270, 650, 1.0, missile()))}
{crosshair(270, 470, 80, 1.0)}
{dashed("M900 110 Q760 200 400 420", 0.3, 0.5, "sa", 4)}
{fly("M900 110 Q760 200 410 415", 0.4, 2.0, interceptor(), 1.0)}
{badge(640, 905, "ENGINES STILL BURNING", 1.5, "fa2")}
""")


# 8. That window isn't an hour, it's minutes ---------------------------------------------------
def stopwatch(r: float) -> str:
    ticks = "".join(f'<line x1="0" y1="{-r + 40}" x2="0" y2="{-r + (64 if k % 3 == 0 else 54)}" stroke="#222" stroke-width="{8 if k % 3 == 0 else 4}" transform="rotate({k * 30})"/>'
                    for k in range(12))
    return f"""{shadow(0, r + 30, r * 0.8, 22)}
<rect x="-30" y="{-r - 56}" width="60" height="40" rx="8" fill="url(#steel)"/>
<rect x="-50" y="{-r - 76}" width="100" height="26" rx="10" class="fa"/>
<rect x="{r * 0.62}" y="{-r * 0.92}" width="44" height="26" rx="8" fill="url(#steel)" transform="rotate(45 {r * 0.7} {-r * 0.8})"/>
<circle r="{r}" fill="url(#metal)" stroke="#fff" stroke-opacity="0.3" stroke-width="4"/>
<circle r="{r - 24}" fill="url(#paper)"/>
<circle r="{r - 70}" fill="none" class="sa" stroke-width="34" pathLength="1" stroke-dasharray="1" transform="rotate(-90)" opacity="0.85">
  <animate attributeName="stroke-dashoffset" from="0" to="1" dur="4s" fill="freeze"/></circle>
{ticks}
<g><animateTransform attributeName="transform" type="rotate" from="0" to="360" dur="1.5s" repeatCount="indefinite"/>
<line x1="0" y1="20" x2="0" y2="{-r + 50}" stroke="#d0103a" stroke-width="9" stroke-linecap="round"/></g>
<circle r="16" fill="#222"/>"""


S("window", f"""
{stars(30, 8, 20, 700)}
{smoke(220, 830, 0.8)}
{rise(60, 4, place(220, 700, 0.72, missile()))}
{bob(place(650, 400, 1, stopwatch(210)), 5, 3)}
{appear(label(650, 745, "Not an hour.", 46), 0.4)}
{appear('<text x="650" y="890" font-size="150" text-anchor="middle" class="display fa">MINUTES</text>', 1.2)}
""")


# 9. Hit it before it releases its warhead and decoys ------------------------------------------
def cone(fill: str) -> str:
    return (f'<path d="M0 -62 L28 30 Q0 44 -28 30 Z" fill="{fill}"/>'
            f'<path d="M-6 -50 L-20 26" stroke="#fff" stroke-opacity="0.35" stroke-width="5" stroke-linecap="round"/>')


cones = []
for i, (dx, dy, fill) in enumerate(((-140, -190, "url(#metal)"), (120, -190, "url(#steel)"), (-140, 170, "url(#steel)"), (120, 170, "url(#steel)"))):
    cones.append(f'<g><animateTransform attributeName="transform" type="translate" from="750 470" to="{750 + dx} {470 + dy}" '
                 f'begin="0.8s" dur="1.6s" fill="freeze"/><g transform="scale(1.6)">{cone(fill)}</g></g>')
    cones.append(qmark(750 + dx + 70, 470 + dy - 80, 110, 2.2 + i * 0.12, 12))
S("decoys", f"""
{stars(30, 9)}
{smoke(250, 760, 0.8)}
{place(250, 640, 0.7, missile())}
{crosshair(250, 470, 70, 0.5, "sa2")}
{pop(340, 340, f'<circle r="34" fill="{GREEN}"/><path d="M-15 0 l10 12 l20 -24" fill="none" stroke="#fff" stroke-width="8" stroke-linecap="round" stroke-linejoin="round"/>', 1.0)}
<line x1="500" y1="150" x2="500" y2="830" stroke="#fff" stroke-opacity="0.25" stroke-width="4" stroke-dasharray="14 14"/>
<g opacity="0">{fade(0.6)}<rect x="700" y="430" width="100" height="90" rx="12" fill="url(#metal)"/>{''.join(cones)}</g>
{appear(label(250, 905, "Hit it here", 46, "fa2"), 0.6)}
{appear(label(750, 905, "Warhead + decoys", 46, "fa"), 1.6)}
""")

# 10. A low-orbit satellite only stays over one spot for a few minutes --------------------------
CX, CY = 500, 445
orbit = f"M{CX} {CY - 360} A360 360 0 0 1 {CX} {CY + 360} A360 360 0 0 1 {CX} {CY - 360}"
S("orbit", f"""
{stars(40, 10)}
{globe(CX, CY, 250, "s10")}
<circle cx="{CX}" cy="{CY}" r="360" fill="none" stroke="#fff" stroke-opacity="0.3" stroke-width="4" stroke-dasharray="12 14"/>
<polygon points="{CX},{CY - 345} {CX - 48},{CY - 238} {CX + 48},{CY - 238}" class="fa2" opacity="0">
  <animate attributeName="opacity" values="0.55;0;0;0.55" keyTimes="0;0.07;0.93;1" dur="6s" repeatCount="indefinite"/></polygon>
<g transform="translate({CX} {CY - 250})"><path d="M0 0 c-14 -18 -20 -28 -20 -38 a20 20 0 0 1 40 0 c0 10 -6 20 -20 38 z" class="fa">
  <animate attributeName="opacity" values="1;0.35;0.35;1" keyTimes="0;0.07;0.93;1" dur="6s" repeatCount="indefinite"/></path>
  <circle cy="-38" r="7" fill="#fff"/></g>
<g><animateMotion path="{orbit}" dur="6s" repeatCount="indefinite" rotate="auto"/><g transform="scale(0.75)">{mini_sat()}</g></g>
{badge(500, 905, "OVERHEAD FOR MINUTES", 0.8)}
""")

# 11. So to always have one overhead, you need a swarm -----------------------------------------
rings = []
for k, rot in enumerate((-35, 0, 35)):
    ell = "M-400 0 A400 130 0 0 1 400 0 A400 130 0 0 1 -400 0"
    sats = "".join(f'<g><animateMotion path="{ell}" begin="{-j * 1.6 - k * 0.5:.1f}s" dur="8s" repeatCount="indefinite"/>'
                   f'<g transform="scale(0.42)">{mini_sat()}</g></g>' for j in range(5))
    rings.append(f'<g transform="translate({CX} {CY}) rotate({rot})" opacity="0">{fade(0.2 + k * 0.4, 0.4)}'
                 f'<path d="{ell}" fill="none" stroke="#fff" stroke-opacity="0.25" stroke-width="3" stroke-dasharray="10 12"/>{sats}</g>')
S("swarm", f"""
{stars(40, 11)}
{globe(CX, CY, 210, "s11")}
{''.join(rings)}
{badge(500, 890, "A WHOLE SWARM", 1.5)}
""")

# 12. About 7,800 interceptor satellites to stop just 10 missiles ------------------------------
grid = []
for j in range(4):
    for i in range(7):
        grid.append(f'<g transform="translate({140 + i * 120} {130 + j * 85}) scale(0.85)" opacity="0">'
                    f'{fade(0.1 + (i + j) * 0.05, 0.2)}{mini_sat()}</g>')
rockets = "".join(f'<g opacity="0">{fade(1.6 + i * 0.07, 0.2)}{place(140 + i * 80, 790, 0.26, missile(flame=False))}</g>'
                  for i in range(10))
S("count", f"""
{''.join(grid)}
{appear('<text x="500" y="590" font-size="120" text-anchor="middle" class="display fa2">7,800 SATELLITES</text>', 0.9)}
{rockets}
{appear('<text x="500" y="910" font-size="84" text-anchor="middle" class="display fa">TO STOP 10 MISSILES</text>', 1.9)}
""")

# 13. The whole shield: about $1.2 trillion over 20 years -------------------------------------
HC13 = 1800
arc = "M40 600 Q500 330 960 600"
drops = "".join(pop(x, y, f'<g transform="scale(0.5)">{mini_sat()}</g>', 0.6 + i * 0.18)
                for i, (x, y) in enumerate((100 + k * 100, 600 - 270 * 2 * (100 + k * 100 - 40) / 920 * (1 - (100 + k * 100 - 40) / 920)) for k in range(9)))
S("cost", f"""
{stars(30, 13, 20, 760)}
{horizon(HC13, HR, "s13")}
<path d="{arc}" fill="none" stroke="#fff" stroke-opacity="0.3" stroke-width="4" stroke-dasharray="12 14"/>
{drops}
{smoke(160, surface_y(160, HC13, HR), 0.7)}
{rise(170, 3.5, place(160, surface_y(160, HC13, HR), 0.5, missile(band="#d0103a", fins="fw")))}
{appear('<text x="500" y="190" font-size="150" text-anchor="middle" class="display fa2">$1.2 TRILLION</text>', 0.3)}
{appear(label(500, 270, "over twenty years", 50), 1.0)}
""")

# 14. Still unclear whether the test actually worked ------------------------------------------
S("unclear", f"""
{stars(40, 14)}
{smoke(650, 830, 0.9)}
{place(650, 820, 0.8, missile())}
{dashed("M160 200 L560 560", 0.3, 0.5, "sa", 4)}
{fly("M160 200 L470 480", 0.3, 1.4, interceptor(), 0.9)}
<circle cx="580" cy="560" r="80" class="nf sa2" stroke-width="7" stroke-dasharray="20 14" opacity="0">{fade(1.6)}
  <animate attributeName="r" values="70;95;70" begin="1.6s" dur="1s" repeatCount="indefinite"/></circle>
{qmark(260, 650, 260, 1.8, -10)}
{badge(500, 90, "DID IT WORK?", 1.2)}
""")

# 15. Payoff: the bullet has to be overhead at the right minute --------------------------------
GY, GR = 690, 190
top = GY - GR
S("payoff", f"""
{stars(40, 15, 20, 640)}
{globe(500, GY, GR, "s15")}
{rise(25, 3, place(500, top + 4, 0.22, missile()))}
<g opacity="0">{fade(0.1)}<g><animateMotion path="M150 250 Q300 140 500 140" dur="1.3s" fill="freeze" calcMode="spline" keyPoints="0;1" keyTimes="0;1" keySplines="0.2 0 0.4 1"/>
{place(0, 0, 0.4, satellite(thrust=True))}</g></g>
{fly("M500 225 L500 285", 1.4, 1.2, interceptor(), 0.8)}
{crosshair(500, top - 115, 50, 1.6, "sa2")}
{badge(500, 935, "RIGHT PLACE, RIGHT MINUTE", 2.0)}
""")
