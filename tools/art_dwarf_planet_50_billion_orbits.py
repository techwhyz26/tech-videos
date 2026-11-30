"""Illustrations for the 'dwarf-planet-50-billion-orbits' video. Run:  python tools/art_dwarf_planet_50_billion_orbits.py

Objects (planet, sun, photo plate, observatory, laptop, orbits) are drawn once in their own coordinates
and placed with translate+scale, so every scene can reuse them at any size.
"""
import math
import random

from artlib import appear, badge, bob, draw, fade, label, pop, save, shadow

SLUG = "dwarf-planet-50-billion-orbits"
SUN = "#ffd25c"
RED = "#ff4d4d"
GREEN = "#3ddc84"


def place(x: float, y: float, s: float, inner: str) -> str:
    return f'<g transform="translate({x} {y}) scale({s})">{inner}</g>'


def stars(seed: int, n: int, x0: float, y0: float, w: float, h: float, rmax: float = 3.2,
          twinkle: bool = True, band: bool = False) -> str:
    """A random star field. `band` packs most stars into a diagonal Milky Way strip."""
    rnd = random.Random(seed)
    out = []
    for i in range(n):
        if band and rnd.random() < 0.8:
            t = rnd.random()
            off = rnd.gauss(0, 0.11)
            fx, fy = t, 1 - t + off
            if not 0 <= fy <= 1:
                continue
        else:
            fx, fy = rnd.random(), rnd.random()
        x, y = x0 + fx * w, y0 + fy * h
        r = rnd.uniform(0.8, rmax) if rnd.random() < 0.85 else rnd.uniform(rmax, rmax * 1.6)
        op = rnd.uniform(0.35, 1)
        anim = ""
        if twinkle and i % 7 == 0:
            anim = (f'<animate attributeName="opacity" values="{op:.2f};0.15;{op:.2f}" '
                    f'begin="{rnd.uniform(0, 2):.2f}s" dur="{rnd.uniform(1.2, 2.4):.2f}s" repeatCount="indefinite"/>')
        out.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{r:.1f}" fill="#fff" opacity="{op:.2f}">{anim}</circle>')
    return "".join(out)


def planet(uid: str) -> str:
    """The icy, reddish dwarf planet centred on (0,0), radius 100. Its surface slowly turns."""
    spots = "".join(
        f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{rx * 0.7:.0f}" fill="#6e3d2e" opacity="{op}"/>'
        for x, y, rx, op in ((-60, -30, 26, .45), (10, 30, 34, .35), (60, -50, 18, .5), (-20, 70, 20, .4),
                             (140, 10, 30, .4), (-140, 40, 24, .4), (110, -60, 16, .45), (-110, -60, 22, .35)))
    return f"""<defs>
<radialGradient id="{uid}g" cx="0.35" cy="0.32" r="0.75"><stop offset="0" stop-color="#ffe1c8"/>
<stop offset="0.55" stop-color="#d0896a"/><stop offset="1" stop-color="#5a2c22"/></radialGradient>
<radialGradient id="{uid}t" cx="0.2" cy="0.25" r="0.95"><stop offset="0.55" stop-color="#000" stop-opacity="0"/>
<stop offset="1" stop-color="#000" stop-opacity="0.75"/></radialGradient>
<clipPath id="{uid}c"><circle r="100"/></clipPath></defs>
<circle r="118" class="fa" opacity="0.18" filter="url(#soft)"/>
<circle r="100" fill="url(#{uid}g)"/>
<g clip-path="url(#{uid}c)"><g><animateTransform attributeName="transform" type="translate" values="0 0;-200 0" dur="9s" repeatCount="indefinite"/>
{spots}<g transform="translate(200 0)">{spots}</g></g></g>
<circle r="100" fill="url(#{uid}t)"/>
<ellipse cx="-38" cy="-44" rx="26" ry="15" fill="#fff" opacity="0.35" transform="rotate(-35 -38 -44)"/>"""


def sun(r: float = 60) -> str:
    """A glowing Sun centred on (0,0) with pulsing rays."""
    rays = "".join(
        f'<line x1="0" y1="{-r * 1.25:.0f}" x2="0" y2="{-r * 1.6:.0f}" stroke="{SUN}" stroke-width="{r * 0.12:.0f}" '
        f'stroke-linecap="round" transform="rotate({a})"/>' for a in range(0, 360, 30))
    return (f'<circle r="{r * 1.7:.0f}" fill="{SUN}" opacity="0.25" filter="url(#soft)">'
            f'<animate attributeName="opacity" values="0.15;0.4;0.15" dur="2s" repeatCount="indefinite"/></circle>'
            f'<g>{rays}<animateTransform attributeName="transform" type="rotate" from="0" to="360" dur="16s" repeatCount="indefinite"/></g>'
            f'<circle r="{r}" fill="{SUN}"/><circle r="{r * 0.7:.0f}" fill="#fff3c2" opacity="0.7"/>')


def ellipse_d(cx: float, cy: float, rx: float, ry: float) -> str:
    return f"M{cx - rx:.0f} {cy:.0f} a{rx:.0f} {ry:.0f} 0 1 0 {2 * rx:.0f} 0 a{rx:.0f} {ry:.0f} 0 1 0 {-2 * rx:.0f} 0"


def orbits(seed: int, n: int, cx: float, cy: float, begin: float, gap: float, op: float = 0.5,
           rx=(220, 400), ry=(100, 200), rot=30) -> str:
    """Many guessed orbits around a point, each one drawing itself in."""
    rnd = random.Random(seed)
    out = []
    for i in range(n):
        a, b, t = rnd.uniform(*rx), rnd.uniform(*ry), rnd.uniform(-rot, rot)
        out.append(f'<g transform="rotate({t:.0f} {cx} {cy})" opacity="{op}">'
                   f'{draw(ellipse_d(cx + a * 0.3, cy, a, b), begin + i * gap, 0.7, "nf sa", 4)}</g>')
    return "".join(out)


def photo(uid: str, size: float, seed: int, dot=None, ring: bool = True, n: int = 70, ring_begin: float = 0.6,
          band: bool = False) -> str:
    """An old telescope photo plate at (0,0): paper border, black sky full of stars, optional faint dot."""
    p = size * 0.05
    inner = size - 2 * p
    out = (f'{shadow(size / 2, size + 10, size * 0.45, 14, 0.45)}'
           f'<rect width="{size}" height="{size}" rx="{size * 0.04:.0f}" fill="url(#paper)"/>'
           f'<rect x="{p:.0f}" y="{p:.0f}" width="{inner:.0f}" height="{inner:.0f}" rx="{size * 0.02:.0f}" fill="#06060c"/>'
           f'{stars(seed, n, p + 4, p + 4, inner - 8, inner - 8, max(1.4, size / 140), False, band)}')
    if dot:
        dx, dy = p + dot[0] * inner, p + dot[1] * inner
        rr = max(4, size * 0.016)
        out += f'<circle cx="{dx:.0f}" cy="{dy:.0f}" r="{rr:.1f}" fill="#ffd9b8"/>'
        if ring:
            out += (f'<circle cx="{dx:.0f}" cy="{dy:.0f}" r="{rr * 4:.0f}" class="nf sa" stroke-width="{max(3, size / 90):.0f}" opacity="0">'
                    f'{fade(ring_begin, 0.25)}<animate attributeName="r" values="{rr * 4:.0f};{rr * 5:.0f};{rr * 4:.0f}" '
                    f'dur="1s" repeatCount="indefinite"/></circle>')
    return out


def laptop(w: float, h: float, screen: str) -> str:
    """A laptop at (0,0) = top-left of the lid; screen content is in its own coordinates."""
    return (f'{shadow(w / 2, h + 70, w * 0.6, 20)}'
            f'<rect width="{w}" height="{h}" rx="22" fill="url(#metal)" stroke="#fff" stroke-opacity="0.3" stroke-width="4"/>'
            f'<rect x="16" y="16" width="{w - 32}" height="{h - 32}" rx="10" fill="url(#screen)"/>'
            f'<g transform="translate(16 16)">{screen}</g>'
            f'<path d="M-40 {h + 8} h{w + 80} l-30 44 h{-w - 20} z" fill="url(#steel)"/>'
            f'<rect x="{w / 2 - 60}" y="{h + 12}" width="120" height="10" rx="5" fill="#8f8f9a"/>')


def observatory() -> str:
    """A telescope dome at (0,0) = ground centre, about 460 wide, with the slit open and a giant camera."""
    return f"""{shadow(0, 8, 300, 22)}
<rect x="-230" y="-200" width="460" height="208" rx="10" fill="url(#steel)"/>
<rect x="-230" y="-200" width="460" height="24" fill="#000" opacity="0.12"/>
<rect x="-40" y="-110" width="80" height="118" rx="8" fill="#5a5a66"/>
{''.join(f'<rect x="{x}" y="-150" width="44" height="30" rx="6" fill="#20202a"/>' for x in (-180, -110, 66, 136))}
<path d="M-220 -200 a220 220 0 0 1 440 0 z" fill="url(#steel)"/>
<path d="M-60 -200 L-60 -398 a60 30 0 0 1 120 0 L60 -200 z" fill="#0c0c14"/>
<g><animateTransform attributeName="transform" type="rotate" values="-6 0 -210;6 0 -210;-6 0 -210" dur="6s" repeatCount="indefinite"/>
  <rect x="-36" y="-420" width="72" height="230" rx="10" fill="url(#metal)" stroke="#fff" stroke-opacity="0.3" stroke-width="3"/>
  <rect x="-62" y="-470" width="124" height="70" rx="16" class="fa"/>
  <rect x="-48" y="-458" width="96" height="14" rx="7" fill="#fff" opacity="0.45"/>
  <circle cx="0" cy="-418" r="18" fill="#0a0a0a"><animate attributeName="opacity" values="1;0.4;1" dur="1.4s" repeatCount="indefinite"/></circle>
</g>
<path d="M-220 -200 a220 220 0 0 1 160 -212" fill="none" stroke="#fff" stroke-opacity="0.5" stroke-width="6"/>"""


def bug_icon() -> str:
    legs = "".join(f'<line x1="{s * 10}" y1="{y}" x2="{s * 34}" y2="{y + 8}" stroke="#111" stroke-width="6" stroke-linecap="round"/>'
                   for s in (-1, 1) for y in (-12, 2, 16))
    return (f'<circle r="44" fill="{RED}"/>{legs}<ellipse cy="4" rx="18" ry="24" fill="#111"/>'
            f'<circle cy="-24" r="11" fill="#111"/><line x1="0" y1="-16" x2="0" y2="28" stroke="{RED}" stroke-width="3"/>')


def check(r: float = 40) -> str:
    return (f'<circle r="{r}" fill="{GREEN}"/><path d="M{-r * .45:.0f} 0 l{r * .3:.0f} {r * .35:.0f} l{r * .6:.0f} {-r * .7:.0f}" '
            f'fill="none" stroke="#fff" stroke-width="{r * .25:.0f}" stroke-linecap="round" stroke-linejoin="round"/>')


def cross(r: float = 40) -> str:
    return (f'<circle r="{r}" fill="{RED}"/><path d="M{-r * .4:.0f} {-r * .4:.0f} L{r * .4:.0f} {r * .4:.0f} '
            f'M{r * .4:.0f} {-r * .4:.0f} L{-r * .4:.0f} {r * .4:.0f}" stroke="#fff" stroke-width="{r * .25:.0f}" stroke-linecap="round"/>')


QMARK = '<circle r="60" class="fa2"/><text y="38" font-size="110" font-weight="700" text-anchor="middle" style="fill:#0a0a0a">?</text>'

# 1. A small team and an AI found a possible dwarf planet ---------------------------------------
sky_crop = (stars(11, 90, 0, 0, 488, 270, 2.6, False)
            + '<circle cx="300" cy="120" r="6" fill="#ffd9b8"/>'
            + '<circle cx="300" cy="120" r="26" class="nf sa" stroke-width="5"><animate attributeName="opacity" values="1;0.2;1" dur="0.9s" repeatCount="indefinite"/></circle>')
save(SLUG, "hook", f"""
{stars(1, 120, 20, 20, 960, 520)}
{place(120, 130, 1, sun(42))}
<circle cx="640" cy="300" r="190" class="nf sa" stroke-width="6" opacity="0">
  <animate attributeName="opacity" values="0;0.7;0" begin="1s" dur="1.8s" repeatCount="indefinite"/>
  <animate attributeName="r" values="170;230" begin="1s" dur="1.8s" repeatCount="indefinite"/></circle>
{pop(640, 300, place(0, 0, 1.6, planet("h")), 0.3)}
{appear(label(640, 545, "Possible dwarf planet", 48, "fa"), 0.9)}
{place(110, 610, 1, laptop(520, 302, sky_crop))}
""")

# 2. How did a whole world sit unnoticed in old photos for twelve years? ---------------------------
save(SLUG, "question", f"""
<g transform="rotate(-9 330 420)">{place(120, 200, 1, photo("q1", 380, 21))}</g>
<g transform="rotate(8 680 420)">{place(500, 210, 1, photo("q2", 380, 22))}</g>
{bob(place(300, 150, 1, photo("q3", 420, 23, dot=(0.62, 0.4), ring_begin=0.8)), 6, 3.4)}
{pop(160, 150, QMARK, 1.2)}
{pop(860, 200, QMARK, 1.5)}
{badge(500, 880, "12 YEARS UNNOTICED", 1.8)}
""")

# 3. They guessed its path, fifty billion times ----------------------------------------------------
save(SLUG, "answer", f"""
{stars(3, 70, 20, 20, 960, 760)}
{orbits(30, 26, 430, 420, 0.1, 0.07, 0.55)}
{place(430, 420, 1, sun(46))}
{appear('<text x="500" y="910" font-size="140" text-anchor="middle" class="display fa">50 BILLION</text>', 1.2)}
""")

# 4. The Rubin Observatory in Chile, home of the largest camera ever built ------------------------
light = "".join(
    f'<line x1="{x}" y1="{y}" x2="500" y2="340" stroke="#fff" stroke-width="5" stroke-linecap="round" stroke-dasharray="16 22" opacity="0">'
    f'{fade(0.6 + i * 0.2, 0.3, 0.6)}<animate attributeName="stroke-dashoffset" from="76" to="0" dur="0.7s" repeatCount="indefinite"/></line>'
    for i, (x, y) in enumerate(((250, 262), (400, 252), (600, 252), (750, 262))))
save(SLUG, "rubin", f"""
{stars(4, 90, 30, 270, 940, 300)}
{badge(500, 90, "LARGEST CAMERA EVER BUILT", 1.2)}
{label(500, 215, "Rubin Observatory, Chile", 48)}
{shadow(500, 930, 460, 30)}
<path d="M40 930 L200 820 L300 850 L420 790 L500 770 L600 800 L720 830 L820 800 L960 930 Q500 960 40 930 Z" fill="#3a2f4d"/>
<path d="M140 935 L330 860 L500 805 L680 860 L860 935 Q500 955 140 935 Z" fill="#2a2238"/>
{light}
{place(500, 800, 0.95, observatory())}
""")

# 5. Traces of it in a crowded strip of the Milky Way ----------------------------------------------
PX, PY, PS = 110, 60, 780
track = [(0.52, 0.47), (0.545, 0.455), (0.57, 0.44)]
blink = "".join(
    f'<circle cx="{PX + PS * 0.05 + fx * PS * 0.9:.0f}" cy="{PY + PS * 0.05 + fy * PS * 0.9:.0f}" r="9" fill="#ffd9b8" opacity="0">'
    f'<animate attributeName="opacity" values="0;1;1;0" keyTimes="0;0.05;0.3;0.35" begin="{i * 0.8}s" dur="2.4s" repeatCount="indefinite"/></circle>'
    for i, (fx, fy) in enumerate(track))
mx, my = PX + PS * 0.05 + 0.545 * PS * 0.9, PY + PS * 0.05 + 0.455 * PS * 0.9
save(SLUG, "milkyway", f"""
{place(PX, PY, 1, photo("m", PS, 5, n=900, band=True))}
<path d="M{PX + 40} {PY + PS - 40} L{PX + PS - 40} {PY + 40}" stroke="#d9c8ff" stroke-width="170" opacity="0.12" filter="url(#soft)"/>
{blink}
<circle cx="{mx:.0f}" cy="{my:.0f}" r="70" class="nf sa" stroke-width="8" opacity="0" filter="url(#glow)">{fade(1.0, 0.3)}
  <animate attributeName="r" values="70;84;70" dur="1.2s" repeatCount="indefinite"/></circle>
{appear(label(500, 940, "A crowded strip of the Milky Way", 48), 0.5)}
""")

# 6. For a week there was no more proof; it was in no older survey ----------------------------------
frames = "".join(place(50 + k * 310, 200, 1, photo(f"n{k}", 280, 60 + k)) for k in range(3))
crosses = "".join(pop(190 + k * 310, 340, cross(50), 1.0 + k * 0.7) for k in range(3))
lens = ('<circle r="80" fill="#fff" fill-opacity="0.08" stroke="#e6e6ee" stroke-width="16"/>'
        '<line x1="58" y1="58" x2="130" y2="130" stroke="#e6e6ee" stroke-width="26" stroke-linecap="round"/>'
        '<ellipse cx="-26" cy="-30" rx="24" ry="12" fill="#fff" opacity="0.4" transform="rotate(-40 -26 -30)"/>')
save(SLUG, "noproof", f"""
{frames}
<g><animateTransform attributeName="transform" type="translate" values="150 300;150 300;460 300;460 300;770 300;770 300"
  keyTimes="0;0.15;0.35;0.5;0.7;1" dur="2.4s" fill="freeze"/>{lens}</g>
{crosses}
{pop(500, 660, '<rect x="-150" y="-70" width="300" height="140" rx="70" class="fa2"/><text y="26" font-size="76" font-weight="700" text-anchor="middle" style="fill:#0a0a0a">7 DAYS</text>', 0.3)}
{badge(500, 880, "NOT IN ANY OLDER SURVEY", 2.6)}
""")

# 7. A Claude model spotted a bug in their orbit code -----------------------------------------------
code = []
rnd = random.Random(9)
for i in range(9):
    y = 26 + i * 40
    indent = 20 + (i % 3) * 30
    w = rnd.randint(180, 420)
    if i == 5:
        code.append(f'<rect x="0" y="{y - 8}" width="668" height="36" fill="{RED}" opacity="0">{fade(0.7, 0.2, 0.45)}'
                    f'<animate attributeName="fill" from="{RED}" to="{GREEN}" begin="2.2s" dur="0.3s" fill="freeze"/></rect>')
    code.append(f'<rect x="{indent}" y="{y}" width="{w}" height="18" rx="9" class="{"fa" if i % 4 == 0 else "fw"}" opacity="{0.9 if i % 4 == 0 else 0.4}"/>')
    code.append(f'<rect x="{indent + w + 16}" y="{y}" width="{rnd.randint(60, 140)}" height="18" rx="9" class="fa2" opacity="0.6"/>')
save(SLUG, "bug", f"""
{place(150, 150, 1, laptop(700, 440, ''.join(code)))}
{pop(870, 246 + 5 * 40, bug_icon(), 0.9)}
{pop(870, 246 + 5 * 40, check(46), 2.3)}
{appear(label(500, 930, "A bug in the orbit code", 52), 0.5)}
""")

# 8. Each orbit says where the object was on any past night ----------------------------------------
OX, OY, ORX, ORY = 520, 430, 400, 220
foc = OX - math.sqrt(ORX ** 2 - ORY ** 2)
orbit_path = ellipse_d(OX, OY, ORX, ORY)
past = "".join(
    pop(OX + ORX * math.cos(a), OY - ORY * math.sin(a),
        '<circle r="20" fill="#ffd9b8" opacity="0.5"/><circle r="34" class="nf sa" stroke-width="5"/>', 1.0 + k * 0.45)
    for k, a in enumerate((math.radians(d) for d in (40, 80, 120, 160))))
save(SLUG, "predict", f"""
{stars(8, 80, 20, 20, 960, 780)}
<path d="{orbit_path}" class="nf sa" stroke-width="6" stroke-dasharray="18 14" opacity="0.8"/>
{place(foc, OY, 1, sun(50))}
{past}
<g><animateMotion path="{orbit_path}" dur="8s" repeatCount="indefinite"/>{place(0, 0, 0.42, planet("p"))}</g>
{appear(label(500, 880, "Its path tells you where it was", 50), 0.6)}
{appear(label(500, 945, "on any night in the past", 50, "fa"), 1.0)}
""")

# 9. They tested fifty billion orbits against old public telescope images --------------------------
plates = "".join(
    f'<g>{place(85 + k * 220, 670, 1, photo(f"f{k}", 170, 90 + k))}'
    f'<rect x="{85 + k * 220}" y="670" width="170" height="10" class="fa" opacity="0" filter="url(#glow)">'
    f'<animate attributeName="opacity" values="0;1;1;0" begin="{k * 0.3}s" dur="1.2s" repeatCount="indefinite"/>'
    f'<animate attributeName="y" from="670" to="830" begin="{k * 0.3}s" dur="1.2s" repeatCount="indefinite"/></rect></g>'
    for k in range(4))
steps = ["1,000", "1 MILLION", "1 BILLION", "50 BILLION"]
counter = "".join(
    f'<text x="500" y="970" font-size="104" text-anchor="middle" class="display fa" visibility="hidden">{t}'
    f'<set attributeName="visibility" to="visible" begin="{0.3 + i * 0.7}s"/>'
    + (f'<set attributeName="visibility" to="hidden" begin="{1.0 + i * 0.7}s"/>' if i < 3 else '') + '</text>'
    for i, t in enumerate(steps))
save(SLUG, "fanout", f"""
{stars(9, 50, 20, 20, 960, 600)}
{orbits(31, 34, 420, 360, 0.0, 0.06, 0.45, rx=(200, 360), ry=(90, 180), rot=25)}
{place(420, 360, 1, sun(40))}
{plates}
{counter}
""")

# 10. Fifty billion guesses, one hit -----------------------------------------------------------------
hit = ellipse_d(420 + 330 * 0.3, 420, 330, 160)
save(SLUG, "onehit", f"""
{stars(10, 60, 20, 20, 960, 720)}
{orbits(32, 30, 420, 420, 0.0, 0.0, 0.18, rx=(200, 380), ry=(90, 190), rot=28)}
<g transform="rotate(-12 420 420)">
  {draw(hit, 0.6, 1.0, "nf", 12, f'stroke="{GREEN}" filter="url(#glow)"')}
  <g opacity="0">{fade(1.5, 0.3)}<animateMotion path="{hit}" begin="1.5s" dur="6s" repeatCount="indefinite"/>{place(0, 0, 0.36, planet("o"))}</g>
</g>
{place(420, 420, 1, sun(44))}
{badge(500, 880, "ONE HIT", 1.6, "fa")}
""")

# 11. Thirteen old images from 2013 to 2019 ----------------------------------------------------------
tiles = []
rnd = random.Random(13)
for k in range(13):
    row, col = divmod(k, 5)
    n_in_row = 5 if row < 2 else 3
    x0 = 50 + (900 - (n_in_row * 160 + (n_in_row - 1) * 25)) / 2
    x, y = x0 + col * 185, 60 + row * 205
    dot = (0.25 + k * 0.04, 0.6 - k * 0.025)
    tiles.append(appear(place(x, y, 1, photo(f"a{k}", 160, 200 + k, dot=dot, n=26, ring_begin=0.3 + k * 0.14)), 0.1 + k * 0.1))
save(SLUG, "archive", f"""
{''.join(tiles)}
{appear('<text x="500" y="780" font-size="110" text-anchor="middle" class="display fa">2013 - 2019</text>', 1.6)}
{appear(label(500, 880, "13 old images, in public archives", 48), 2.0)}
""")

# 12. An estimated 590 km wide, about twice as far from the Sun as Pluto ----------------------------
SX, SY = 110, 460
arc = lambda r, cls, w, extra="", a=28: (f'<path d="M{SX + r * math.cos(math.radians(-a)):.0f} {SY + r * math.sin(math.radians(-a)):.0f} '
                                   f'A{r} {r} 0 0 1 {SX + r * math.cos(math.radians(a)):.0f} {SY + r * math.sin(math.radians(a)):.0f}" '
                                   f'class="nf {cls}" stroke-width="{w}" {extra}/>')
save(SLUG, "size", f"""
{stars(12, 80, 20, 20, 960, 760)}
{arc(360, "sw", 4, 'stroke-dasharray="12 12" opacity="0.5"', 50)}
{arc(720, "sa", 5, 'stroke-dasharray="16 12" opacity="0.8"')}
{place(SX, SY, 1, sun(70))}
{pop(SX + 360, SY, '<circle r="26" fill="#e8d6c2"/><circle cx="-8" cy="-8" r="9" fill="#fff" opacity="0.5"/>', 0.3)}
{label(SX + 360, SY + 80, "Pluto", 44)}
{pop(SX + 720, SY, place(0, 0, 0.8, planet("s")), 0.8)}
<g opacity="0">{fade(1.3)}
  <line x1="{SX}" y1="{SY + 250}" x2="{SX + 720}" y2="{SY + 250}" class="sa" stroke-width="6"/>
  <line x1="{SX + 360}" y1="{SY + 230}" x2="{SX + 360}" y2="{SY + 270}" class="sw" stroke-width="6"/>
  <line x1="{SX + 720}" y1="{SY + 225}" x2="{SX + 720}" y2="{SY + 275}" class="sa" stroke-width="6"/>
</g>
{badge(500, 880, "2X AS FAR AS PLUTO", 1.6)}
""")

# 13. Sunlight takes nearly eleven hours to get there; one lap takes about 410 years ----------------
ticks = "".join(f'<line x1="0" y1="-92" x2="0" y2="-76" stroke="#222" stroke-width="7" transform="rotate({a})"/>' for a in range(0, 360, 30))
clock = (f'{shadow(0, 140, 110, 14)}<circle r="112" fill="url(#steel)"/><circle r="100" fill="#fff"/>{ticks}'
         f'<line x1="0" y1="0" x2="0" y2="-60" stroke="#111" stroke-width="10" stroke-linecap="round">'
         f'<animateTransform attributeName="transform" type="rotate" from="0" to="330" dur="4s" fill="freeze"/></line>'
         f'<line x1="0" y1="0" x2="0" y2="-82" stroke="{RED}" stroke-width="6" stroke-linecap="round">'
         f'<animateTransform attributeName="transform" type="rotate" from="0" to="3960" dur="4s" fill="freeze"/></line>'
         f'<circle r="10" fill="#111"/>')
save(SLUG, "far", f"""
{stars(14, 80, 20, 20, 960, 560)}
{place(130, 330, 1, sun(80))}
<line x1="230" y1="330" x2="740" y2="330" stroke="{SUN}" stroke-width="5" stroke-dasharray="6 18" opacity="0.4"/>
<g><animateTransform attributeName="transform" type="translate" from="0 0" to="520 0" dur="4s" fill="freeze"/>
  <rect x="220" y="322" width="90" height="16" rx="8" fill="{SUN}" filter="url(#glow)"/></g>
{place(830, 330, 0.75, planet("f"))}
{place(500, 680, 1, clock)}
{appear(label(500, 900, "Nearly 11 hours for sunlight", 50, "fa"), 0.4)}
""")

# 14. It wasn't hiding in the sky, it was hiding in old photos -------------------------------------
save(SLUG, "payoff", f"""
{place(170, 70, 1, photo("z", 660, 77, dot=(0.62, 0.42), n=160, ring_begin=0.4))}
{draw(f"M{170 + 40} {70 + 560} Q{170 + 330} {70 + 420} {170 + 33 + 0.62 * 594:.0f} {70 + 33 + 0.42 * 594:.0f} T{170 + 640} {70 + 80}", 0.8, 1.4, "nf sa", 6)}
{pop(800, 150, place(0, 0, 0.75, planet("z")), 1.6)}
{badge(500, 880, "HIDING IN OLD PHOTOS", 2.0)}
""")
