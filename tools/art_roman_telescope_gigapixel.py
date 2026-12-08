"""Illustrations for the 'roman-telescope-gigapixel' video. Run:  python tools/art_roman_telescope_gigapixel.py

Objects (Roman telescope, Hubble, mirror, the 18-detector camera, galaxy-core picture, nebula, moon,
Falcon Heavy) are drawn once in their own coordinates and placed with translate+scale.
"""
import math
import random

from artlib import appear, badge, bob, draw, fade, label, pop, save, shadow

SLUG = "roman-telescope-gigapixel"
GOLD = "#ffc93c"
RED = "#ff4d4d"


def place(x: float, y: float, s: float, inner: str) -> str:
    return f'<g transform="translate({x} {y}) scale({s})">{inner}</g>'


# ---------------------------------------------------------------- shared paint -------------------
def paints(u: str) -> str:
    """Per-scene gradients (ids prefixed with u so scenes never clash)."""
    return f"""<defs>
<linearGradient id="{u}gold" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#ffe08a"/><stop offset="0.5" stop-color="#e3a42c"/><stop offset="1" stop-color="#9c6512"/></linearGradient>
<linearGradient id="{u}cell" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#2d3f9c"/><stop offset="1" stop-color="#121a4d"/></linearGradient>
<linearGradient id="{u}foil" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#8d8d99"/><stop offset="0.35" stop-color="#f4f4f8"/><stop offset="1" stop-color="#9a9aa8"/></linearGradient>
<radialGradient id="{u}mir" cx="0.4" cy="0.35" r="0.75"><stop offset="0" stop-color="#ffffff"/><stop offset="0.35" stop-color="#c9d4ff"/><stop offset="1" stop-color="#4b4f7a"/></radialGradient>
<linearGradient id="{u}det" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#3a2f7a"/><stop offset="1" stop-color="#100c2a"/></linearGradient>
<pattern id="{u}px" width="10" height="10" patternUnits="userSpaceOnUse"><rect width="10" height="10" fill="none" stroke="#b6a8ff" stroke-opacity="0.18" stroke-width="1"/></pattern>
<radialGradient id="{u}band" cx="0.5" cy="0.5" r="0.5"><stop offset="0" stop-color="#fff2c4"/><stop offset="0.25" stop-color="#ffc25a"/><stop offset="0.6" stop-color="#b8541f" stop-opacity="0.55"/><stop offset="1" stop-color="#2a0f20" stop-opacity="0"/></radialGradient>
<radialGradient id="{u}moon" cx="0.38" cy="0.35" r="0.7"><stop offset="0" stop-color="#f3f1ea"/><stop offset="1" stop-color="#8e8b84"/></radialGradient>
<linearGradient id="{u}flame" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ffffff"/><stop offset="0.3" stop-color="#ffe45c"/><stop offset="1" stop-color="#ff6a1a" stop-opacity="0"/></linearGradient>
<filter id="{u}blur" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="28"/></filter>
<filter id="{u}blur2" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="6"/></filter>
</defs>"""


def stars(seed: int, n: int, x0: float, y0: float, x1: float, y1: float, rmax: float = 3.0,
          twinkle: float = 0.12, band: float | None = None) -> str:
    """Random stars. With `band` (a spread in px) they crowd around the horizontal middle line."""
    rnd = random.Random(seed)
    cols = ("#ffffff", "#d6e4ff", "#ffe6b3", "#ffd0a0")
    out = []
    my = (y0 + y1) / 2
    for _ in range(n):
        x = rnd.uniform(x0, x1)
        y = rnd.gauss(my, band) if band else rnd.uniform(y0, y1)
        if not y0 <= y <= y1:
            continue
        r = 0.6 + rnd.random() ** 3 * rmax
        c = rnd.choice(cols)
        tw = ""
        if rnd.random() < twinkle:
            tw = (f'<animate attributeName="opacity" values="1;0.25;1" begin="{rnd.uniform(0, 2):.2f}s" '
                  f'dur="{rnd.uniform(1.2, 2.4):.2f}s" repeatCount="indefinite"/>')
        out.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r:.1f}" fill="{c}">{tw}</circle>')
    return "".join(out)


def core_image(u: str, x: float, y: float, w: float, h: float, seed: int = 3, n: int = 900) -> str:
    """Roman's picture of the Milky Way's crowded centre: a glowing band of stars with dark dust lanes."""
    cy = y + h / 2
    dust = "".join(
        f'<path d="M{x - 40} {cy + dy} C{x + w * 0.25} {cy + dy - 40} {x + w * 0.55} {cy + dy + 50} {x + w + 40} {cy + dy - 10}" '
        f'fill="none" stroke="#14060e" stroke-width="{sw}" opacity="0.75" filter="url(#{u}blur2)"/>'
        for dy, sw in ((-30, 26), (22, 18), (60, 12)))
    return f"""<clipPath id="{u}ci"><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="18"/></clipPath>
<g clip-path="url(#{u}ci)">
<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="#08040c"/>
<ellipse cx="{x + w / 2}" cy="{cy}" rx="{w * 0.62}" ry="{h * 0.34}" fill="url(#{u}band)"/>
<ellipse cx="{x + w / 2}" cy="{cy}" rx="{w * 0.16}" ry="{h * 0.2}" fill="#fff4d0" opacity="0.55" filter="url(#{u}blur)"/>
{dust}
{stars(seed, n, x, y, x + w, y + h, 2.6, 0.05, band=h * 0.22)}
{stars(seed + 1, n // 4, x, y, x + w, y + h, 2.0, 0.1)}
</g>"""


def nebula(u: str, x: float, y: float, w: float, h: float) -> str:
    """The Carina Nebula: glowing gas clouds, dark dust pillars and young stars."""
    blobs = "".join(
        f'<ellipse cx="{x + fx * w:.0f}" cy="{y + fy * h:.0f}" rx="{rx * w:.0f}" ry="{ry * h:.0f}" fill="{c}" opacity="{o}" filter="url(#{u}blur)"/>'
        for fx, fy, rx, ry, c, o in ((0.3, 0.45, 0.35, 0.4, "#d0367a", 0.85), (0.65, 0.35, 0.3, 0.35, "#ff8a3d", 0.8),
                                     (0.55, 0.7, 0.35, 0.3, "#2fb6c8", 0.65), (0.8, 0.65, 0.2, 0.3, "#8f7cff", 0.7),
                                     (0.45, 0.4, 0.15, 0.18, "#ffe3a0", 0.9)))
    pillars = (f'<path d="M{x + w * 0.12} {y + h} C{x + w * 0.16} {y + h * 0.7} {x + w * 0.22} {y + h * 0.62} {x + w * 0.27} {y + h * 0.55} '
               f'C{x + w * 0.3} {y + h * 0.62} {x + w * 0.31} {y + h * 0.8} {x + w * 0.42} {y + h} Z" fill="#1a0810" opacity="0.9" filter="url(#{u}blur2)"/>'
               f'<path d="M{x + w * 0.6} {y + h} C{x + w * 0.64} {y + h * 0.78} {x + w * 0.7} {y + h * 0.7} {x + w * 0.72} {y + h * 0.6} '
               f'C{x + w * 0.76} {y + h * 0.7} {x + w * 0.8} {y + h * 0.82} {x + w * 0.9} {y + h} Z" fill="#1a0810" opacity="0.85" filter="url(#{u}blur2)"/>')
    return f"""<clipPath id="{u}nb"><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="18"/></clipPath>
<g clip-path="url(#{u}nb)">
<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="#0a0410"/>
{blobs}{pillars}
{stars(11, 420, x, y, x + w, y + h, 3.4, 0.12)}
</g>"""


# ---------------------------------------------------------------- the telescopes -----------------
def roman(u: str, glow: bool = False) -> str:
    """Roman at (0,0): slanted silver barrel with an open lid, solar-panel sunshade, gold instrument
    carrier (the camera lives here) and a dish antenna. About x -30..400, y -115..580."""
    cells = "".join(f'<line x1="-30" y1="{y}" x2="70" y2="{y - 30}" stroke="#8fa6ff" stroke-opacity="0.35" stroke-width="2"/>'
                    for y in range(225, 431, 34))
    cells += "".join(f'<line x1="{x}" y1="{190 - (x + 30) * 0.3:.0f}" x2="{x}" y2="{430 - (x + 30) * 0.3:.0f}" stroke="#8fa6ff" stroke-opacity="0.35" stroke-width="2"/>'
                     for x in (3, 36))
    crinkle = "".join(f'<path d="M{60 + i * 32} 410 l10 26 l-8 22 l12 24" fill="none" stroke="#fff" stroke-opacity="0.35" stroke-width="3"/>'
                      for i in range(8))
    cam = ""
    if glow:
        cam = (f'<rect x="130" y="425" width="100" height="44" rx="8" class="fa" filter="url(#glow)">'
               f'<animate attributeName="opacity" values="0.55;1;0.55" dur="1.1s" repeatCount="indefinite"/></rect>')
    return f"""{shadow(180, 600, 210, 22)}
<path d="M-30 190 L70 160 L70 400 L-30 430 Z" fill="url(#{u}cell)" stroke="#c9d4ff" stroke-opacity="0.5" stroke-width="3"/>{cells}
<path d="M70 140 L290 90 L290 400 L70 400 Z" fill="url(#{u}foil)" stroke="#fff" stroke-opacity="0.4" stroke-width="3"/>
<line x1="70" y1="220" x2="290" y2="220" stroke="#000" stroke-opacity="0.18" stroke-width="5"/>
<line x1="70" y1="310" x2="290" y2="310" stroke="#000" stroke-opacity="0.18" stroke-width="5"/>
<rect x="98" y="140" width="22" height="255" fill="#fff" opacity="0.45"/>
<ellipse cx="180" cy="115" rx="112" ry="24" transform="rotate(-12.8 180 115)" fill="#07070c" stroke="#d6d6de" stroke-width="4"/>
<path d="M120 126 q60 -22 120 -26" fill="none" class="sa" stroke-width="4" opacity="0.7"/>
<g transform="rotate(118 290 90)"><rect x="60" y="82" width="230" height="16" rx="8" fill="url(#steel)"/></g>
<circle cx="290" cy="90" r="9" fill="#8d8d99"/>
<rect x="50" y="400" width="260" height="92" rx="10" fill="url(#{u}gold)"/>{crinkle}{cam}
<rect x="80" y="492" width="200" height="60" rx="8" fill="url(#metal)" stroke="#fff" stroke-opacity="0.25" stroke-width="3"/>
<circle cx="110" cy="522" r="7" class="fa"><animate attributeName="opacity" values="1;0.2;1" dur="0.9s" repeatCount="indefinite"/></circle>
<path d="M110 552 h30 l-6 22 h-18 z M220 552 h30 l-6 22 h-18 z" fill="#55555f"/>
<line x1="280" y1="500" x2="345" y2="540" stroke="#c9c9d3" stroke-width="8"/>
<g transform="rotate(-35 365 540)"><path d="M325 540 q40 40 80 0 z" fill="url(#steel)"/><line x1="365" y1="555" x2="365" y2="520" stroke="#c9c9d3" stroke-width="4"/></g>"""


def hubble(u: str) -> str:
    """Hubble at (0,0): a long silver foil tube with an open door and two long solar wings.
    About x -40..400, y -10..570."""
    cells = lambda x0: "".join(f'<line x1="{x0}" y1="{y}" x2="{x0 + 90}" y2="{y}" stroke="#8fa6ff" stroke-opacity="0.35" stroke-width="2"/>'
                               for y in range(220, 470, 30))
    return f"""{shadow(180, 590, 190, 20)}
<line x1="50" y1="330" x2="110" y2="330" stroke="#c9c9d3" stroke-width="8"/>
<line x1="250" y1="330" x2="310" y2="330" stroke="#c9c9d3" stroke-width="8"/>
<rect x="-40" y="190" width="90" height="290" rx="4" fill="url(#{u}cell)" stroke="#c9d4ff" stroke-opacity="0.5" stroke-width="3"/>{cells(-40)}
<rect x="310" y="190" width="90" height="290" rx="4" fill="url(#{u}cell)" stroke="#c9d4ff" stroke-opacity="0.5" stroke-width="3"/>{cells(310)}
<rect x="105" y="110" width="150" height="270" rx="16" fill="url(#{u}foil)" stroke="#fff" stroke-opacity="0.4" stroke-width="3"/>
<rect x="92" y="370" width="176" height="180" rx="14" fill="url(#{u}foil)" stroke="#fff" stroke-opacity="0.4" stroke-width="3"/>
{''.join(f'<line x1="92" y1="{y}" x2="268" y2="{y}" stroke="#000" stroke-opacity="0.2" stroke-width="4"/>' for y in (420, 470, 520))}
<rect x="125" y="120" width="18" height="250" fill="#fff" opacity="0.45"/>
<ellipse cx="180" cy="112" rx="75" ry="16" fill="#07070c" stroke="#d6d6de" stroke-width="4"/>
<g transform="rotate(115 255 112)"><rect x="105" y="105" width="150" height="14" rx="7" fill="url(#steel)"/></g>
<circle cx="255" cy="112" r="8" fill="#8d8d99"/>"""


def mirror(u: str, cx: float, cy: float, r: float, begin: float = 0.6) -> str:
    """A round primary mirror in its metal ring, with a central hole and a moving reflection."""
    return f"""{shadow(cx, cy + r + 30, r * 0.95, 20)}
<circle cx="{cx}" cy="{cy}" r="{r + 18}" fill="url(#metal)" stroke="#fff" stroke-opacity="0.3" stroke-width="4"/>
<clipPath id="{u}m{cx:.0f}"><circle cx="{cx}" cy="{cy}" r="{r}"/></clipPath>
<circle cx="{cx}" cy="{cy}" r="{r}" fill="url(#{u}mir)"/>
<g clip-path="url(#{u}m{cx:.0f})"><rect x="{cx - r * 2}" y="{cy - r * 1.5}" width="{r * 0.4}" height="{r * 3}" fill="#fff" opacity="0.55" transform="rotate(25 {cx} {cy})">
<animateTransform attributeName="transform" type="translate" values="0 0;{r * 3.2} 0" begin="{begin}s" dur="2.2s" repeatCount="indefinite" additive="sum"/></rect></g>
<circle cx="{cx}" cy="{cy}" r="{r * 0.17}" fill="#07070c" stroke="#8d8d99" stroke-width="4"/>"""


# Roman's camera: 18 detectors in six columns of three, outer columns set lower (a shallow arc)
COL_DY = (44, 16, 0, 0, 16, 44)


def detector_layout(d: float, gap: float):
    for c in range(6):
        for r in range(3):
            yield c, r, c * (d + gap), r * (d + gap) + COL_DY[c] * d / 110


def camera(u: str, d: float = 110, gap: float = 14, begin: float = 0.3, step: float = 0.11) -> str:
    """The Wide Field Instrument's focal plane at (0,0): 18 square detectors on a metal plate."""
    W = 6 * (d + gap) - gap
    H = 3 * (d + gap) - gap + 44 * d / 110
    out = [f'{shadow(W / 2, H + 50, W * 0.55, 20)}'
           f'<rect x="-30" y="-30" width="{W + 60}" height="{H + 60}" rx="26" fill="url(#metal)" stroke="#fff" stroke-opacity="0.3" stroke-width="4"/>'
           f'<rect x="-14" y="-14" width="{W + 28}" height="{H + 28}" rx="16" fill="url(#{u}gold)" opacity="0.35"/>']
    order = sorted(detector_layout(d, gap), key=lambda t: (t[0] + t[1]))
    for i, (c, r, x, y) in enumerate(order):
        b = begin + i * step
        out.append(
            f'<g opacity="0">{fade(b, 0.15)}'
            f'<rect x="{x:.0f}" y="{y:.0f}" width="{d}" height="{d}" rx="6" fill="url(#{u}det)" stroke="{GOLD}" stroke-width="3"/>'
            f'<rect x="{x + 6:.0f}" y="{y + 6:.0f}" width="{d - 12}" height="{d - 12}" fill="url(#{u}px)"/>'
            f'<rect x="{x:.0f}" y="{y:.0f}" width="{d}" height="{d}" rx="6" class="fa" opacity="0">'
            f'<animate attributeName="opacity" values="0;0.55;0" begin="{b}s" dur="0.5s" fill="freeze"/>'
            f'<animate attributeName="opacity" values="0;0.35;0" begin="{begin + 2.6 + (c * 0.12):.2f}s" dur="0.8s" repeatCount="indefinite"/></rect>'
            f'<path d="M{x + 10:.0f} {y + 14:.0f} l{d * 0.35:.0f} 0" stroke="#fff" stroke-opacity="0.4" stroke-width="4" stroke-linecap="round"/></g>')
    return "".join(out)


def footprint(d: float, gap: float, cls: str = "sa", fill_op: float = 0.12, begin: float = 0.8) -> str:
    """Outline of Roman's 18-detector view on the sky, at (0,0)."""
    out = []
    for i, (c, r, x, y) in enumerate(detector_layout(d, gap)):
        out.append(f'<rect x="{x:.0f}" y="{y:.0f}" width="{d:.0f}" height="{d:.0f}" class="{"f" + cls[1:]}" '
                   f'fill-opacity="{fill_op}" opacity="0">{fade(begin + i * 0.05, 0.2)}</rect>'
                   f'<rect x="{x:.0f}" y="{y:.0f}" width="{d:.0f}" height="{d:.0f}" class="nf {cls}" stroke-width="5" opacity="0">'
                   f'{fade(begin + i * 0.05, 0.2)}</rect>')
    return "".join(out)


def moon(u: str, cx: float, cy: float, r: float) -> str:
    craters = "".join(f'<circle cx="{cx + fx * r:.0f}" cy="{cy + fy * r:.0f}" r="{fr * r:.0f}" fill="#6f6c66" opacity="0.45"/>'
                      for fx, fy, fr in ((-0.3, -0.2, 0.22), (0.25, 0.1, 0.16), (-0.1, 0.4, 0.13), (0.4, -0.35, 0.1), (-0.5, 0.25, 0.09)))
    return f'<circle cx="{cx}" cy="{cy}" r="{r + 20}" fill="#fff" opacity="0.12" filter="url(#soft)"/><circle cx="{cx}" cy="{cy}" r="{r}" fill="url(#{u}moon)"/>{craters}'


def spiral(cx: float, cy: float, s: float, rot: float, col: str) -> str:
    arms = "".join(
        f'<path d="M0 0 C{30 * k} {-10 * k} {50 * k} {20 * k} {38 * k} {44 * k} C{24 * k} {66 * k} {-20 * k} {64 * k} {-40 * k} {40 * k}" '
        f'fill="none" stroke="{col}" stroke-width="7" stroke-linecap="round" opacity="0.8"/>' for k in (1, -1))
    return (f'<g transform="translate({cx} {cy}) rotate({rot}) scale({s} {s * 0.55})">'
            f'<circle r="70" fill="{col}" opacity="0.25" filter="url(#soft)"/>{arms}'
            f'<circle r="14" fill="#fff8e0"/></g>')


def falcon_heavy(u: str) -> str:
    """Falcon Heavy at (0,0) = base centre: three white cores, the middle one carrying the fairing."""
    def core(x: float, top: float, nose: bool) -> str:
        cap = (f'<path d="M{x} {top} q30 -50 60 0 z" fill="#e9e9ef"/>' if nose else '')
        return (f'<rect x="{x}" y="{top}" width="60" height="{-top}" fill="url(#steel)"/>{cap}'
                f'<rect x="{x}" y="{top + 30}" width="60" height="26" fill="#1e1e25"/>'
                f'<rect x="{x}" y="-40" width="60" height="40" fill="#2a2a33"/>'
                f'<rect x="{x + 8}" y="{top + 10}" width="10" height="{-top - 60}" fill="#fff" opacity="0.6"/>')
    flames = "".join(
        f'<path d="M{x} 0 q30 150 60 0 z" fill="url(#{u}flame)">'
        f'<animateTransform attributeName="transform" type="scale" values="1 1;1 1.25;1 0.9;1 1" dur="0.3s" repeatCount="indefinite" additive="sum"/></path>'
        for x in (-90, -30, 30))
    fairing = ('<path d="M-38 -470 h76 v-60 q-38 -110 -76 0 z" fill="#f4f4f8"/>'
               '<line x1="0" y1="-470" x2="0" y2="-600" stroke="#000" stroke-opacity="0.15" stroke-width="3"/>')
    return (f'<g transform="translate(0 -4)">{flames}</g>'
            f'{core(-90, -330, True)}{core(30, -330, True)}{core(-30, -470, False)}{fairing}'
            f'<text x="0" y="-150" font-size="34" font-weight="700" text-anchor="middle" transform="rotate(-90 0 -150)" style="fill:#1e1e25">SPACEX</text>')


def bracket(x0: float, x1: float, y: float, begin: float) -> str:
    return draw(f"M{x0} {y - 16} v16 H{x1} v-16", begin, 0.5, "nf sw", 6)


# ================================================================= SCENES =========================

# 1. Hook: a ten-billion-pixel picture of the galaxy's centre, caught by Roman -------------------
u = "a"
tiles = "".join(f'<line x1="{60 + i * 880 / 7:.0f}" y1="120" x2="{60 + i * 880 / 7:.0f}" y2="500" stroke="#fff" stroke-opacity="0.35" stroke-width="2" opacity="0">{fade(0.6 + i * 0.08, 0.3)}</line>' for i in range(1, 7))
tiles += "".join(f'<line x1="60" y1="{120 + j * 95}" x2="940" y2="{120 + j * 95}" stroke="#fff" stroke-opacity="0.35" stroke-width="2" opacity="0">{fade(0.6 + j * 0.1, 0.3)}</line>' for j in range(1, 4))
save(SLUG, "hero", f"""{paints(u)}
<g><animateTransform attributeName="transform" type="scale" values="1;1.04" dur="6s" fill="freeze"/>
{core_image(u, 60, 120, 880, 380)}
<g opacity="1"><animate attributeName="opacity" values="1;0" begin="2.2s" dur="0.6s" fill="freeze"/>{tiles}</g>
</g>
<rect x="60" y="120" width="880" height="380" rx="18" fill="none" stroke="#fff" stroke-opacity="0.5" stroke-width="4"/>
<path d="M300 500 L700 500 L520 610 L470 610 Z" class="fa" opacity="0.18"><animate attributeName="opacity" values="0.08;0.3;0.08" dur="1.6s" repeatCount="indefinite"/></path>
{place(420, 570, 0.4, roman(u))}
{badge(500, 900, "10 GIGAPIXELS", 1.4)}
""")

# 2. So how does a Hubble-sized mirror see so much more? ---------------------------------------------
u = "b"
save(SLUG, "question", f"""{paints(u)}
<path d="M168 520 L192 520 L205 205 L155 205 Z" fill="#fff" opacity="0.12"/>
<rect x="150" y="170" width="60" height="50" rx="4" fill="#0a0410" stroke="#fff" stroke-width="4"/>
{stars(5, 10, 152, 172, 208, 218, 2.0, 0.3)}
<path d="M700 520 L760 520 L900 300 L560 300 Z" class="fa" opacity="0"><animate attributeName="opacity" from="0" to="0.18" begin="0.5s" dur="0.6s" fill="freeze"/></path>
<g opacity="0">{fade(0.6, 0.5)}{nebula(u, 540, 110, 380, 200)}<rect x="540" y="110" width="380" height="200" rx="18" class="nf sa" stroke-width="5"/></g>
{place(90, 470, 0.5, hubble(u))}
{place(640, 470, 0.5, roman(u))}
{pop(380, 380, '<circle r="80" class="fa2"/><text y="50" font-size="150" font-weight="700" text-anchor="middle" style="fill:#0a0a0a">?</text>', 1.2)}
{appear(label(180, 830, "Hubble", 46), 0.2)}
{appear(label(735, 830, "Roman", 46, "fa"), 0.4)}
""")

# 3. It's not the mirror. It's the camera. (cut-away of Roman) ------------------------------------
u = "c"
rays = "".join(
    draw(f"M{x} 90 V560 L500 210 V640", 0.3 + k * 0.15, 1.2, "nf sa2", 5, 'opacity="0.9"')
    for k, x in enumerate((370, 630)))
save(SLUG, "camera", f"""{paints(u)}
{shadow(500, 800, 300, 24)}
<path d="M300 100 L700 100 L700 600 L300 600 Z" fill="url(#{u}foil)" opacity="0.25" stroke="#fff" stroke-opacity="0.6" stroke-width="5"/>
<rect x="300" y="100" width="22" height="500" fill="url(#{u}foil)"/><rect x="678" y="100" width="22" height="500" fill="url(#{u}foil)"/>
<path d="M330 560 Q500 520 670 560 L670 590 Q500 550 330 590 Z" fill="url(#{u}mir)" stroke="#fff" stroke-width="3"/>
<rect x="470" y="530" width="60" height="70" fill="#07070c"/>
<line x1="330" y1="210" x2="465" y2="210" stroke="#c9c9d3" stroke-width="6"/><line x1="535" y1="210" x2="670" y2="210" stroke="#c9c9d3" stroke-width="6"/>
<path d="M460 200 Q500 225 540 200 L540 190 L460 190 Z" fill="url(#{u}mir)"/>
{rays}
<g opacity="1"><animate attributeName="opacity" from="1" to="0.35" begin="1.6s" dur="0.4s" fill="freeze"/>
<text x="760" y="585" font-size="44" class="fw">Mirror</text></g>
{draw("M755 570 L905 570", 1.6, 0.3, "nf sw", 6)}
<rect x="330" y="600" width="340" height="170" rx="14" fill="url(#{u}gold)"/>
{''.join(f'<path d="M{350 + i * 40} 610 l10 30 l-8 26 l12 30 l-6 40" fill="none" stroke="#fff" stroke-opacity="0.35" stroke-width="3"/>' for i in range(8))}
<rect x="410" y="640" width="180" height="90" rx="10" fill="url(#{u}det)" stroke="{GOLD}" stroke-width="4"/>
<rect x="410" y="640" width="180" height="90" rx="10" class="fa" opacity="0" filter="url(#glow)">
<animate attributeName="opacity" values="0;0.9;0.5;0.9" keyTimes="0;0.3;0.65;1" begin="1.9s" dur="1.2s" fill="freeze"/></rect>
{badge(500, 900, "THE CAMERA", 2.0)}
""")

# 4. Launched in August on a Falcon Heavy ----------------------------------------------------------
u = "d"
smoke = "".join(
    f'<g transform="translate({500 + dx} {690 - r * 0.3:.0f})"><g opacity="0">'
    f'<animate attributeName="opacity" values="0;0.95;0.8" begin="{0.1 + k * 0.1:.2f}s" dur="1.2s" fill="freeze"/>'
    f'<animateTransform attributeName="transform" type="scale" values="0.3;1;1.12" keyTimes="0;0.4;1" begin="{0.1 + k * 0.1:.2f}s" dur="4s" fill="freeze"/>'
    f'<circle r="{r}" fill="#b9b5c4"/><circle cx="{-r * 0.2:.0f}" cy="{-r * 0.25:.0f}" r="{r * 0.75:.0f}" fill="#e8e5ee"/>'
    f'<circle cx="{-r * 0.35:.0f}" cy="{-r * 0.4:.0f}" r="{r * 0.3:.0f}" fill="#fff" opacity="0.7"/></g></g>'
    for k, (dx, r) in enumerate(((-330, 42), (330, 42), (-250, 58), (250, 58), (-160, 66), (160, 66), (-75, 62), (75, 62), (0, 56))))
tower = ("".join(f'<line x1="300" y1="{y}" x2="350" y2="{y + 40}" stroke="#7a7a88" stroke-width="4"/>' for y in range(170, 640, 40))
         + '<rect x="296" y="160" width="8" height="520" fill="#8d8d99"/><rect x="346" y="160" width="8" height="520" fill="#8d8d99"/>'
         + '<rect x="350" y="250" width="60" height="10" fill="#8d8d99"/>')
save(SLUG, "launch", f"""{paints(u)}
{stars(21, 120, 20, 20, 980, 600, 2.4, 0.3)}
{shadow(500, 740, 380, 24)}
{tower}
<rect x="250" y="680" width="500" height="44" rx="8" fill="url(#metal)" stroke="#fff" stroke-opacity="0.2" stroke-width="3"/>
<g><animateTransform attributeName="transform" type="translate" values="0 0;0 -8;0 -110" keyTimes="0;0.25;1" dur="5s" fill="freeze"/>
{place(500, 670, 0.85, falcon_heavy(u))}
</g>
{smoke}
{appear(label(500, 885, "Falcon Heavy, August 30", 48), 0.6)}
""")

# 5. Its mirror is 2.4 m wide, the same as Hubble's ----------------------------------------------
u = "e"
save(SLUG, "mirror", f"""{paints(u)}
{mirror(u, 250, 400, 170, 0.6)}
{mirror(u, 750, 400, 170, 1.0)}
{bracket(80, 420, 660, 0.5)}
{bracket(580, 920, 660, 0.8)}
<text x="500" y="440" font-size="120" text-anchor="middle" class="display fa2" opacity="0">{fade(1.2)}=</text>
{appear(label(250, 730, "Hubble", 46), 0.3)}
{appear(label(750, 730, "Roman", 46, "fa"), 0.5)}
{badge(500, 890, "BOTH 2.4 METRES", 1.5)}
""")

# 6. A 300-megapixel camera built from 18 detectors -----------------------------------------------
u = "f"
save(SLUG, "detectors", f"""{paints(u)}
{place(128, 180, 1.0, camera(u))}
<text x="500" y="780" font-size="104" text-anchor="middle" class="display fa" opacity="0">{fade(2.4)}300 MEGAPIXELS</text>
{appear(label(500, 885, "18 infrared detectors", 46), 2.8)}
""")

# 7. Each shot covers more sky than the full Moon, about 100x Hubble's view -----------------------
u = "g"
FD, FG = 88, 10
fw = 6 * (FD + FG) - FG
save(SLUG, "fov", f"""{paints(u)}
<rect x="40" y="110" width="920" height="680" rx="26" fill="#05030a" stroke="#fff" stroke-opacity="0.15" stroke-width="3"/>
{stars(31, 260, 50, 120, 950, 780, 2.6, 0.2)}
{moon(u, 450, 440, 150)}
{place(450 - fw / 2, 290, 1.0, footprint(FD, FG, "sa", 0.14, 0.8))}
<rect x="816" y="656" width="36" height="36" class="nf sa2" stroke-width="5" opacity="0">{fade(2.2, 0.2)}</rect>
<rect x="816" y="656" width="36" height="36" class="fa2" opacity="0"><animate attributeName="opacity" values="0;0.8;0.3" begin="2.2s" dur="0.8s" fill="freeze"/></rect>
{appear(label(834, 740, "Hubble", 40, "fa2"), 2.4)}
{appear(label(500, 885, "One Roman shot covers the Moon", 46), 1.6)}
""")

# 8. But here's the part most people miss: it's just as sharp as Hubble --------------------------
u = "h"
lens_in = (f'<rect x="200" y="130" width="640" height="620" fill="#07050f"/>'
           + spiral(430, 340, 1.5, 20, "#8f7cff") + spiral(650, 520, 1.1, -30, "#ffb36b") + spiral(400, 600, 0.8, 60, "#7fd4ff")
           + stars(41, 160, 200, 130, 840, 750, 3.6, 0.25))
save(SLUG, "sharp", f"""{paints(u)}
<g filter="url(#{u}blur2)" opacity="0.6">{stars(42, 260, 30, 100, 970, 800, 3.0, 0)}
{spiral(180, 220, 0.5, 10, "#8f7cff")}{spiral(850, 700, 0.5, 40, "#ffb36b")}{spiral(860, 200, 0.4, -20, "#7fd4ff")}</g>
<g><animateTransform attributeName="transform" type="translate" values="-30 10;20 -10;-30 10" dur="5s" repeatCount="indefinite"/>
<clipPath id="{u}lens"><circle cx="520" cy="440" r="250"/></clipPath>
{shadow(560, 790, 260, 24, 0.4)}
<line x1="700" y1="620" x2="860" y2="780" stroke="#2b2b33" stroke-width="56" stroke-linecap="round"/>
<line x1="700" y1="620" x2="860" y2="780" stroke="url(#metal)" stroke-width="40" stroke-linecap="round"/>
<g clip-path="url(#{u}lens)">{lens_in}</g>
<circle cx="520" cy="440" r="250" fill="none" stroke="url(#steel)" stroke-width="26"/>
<path d="M360 300 q60 -80 160 -90" fill="none" stroke="#fff" stroke-width="12" stroke-linecap="round" opacity="0.35"/>
</g>
{badge(500, 905, "AS SHARP AS HUBBLE", 1.2)}
""")

# 9. Carina Nebula: over a billion pixels in nine hours --------------------------------------------
u = "i"
save(SLUG, "carina", f"""{paints(u)}
<clipPath id="{u}wipe"><rect x="60" y="110" width="0" height="480"><animate attributeName="width" from="0" to="880" begin="0.2s" dur="2.4s" fill="freeze"/></rect></clipPath>
<rect x="60" y="110" width="880" height="480" rx="18" fill="#0a0410"/>
<g clip-path="url(#{u}wipe)">{nebula(u, 60, 110, 880, 480)}</g>
<rect x="60" y="110" width="12" height="480" class="fa" filter="url(#glow)"><animate attributeName="x" from="60" to="930" begin="0.2s" dur="2.4s" fill="freeze"/><animate attributeName="opacity" values="1;1;0" keyTimes="0;0.9;1" begin="0.2s" dur="2.6s" fill="freeze"/></rect>
<rect x="60" y="110" width="880" height="480" rx="18" fill="none" stroke="#fff" stroke-opacity="0.5" stroke-width="4"/>
{shadow(250, 820, 110, 14, 0.5)}
<circle cx="250" cy="725" r="92" fill="url(#steel)"/><circle cx="250" cy="725" r="78" fill="#fdfdff"/>
{''.join(f'<line x1="{250 + 64 * math.sin(a * math.pi / 6):.1f}" y1="{725 - 64 * math.cos(a * math.pi / 6):.1f}" x2="{250 + 72 * math.sin(a * math.pi / 6):.1f}" y2="{725 - 72 * math.cos(a * math.pi / 6):.1f}" stroke="#222" stroke-width="5"/>' for a in range(12))}
<line x1="250" y1="725" x2="250" y2="672" stroke="#222" stroke-width="7" stroke-linecap="round"><animateTransform attributeName="transform" type="rotate" from="0 250 725" to="270 250 725" dur="2.6s" fill="freeze"/></line>
<line x1="250" y1="725" x2="250" y2="660" class="sa" stroke-width="5" stroke-linecap="round"><animateTransform attributeName="transform" type="rotate" from="0 250 725" to="3240 250 725" dur="2.6s" fill="freeze"/></line>
<circle cx="250" cy="725" r="9" fill="#222"/>
<text x="640" y="770" font-size="140" text-anchor="middle" class="display fa2" opacity="0">{fade(2.4)}9 HOURS</text>
""")

# 10. Older telescopes: more than a month -----------------------------------------------------------
u = "j"
pages = "".join(
    f'<g opacity="0">{fade(0.3 + i * 0.09, 0.05)}<rect x="560" y="290" width="340" height="300" rx="10" fill="url(#paper)"/>'
    f'<text x="730" y="510" font-size="170" text-anchor="middle" class="display" style="fill:#1a1a22">{i + 1}</text></g>'
    for i in range(33))
patch = "".join(
    f'<rect x="{92 + (k % 6) * 24}" y="{140 + (k // 6) * 24}" width="22" height="22" fill="#ff8a3d" opacity="0">'
    f'<animate attributeName="opacity" from="0" to="{0.45 + 0.1 * (k % 4):.2f}" begin="{0.4 + k * 0.17:.2f}s" dur="0.1s" fill="freeze"/></rect>'
    for k in range(18))
save(SLUG, "month", f"""{paints(u)}
<rect x="88" y="136" width="148" height="100" rx="6" fill="none" stroke="#fff" stroke-opacity="0.5" stroke-width="3" stroke-dasharray="8 8"/>
{patch}
<path d="M150 450 L178 450 L170 240 L156 240 Z" fill="#fff" opacity="0.12"/>
{place(60, 400, 0.55, hubble(u))}
{shadow(730, 640, 190, 18)}
<rect x="560" y="210" width="340" height="380" rx="16" fill="url(#steel)"/>
<rect x="560" y="210" width="340" height="80" rx="16" class="fa2"/><rect x="560" y="260" width="340" height="30" class="fa2"/>
<circle cx="640" cy="215" r="12" fill="#55555f"/><circle cx="820" cy="215" r="12" fill="#55555f"/>
{pages}
{badge(500, 900, "MORE THAN A MONTH", 3.4)}
""")

# 11. The galaxy's centre: 28 shots stitched together -----------------------------------------------
u = "k"
TW, TH = 880 / 7, 400 / 4
rnd = random.Random(4)
cells_order = [(c, r) for r in range(4) for c in range(7)]
covers = []
for i, (c, r) in enumerate(cells_order):
    b = 0.3 + i * 0.09
    x, y = 60 + c * TW, 140 + r * TH
    covers.append(
        f'<rect x="{x:.1f}" y="{y:.1f}" width="{TW + 0.5:.1f}" height="{TH + 0.5:.1f}" fill="#07070c">'
        f'<animate attributeName="opacity" from="1" to="0" begin="{b:.2f}s" dur="0.2s" fill="freeze"/></rect>'
        f'<rect x="{x + 2:.1f}" y="{y + 2:.1f}" width="{TW - 4:.1f}" height="{TH - 4:.1f}" class="nf sa" stroke-width="4" opacity="0">'
        f'<animate attributeName="opacity" values="0;1;0.3" begin="{b:.2f}s" dur="0.6s" fill="freeze"/></rect>')
save(SLUG, "stitch", f"""{paints(u)}
{core_image(u, 60, 140, 880, 400, seed=8)}
{''.join(covers)}
<rect x="60" y="140" width="880" height="400" rx="18" fill="none" stroke="#fff" stroke-opacity="0.5" stroke-width="4"/>
{place(420, 600, 0.3, roman(u, glow=True))}
<text x="500" y="895" font-size="64" text-anchor="middle" class="display fa" opacity="0">{fade(2.8)}28 SHOTS, ONE PICTURE</text>
""")

# 12. More than 300 million stars ----------------------------------------------------------------------
u = "l"
counts = ["1,000", "1,000,000", "100,000,000"]
flick = "".join(
    f'<text x="500" y="745" font-size="120" text-anchor="middle" class="display fw" opacity="0">'
    f'<animate attributeName="opacity" values="0;1;1;0" keyTimes="0;0.1;0.85;1" begin="{0.6 + k * 0.45:.2f}s" dur="0.45s" fill="freeze"/>{t}</text>'
    for k, t in enumerate(counts))
save(SLUG, "stars", f"""{paints(u)}
<clipPath id="{u}box"><rect x="40" y="100" width="920" height="480" rx="22"/></clipPath>
<g clip-path="url(#{u}box)"><g><animateTransform attributeName="transform" type="scale" values="1;1.5" dur="6s" fill="freeze"/>
<animateTransform attributeName="transform" type="translate" values="0 0;-250 -170" dur="6s" fill="freeze" additive="sum"/>
{core_image(u, 40, 100, 920, 480, seed=12, n=1500)}</g></g>
<rect x="40" y="100" width="920" height="480" rx="22" fill="none" stroke="#fff" stroke-opacity="0.5" stroke-width="4"/>
{flick}
<text x="500" y="745" font-size="120" text-anchor="middle" class="display fa2" opacity="0">{fade(1.95, 0.1)}300,000,000</text>
{appear(label(500, 870, "stars in one picture", 50), 2.1)}
""")

# 13. Up to 1,000 times faster than Hubble at surveying the sky ------------------------------------
u = "m"
PX0, PW = 260, 690
big = []
for k in range(10):
    c, r = k % 5, k // 5
    big.append(f'<rect x="{PX0 + 8 + c * 136}" y="{150 + r * 122}" width="130" height="116" rx="6" class="fa" opacity="0">'
               f'<animate attributeName="opacity" values="0;0.85;0.45" begin="{0.4 + k * 0.22:.2f}s" dur="0.3s" fill="freeze"/></rect>')
small = "".join(
    f'<rect x="{PX0 + 10 + k * 16}" y="{500}" width="13" height="13" class="fa2" opacity="0">'
    f'<animate attributeName="opacity" from="0" to="0.9" begin="{0.6 + k * 1.1:.2f}s" dur="0.1s" fill="freeze"/></rect>'
    for k in range(3))
save(SLUG, "speed", f"""{paints(u)}
<rect x="{PX0}" y="140" width="{PW}" height="260" rx="16" fill="#05030a" stroke="#fff" stroke-opacity="0.3" stroke-width="3"/>
{stars(51, 90, PX0 + 6, 146, PX0 + PW - 6, 394, 2.2, 0.2)}
{''.join(big)}
<rect x="{PX0}" y="490" width="{PW}" height="260" rx="16" fill="#05030a" stroke="#fff" stroke-opacity="0.3" stroke-width="3"/>
{stars(52, 90, PX0 + 6, 496, PX0 + PW - 6, 744, 2.2, 0.2)}
{small}
{place(55, 175, 0.32, roman(u, glow=True))}
{place(55, 530, 0.32, hubble(u))}
{badge(500, 890, "UP TO 1,000x FASTER", 2.8)}
""")

# 14. Payoff: same mirror, a much bigger camera -----------------------------------------------------
u = "n"
light = "".join(draw(f"M{x} 20 L{x + 18} 200", 0.2 + k * 0.15, 0.6, "nf sa2", 6) for k, x in enumerate((420, 480, 540)))
save(SLUG, "payoff", f"""{paints(u)}
{stars(61, 80, 20, 20, 980, 780, 2.2, 0.3)}
{light}
{bob(place(330, 160, 0.85, roman(u, glow=True)), 8, 3.4)}
<circle cx="483" cy="545" r="20" class="nf sa" stroke-width="6" opacity="0"><animate attributeName="r" values="40;200" begin="1s" dur="1.6s" repeatCount="indefinite"/><animate attributeName="opacity" values="0.8;0" begin="1s" dur="1.6s" repeatCount="indefinite"/></circle>
{appear(label(500, 900, "Same mirror. A giant camera.", 50), 1.2)}
""")
