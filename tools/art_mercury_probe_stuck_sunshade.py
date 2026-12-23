"""Illustrations for 'mercury-probe-stuck-sunshade'. Run:  python tools/art_mercury_probe_stuck_sunshade.py

Objects (BepiColombo's orbiter, its cone sunshade, the Mio probe, Mercury, the Sun) are drawn once around
their own origin and placed with place(), so every scene can reuse them.
"""
import math
import random

from artlib import appear, badge, bob, draw, fade, label, pop, save, shadow

SLUG = "mercury-probe-stuck-sunshade"
RED = "#ff4d4d"
GREEN = "#3ddc84"

EXTRA_DEFS = """<defs>
<linearGradient id="mli" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#fffaf0"/><stop offset="0.45" stop-color="#f0ebe2"/><stop offset="0.8" stop-color="#b3aaa2"/><stop offset="1" stop-color="#7d746e"/></linearGradient>
<linearGradient id="inner" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#2a201a"/><stop offset="1" stop-color="#7a6148"/></linearGradient>
<linearGradient id="cells" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#3f7be0"/><stop offset="1" stop-color="#142c66"/></linearGradient>
<linearGradient id="bodyw" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#fdf8ef"/><stop offset="1" stop-color="#c4bab0"/></linearGradient>
<radialGradient id="merc" cx="0.3" cy="0.25" r="0.85"><stop offset="0" stop-color="#d9c5b0"/><stop offset="0.5" stop-color="#8f7c6c"/><stop offset="1" stop-color="#2a221d"/></radialGradient>
<radialGradient id="sunny" cx="0.5" cy="0.5" r="0.5"><stop offset="0" stop-color="#fffbe0"/><stop offset="0.6" stop-color="#ffd257"/><stop offset="1" stop-color="#ff8a1f"/></radialGradient>
<radialGradient id="roast" cx="0.4" cy="0.25" r="0.85"><stop offset="0" stop-color="#ffc26b"/><stop offset="0.55" stop-color="#c9702a"/><stop offset="1" stop-color="#6d3110"/></radialGradient>
<linearGradient id="flame" x1="0" y1="1" x2="0" y2="0"><stop offset="0" stop-color="#ff5a1f"/><stop offset="0.6" stop-color="#ffb02e"/><stop offset="1" stop-color="#fff0a0"/></linearGradient>
<radialGradient id="ocean" cx="0.35" cy="0.3" r="0.8"><stop offset="0" stop-color="#5fb8ff"/><stop offset="1" stop-color="#0f3570"/></radialGradient>
</defs>"""

random.seed(11)
STARS = "".join(
    f'<circle cx="{random.randint(-30, 1030)}" cy="{random.randint(0, 1000)}" r="{random.choice((1.5, 2, 3))}" fill="#fff" opacity="0.6">'
    f'<animate attributeName="opacity" values="0.2;0.9;0.2" dur="{random.uniform(1.5, 3.5):.1f}s" repeatCount="indefinite"/></circle>'
    for _ in range(50))


def place(x, y, s, inner, rot=0):
    return f'<g transform="translate({x} {y}) rotate({rot}) scale({s})">{inner}</g>'


def big(x, y, text, size=96, cls="fw"):
    return f'<text x="{x}" y="{y}" font-size="{size}" text-anchor="middle" class="display {cls}">{text}</text>'


def wiggle(inner, deg=5, dur=0.9, cx=0, cy=0):
    """The shade straining to come off: two quick tugs, then a rest."""
    v = f"0 {cx} {cy};{deg} {cx} {cy};{-deg} {cx} {cy};{deg * 0.6} {cx} {cy};0 {cx} {cy};0 {cx} {cy}"
    return (f'<g><animateTransform attributeName="transform" type="rotate" values="{v}" '
            f'keyTimes="0;0.12;0.26;0.4;0.52;1" dur="{dur}s" repeatCount="indefinite"/>{inner}</g>')


# --- objects ---------------------------------------------------------------------------------
def shade_back():
    """Rim and inside of the cone; base centre at (0,0), opening 260 above."""
    return ('<ellipse cx="0" cy="-260" rx="172" ry="42" fill="url(#inner)" stroke="#fffaf0" stroke-width="9"/>'
            '<path d="M-150 -262 q150 50 300 0" fill="none" stroke="#fff" stroke-opacity="0.12" stroke-width="5"/>')


def shade_front(opacity=1.0, anim=""):
    seams = "".join(f'<path d="M{104 * k:.0f} {14 * math.sqrt(1 - k * k):.0f} L{172 * k:.0f} {-260 + 42 * math.sqrt(1 - k * k):.0f}" '
                    f'stroke="#8a7f76" stroke-width="3" opacity="0.6"/>' for k in (-0.8, -0.45, 0, 0.45, 0.8))
    bands = "".join(f'<path d="M{-(104 + 68 * t):.0f} {-260 * t:.0f} Q0 {-260 * t + 2 * (14 + 28 * t):.0f} {104 + 68 * t:.0f} {-260 * t:.0f}" '
                    f'fill="none" stroke="#8a7f76" stroke-width="3" opacity="0.5"/>' for t in (0.25, 0.5, 0.75))
    return (f'<g opacity="{opacity}">{anim}'
            '<path d="M-104 0 L-172 -260 A172 42 0 0 0 172 -260 L104 0 A104 14 0 0 1 -104 0 z" fill="url(#mli)" stroke="#5d534c" stroke-width="4"/>'
            f'{seams}{bands}'
            '<path d="M-172 -260 A172 42 0 0 0 172 -260" fill="none" stroke="#fffdf6" stroke-width="10"/>'
            '<path d="M-104 -4 A104 14 0 0 0 104 -4" fill="none" class="sa" stroke-width="12"/></g>')


def shade():
    return shade_back() + shade_front()


def bus(array=True):
    """The European orbiter; (0,0) = centre of its top deck, body hangs below."""
    louv = "".join(f'<rect x="-116" y="{52 + i * 22}" width="150" height="12" rx="3" fill="#8f98a8"/>' for i in range(7))
    wing = ""
    if array:
        p = "".join(f'<g transform="translate({182 + i * 116} 62)"><rect width="108" height="112" rx="5" fill="url(#cells)" stroke="#dfe6f5" stroke-width="5"/>'
                    '<path d="M36 0 V112 M72 0 V112 M0 37 H108 M0 74 H108" stroke="#a9c4ff" stroke-opacity="0.5" stroke-width="2.5"/></g>' for i in range(3))
        wing = f'<rect x="130" y="110" width="400" height="14" rx="6" fill="#77717a"/>{p}'
    return f"""{wing}
<path d="M-150 120 L-215 70" stroke="#aaa39c" stroke-width="12"/>
<g transform="translate(-238 60) rotate(-62)"><path d="M-78 0 Q0 72 78 0 z" fill="#8c847d"/><ellipse rx="78" ry="20" fill="url(#bodyw)" stroke="#6d655f" stroke-width="4"/>
<path d="M-40 6 L0 -56 L40 6" stroke="#b7b0a8" stroke-width="5" fill="none"/><circle cy="-56" r="9" class="fa"/></g>
<polygon points="68,14 146,-14 146,192 68,232" fill="#8d837b" stroke="#5d534c" stroke-width="4"/>
<polygon points="-146,14 -84,-14 146,-14 68,14" fill="#fffaf0" stroke="#5d534c" stroke-width="4"/>
<rect x="-146" y="14" width="214" height="218" rx="6" fill="url(#bodyw)" stroke="#5d534c" stroke-width="4"/>
{louv}
<circle cx="107" cy="80" r="20" fill="#1c1a22" stroke="#d8d0c8" stroke-width="6"/><circle cx="101" cy="74" r="6" fill="#fff" opacity="0.7"/>
<rect x="-60" y="232" width="44" height="22" rx="4" fill="#5a5560"/>
<ellipse cx="0" cy="0" rx="112" ry="17" fill="#48424a" stroke="#d8d0c8" stroke-width="4"/>"""


def probe(top=None):
    return bus() + place(0, -4, 1, shade() if top is None else top)


def mio(spin=True, uid="m", dur=2.0):
    """Mio: a flat eight-sided drum of solar cells and mirrors, (0,0) = centre of its base, 150 tall."""
    strip = ""
    for i in range(-1, 9):
        x = -130 + i * 65
        strip += (f'<rect x="{x}" y="-150" width="61" height="66" fill="{"url(#cells)" if i % 2 else "#2b57b0"}"/>'
                  f'<rect x="{x}" y="-78" width="61" height="80" fill="{"#e9edf5" if i % 2 else "#aeb6c6"}"/>'
                  f'<path d="M{x + 30} -150 v66 M{x} -117 h61" stroke="#a9c4ff" stroke-opacity="0.45" stroke-width="2"/>')
    mv = (f'<animateTransform attributeName="transform" type="translate" from="0 0" to="-130 0" dur="{dur / 2}s" repeatCount="indefinite"/>'
          if spin else "")
    return f"""<path d="M0 -160 V-222" stroke="#cfc9c2" stroke-width="9"/><ellipse cy="-226" rx="42" ry="12" fill="#f4efe6" stroke="#77717a" stroke-width="4"/>
<clipPath id="mio{uid}"><path d="M-125 -150 V0 A125 20 0 0 0 125 0 V-150 z"/></clipPath>
<g clip-path="url(#mio{uid})"><rect x="-130" y="-160" width="260" height="190" fill="#55617a"/><g>{mv}<g transform="translate(0 6)">{strip}</g></g>
<rect x="60" y="-160" width="70" height="190" fill="#000" opacity="0.35"/><rect x="-130" y="-160" width="22" height="190" fill="#000" opacity="0.2"/></g>
<ellipse cy="-150" rx="125" ry="20" fill="#e8c56a" stroke="#7a5a20" stroke-width="4"/>"""


def spin_arrow(cls="sa2"):
    """A curved arrow under a spinning object."""
    return (f'<path d="M-150 0 A150 38 0 0 0 140 14" class="nf {cls}" stroke-width="12" stroke-linecap="round" stroke-dasharray="30 18">'
            '<animate attributeName="stroke-dashoffset" from="48" to="0" dur="0.5s" repeatCount="indefinite"/></path>'
            f'<path d="M112 14 L146 10 L132 44" class="nf {cls}" stroke-width="12" stroke-linecap="round" stroke-linejoin="round"/>')


def mercury(r, uid="a"):
    rnd = random.Random(5)
    c = ""
    for _ in range(26):
        x, y, q = rnd.uniform(-1.9, 1.9) * r, rnd.uniform(-0.9, 0.9) * r, rnd.uniform(0.03, 0.12) * r
        c += (f'<ellipse cx="{x:.0f}" cy="{y:.0f}" rx="{q:.0f}" ry="{q * 0.8:.0f}" fill="#3a2e26" opacity="0.45"/>'
              f'<ellipse cx="{x + q * 0.12:.0f}" cy="{y + q * 0.14:.0f}" rx="{q * 0.85:.0f}" ry="{q * 0.66:.0f}" fill="#b09a86" opacity="0.4"/>')
    return (f'<clipPath id="mc{uid}"><circle r="{r}"/></clipPath><circle r="{r}" fill="url(#merc)"/>'
            f'<g clip-path="url(#mc{uid})"><g><animateTransform attributeName="transform" type="translate" values="{-r * 0.12:.0f} 0;{r * 0.12:.0f} 0;{-r * 0.12:.0f} 0" dur="14s" repeatCount="indefinite"/>{c}</g></g>'
            f'<circle r="{r}" fill="none" stroke="#ffd9a8" stroke-opacity="0.5" stroke-width="5"/>')


def sun(r):
    rays = "".join(f'<path d="M0 {-r * 1.14:.0f} l{r * 0.09:.0f} {-r * 0.3:.0f} h{-r * 0.18:.0f} z" transform="rotate({i * 30})" fill="#ffb84d" opacity="0.8"/>' for i in range(12))
    return (f'<circle r="{r * 1.35:.0f}" fill="#ff9a2e" opacity="0.4" filter="url(#soft)"/>'
            f'<g><animateTransform attributeName="transform" type="rotate" from="0" to="30" dur="3s" repeatCount="indefinite"/>{rays}</g>'
            f'<circle r="{r}" fill="url(#sunny)"/>')


def heat(x0, x1, ys, begin=0):
    """Rays of sunlight streaming to the right."""
    return "".join(
        f'<path d="M{x0} {y} H{x1}" stroke="#ffc04d" stroke-width="10" stroke-linecap="round" stroke-dasharray="46 34" opacity="0.8">'
        f'<animate attributeName="stroke-dashoffset" from="80" to="0" dur="0.6s" begin="{begin}s" repeatCount="indefinite"/></path>' for y in ys)


def chicken():
    """A roast chicken turning on a spit, (0,0) = centre."""
    turn = '<animateTransform attributeName="transform" type="scale" values="1 1;1 -1;1 1" dur="2s" repeatCount="indefinite"/>'
    fl = "".join(
        f'<g transform="translate({-130 + i * 65} 250)"><path d="M-34 0 Q-40 -46 0 -{96 + i % 2 * 24} Q40 -46 34 0 z" fill="url(#flame)">'
        f'<animateTransform attributeName="transform" type="scale" values="1 1;0.9 1.22;1 1" dur="{0.5 + i % 3 * 0.12:.2f}s" repeatCount="indefinite"/></path></g>' for i in range(5))
    return f"""{fl}<rect x="-190" y="248" width="380" height="24" rx="10" fill="#4a3328"/>
<path d="M-205 0 V262 M205 0 V262" stroke="#8d8d9a" stroke-width="14" stroke-linecap="round"/>
<rect x="-235" y="-7" width="470" height="14" rx="7" fill="url(#steel)"/>
<g>{turn}<path d="M60 40 Q120 110 160 92" stroke="#b5622a" stroke-width="44" stroke-linecap="round" fill="none"/><circle cx="174" cy="86" r="17" fill="#fff3dc"/><circle cx="170" cy="104" r="15" fill="#fff3dc"/></g>
<ellipse rx="140" ry="92" fill="url(#roast)" stroke="#5a270c" stroke-width="5"/>
<g>{turn}<path d="M-60 20 Q-10 78 50 36 Q10 28 -20 0 z" fill="#a8561f" stroke="#5a270c" stroke-width="4"/>
<path d="M-90 -30 Q-40 -66 20 -62" stroke="#ffe0a8" stroke-width="12" fill="none" stroke-linecap="round" opacity="0.8"/></g>"""


def dish():
    return f"""{shadow(0, 6, 170, 20)}<polygon points="-90,0 -40,-190 40,-190 90,0" fill="url(#bodyw)"/>
<g transform="translate(0 -215) rotate(-30)"><path d="M-170 0 q170 120 340 0 z" fill="#7d746e"/><ellipse rx="170" ry="46" fill="url(#bodyw)" stroke="#6d655f" stroke-width="5"/>
<path d="M-95 14 L0 -125 L95 14" stroke="#b7b0a8" stroke-width="7" fill="none"/><circle cy="-125" r="14" class="fa"/></g>"""


def engineer(x, y, s=1.0, shirt="#3b5b8c", hair="#2b1c14", raise_arms=False):
    """A flight controller seen from behind, with a headset."""
    arms = ""
    if raise_arms:
        arms = (f'<g><animateTransform attributeName="transform" type="translate" values="0 0;0 -14;0 0" dur="0.5s" repeatCount="indefinite"/>'
                f'<path d="M-82 30 L-128 -96 M82 30 L128 -96" stroke="{shirt}" stroke-width="40" stroke-linecap="round"/>'
                '<circle cx="-131" cy="-112" r="24" fill="#d9a37a"/><circle cx="131" cy="-112" r="24" fill="#d9a37a"/></g>')
    return place(x, y, s, f"""{arms}<path d="M-120 210 V70 Q-116 0 -46 -6 H46 Q116 0 120 70 V210 z" fill="{shirt}"/>
<rect x="-24" y="-40" width="48" height="50" fill="#c98f68"/><ellipse cy="-84" rx="58" ry="66" fill="{hair}"/>
<path d="M-62 -84 A62 68 0 0 1 62 -84" fill="none" stroke="#15151b" stroke-width="10"/><rect x="-74" y="-100" width="22" height="42" rx="10" class="fa"/><rect x="52" y="-100" width="22" height="42" rx="10" class="fa"/>""")


def desk():
    """The console in front of the flight controllers."""
    lamps = "".join(
        f'<circle cx="{40 + i * 84}" cy="1035" r="13" fill="{(GREEN, "#ffb02e", "#5fb8ff")[i % 3]}">'
        f'<animate attributeName="opacity" values="1;0.25;1" dur="{0.7 + i % 4 * 0.3:.1f}s" repeatCount="indefinite"/></circle>' for i in range(12))
    return ('<rect x="-60" y="972" width="1120" height="500" fill="url(#metal)"/>'
            '<rect x="-60" y="960" width="1120" height="26" fill="url(#steel)"/>' + lamps)


def monitor(x, y, w, h, inner):
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="30" fill="url(#metal)" stroke="#fff" stroke-opacity="0.35" stroke-width="5"/>'
            f'<rect x="{x + 20}" y="{y + 20}" width="{w - 40}" height="{h - 40}" rx="16" fill="url(#screen)"/>'
            f'<g transform="translate({x} {y})">{inner}</g>')


CHECK = f'<circle r="62" fill="{GREEN}"/><path d="M-28 2 l19 22 l38 -44" fill="none" stroke="#fff" stroke-width="15" stroke-linecap="round" stroke-linejoin="round"/>'
CROSS = f'<circle r="62" fill="{RED}"/><path d="M-25 -25 L25 25 M25 -25 L-25 25" stroke="#fff" stroke-width="15" stroke-linecap="round"/>'


def scene(name, body):
    save(SLUG, name, EXTRA_DEFS + body)


# 1 + 12. The probe over Mercury, tugging at a shade that will not come off
scene("hook", f"""{STARS}
{place(60, 210, 0.9, sun(120))}
{place(500, 1330, 1, mercury(520, "h"))}
{place(395, 520, 1.1, bob(bus() + wiggle(place(0, -4, 1, shade()), 7, 1.3), 10, 2.6))}
{big(600, 110, "STUCK IN ITS SUNSHADE", 104, "fa2")}
<rect x="130" y="868" width="740" height="96" rx="48" fill="#120c08" fill-opacity="0.85" class="sa" stroke-width="5"/>
{label(500, 935, "BepiColombo at Mercury", 54)}
""")

# 2. Eight years of loops around the Sun
pts = []
for i in range(0, 241):
    a = i / 240 * 2 * math.pi * 3.25 + 0.5
    rr = 440 - 270 * (i / 240)
    pts.append(f"{500 + rr * math.cos(a):.0f} {490 + rr * 0.86 * math.sin(a):.0f}")
SPIRAL = "M" + " L".join(pts)
x0, y0 = pts[0].split()
x1, y1 = pts[-1].split()
scene("journey", f"""{STARS}
<path d="{SPIRAL}" class="nf sw" stroke-width="4" stroke-dasharray="4 14" opacity="0.35"/>
{draw(SPIRAL, 0.1, 2.1, "nf sa", 9)}
{place(500, 490, 1, sun(74))}
{place(x0, y0, 1, '<circle r="54" fill="url(#ocean)" stroke="#bfe6ff" stroke-width="4"/><path d="M-30 -20 q20 -16 36 0 q2 22 -16 26 q-22 -4 -20 -26 z M8 14 q18 -8 26 6 q-6 18 -22 14 z" fill="#3fae6a"/>')}
{place(x1, y1, 1, mercury(46, "j"))}
<g><animateMotion path="{SPIRAL}" begin="0.1s" dur="2.1s" fill="freeze"/>{place(0, 0, 0.3, probe())}</g>
{badge(500, 950, "8 YEARS", 0.5)}
""")

# 3. Cut-away: Mio hides inside the shade
scene("inside", f"""{STARS}
{place(385, 600, 1.17, bus() + place(0, -4, 1, shade_back() + place(0, -18, 0.86, mio(False, "in")) + shade_front(1, fade(0.9, 0.7, 0.16, 1))))}
{appear(f'<path d="M705 200 Q590 220 510 390" class="nf sa2" stroke-width="9" stroke-linecap="round"/><path d="M546 380 L508 396 L506 354" class="nf sa2" stroke-width="9" stroke-linecap="round" stroke-linejoin="round"/>' + big(820, 240, "MIO", 150, "fa2"), 1.5)}
""")

# 4. Mio spins in the heat, like a rotisserie chicken
scene("rotisserie", f"""
{place(20, 270, 1, sun(130))}
{heat(200, 480, (190, 270, 350))}
{place(700, 380, 1.35, mio(True, "ro", 2.0))}
{place(700, 440, 1.2, spin_arrow())}
<path d="M40 530 H960" stroke="#fff" stroke-opacity="0.18" stroke-width="4"/>
{place(500, 690, 1.1, chicken())}
""")

# 5. Strapped in it cannot spin, so the shade comes down over it
strap = ('<path d="M-112 6 L-128 -132 M112 6 L128 -132" stroke="#ff4d4d" stroke-width="16" stroke-linecap="round"/>'
         '<rect x="-132" y="-82" width="264" height="24" rx="6" fill="#ff4d4d"/><rect x="-22" y="-92" width="44" height="44" rx="8" fill="#f4efe6" stroke="#7a2020" stroke-width="5"/>')


def falling(inner):
    """Back and front of the shade drop together, with Mio drawn between them."""
    return (f'<g opacity="0">{fade(2.0, 0.05)}<g transform="translate(0 -760)"><animateTransform attributeName="transform" type="translate" '
            f'values="0 -760;0 14;0 -4" keyTimes="0;0.85;1" begin="2.0s" dur="0.7s" fill="freeze"/>{inner}</g></g>')


scene("strapped", f"""{STARS}
{place(-10, 330, 1, sun(120))}
{heat(130, 215, (330, 410, 490))}
<g transform="translate(385 640) scale(1.14)">{bus()}
  {falling(shade_back())}
  {place(0, -16, 0.84, mio(False, "st") + strap)}
  {falling(shade_front())}
</g>
<g><set attributeName="visibility" to="hidden" begin="1.9s"/>{pop(385, 210, place(0, 0, 0.75, spin_arrow("sw")) + place(0, 10, 0.95, CROSS), 0.5)}</g>
""")

# 6. Mio rises out of the shade and flies off
scene("flyoff", f"""{STARS}
{place(1010, 1010, 1, mercury(330, "f"))}
<g transform="translate(330 740) scale(1.05)">{bus()}{shade_back()}
<g><animateMotion path="M0 -20 C0 -200 0 -300 60 -380 S 260 -500 370 -500" begin="0.3s" dur="1.7s" fill="freeze"/>{place(0, 0, 0.86, mio(True, "fl", 1.2))}</g>
{shade_front()}</g>
{appear(place(730, 270, 1, spin_arrow()), 2.0)}
{badge(290, 170, "DEC 9: MIO IS OUT", 0.9)}
""")


# 7. Close-up of the joint: springs push, the shade should lift
def spring_coil(x, begin):
    d = "M0 0 " + " ".join(f"L{26 if i % 2 else -26} {-12 - i * 17}" for i in range(9)) + " L0 -170"
    return (f'<g transform="translate({x} 730)"><g transform="scale(1 0.35)"><animateTransform attributeName="transform" type="scale" '
            f'values="1 0.35;1 1.12;1 1" keyTimes="0;0.7;1" begin="{begin}s" dur="0.6s" fill="freeze"/>'
            f'<path d="{d}" fill="none" stroke="#5a3010" stroke-width="22" stroke-linejoin="round"/><path d="{d}" class="nf sa" stroke-width="14" stroke-linejoin="round"/></g></g>')


scene("springs", f"""
<g><animateTransform attributeName="transform" type="translate" values="0 108;0 -24;0 -2" keyTimes="0;0.7;1" begin="0.7s" dur="0.6s" fill="freeze"/>
<g transform="translate(0 0)">
<path d="M150 540 L30 130 Q500 230 970 130 L850 540 Q500 590 150 540 z" fill="url(#mli)" stroke="#5d534c" stroke-width="6"/>
<path d="M300 562 L220 172 M500 566 V188 M700 562 L780 172 M88 330 Q500 420 912 330" stroke="#8a7f76" stroke-width="5" fill="none" opacity="0.6"/>
<path d="M150 536 Q500 588 850 536" fill="none" class="sa" stroke-width="30"/></g></g>
{"".join(spring_coil(x, 0.7) for x in (230, 410, 590, 770))}
<ellipse cx="500" cy="738" rx="390" ry="36" fill="#48424a" stroke="#d8d0c8" stroke-width="7"/>
<path d="M-60 770 H1060 V1450 H-60 z" fill="url(#bodyw)" stroke="#5d534c" stroke-width="6"/>
<path d="M20 850 H980 M20 920 H980 M20 990 H980 M20 1060 H980 M20 1130 H980" stroke="#8f98a8" stroke-width="16"/>
{"".join(f'<g opacity="0">{fade(1.2)}<path d="M{x} 110 V30 M{x - 28} 58 L{x} 28 L{x + 28} 58" class="nf sa2" stroke-width="15" stroke-linecap="round" stroke-linejoin="round"/></g>' for x in (300, 500, 700))}
""")

# 8. Mission control sees "gone" and celebrates
scene("gone", f"""
{monitor(70, 60, 860, 500, place(230, 290, 0.55, bus()) + f'<g transform="translate(230 276)"><g opacity="0.95"><animateTransform attributeName="transform" type="translate" values="0 0;40 -150" begin="0.2s" dur="0.9s" fill="freeze"/><animate attributeName="opacity" from="1" to="0" begin="0.6s" dur="0.5s" fill="freeze"/>{place(0, 0, 0.55, shade())}</g></g>' + pop(660, 170, CHECK, 0.8) + appear(big(660, 360, "SHADE", 88) + big(660, 450, "GONE", 100, "fa2"), 0.8))}
{engineer(230, 770, 1.05, "#3b5b8c", "#2b1c14", True)}
{engineer(770, 770, 1.05, "#8c4a3b", "#6b4526", True)}
{engineer(500, 830, 1.05, "#3f7a5b", "#15110f", True)}
{desk()}
""")

# 9. Hours later: the other readings do not match
scene("nope", f"""
<rect x="-60" y="-540" width="1120" height="2000" fill="{RED}" opacity="0"><animate attributeName="opacity" values="0;0.14;0" dur="1s" begin="1s" repeatCount="indefinite"/></rect>
{monitor(40, 50, 920, 600, "<g>" + place(300, 370, 0.8, bus(False)) + wiggle(place(300, 367, 0.8, shade()), 5, 1.2, 300, 367) + "</g>"
         + pop(700, 190, place(0, 0, 1.2, CROSS), 0.9) + appear(big(700, 380, "STILL", 120, RED) + big(700, 500, "ON", 120, RED), 0.9))}
{engineer(500, 800, 1.2, "#3b5b8c", "#2b1c14")}
<path d="M382 850 Q300 780 404 716 M618 850 Q700 780 596 716" stroke="#3b5b8c" stroke-width="46" stroke-linecap="round" fill="none"/>
<circle cx="420" cy="706" r="27" fill="#d9a37a"/><circle cx="580" cy="706" r="27" fill="#d9a37a"/>
{desk()}
""".replace(f'class="display {RED}"', f'class="display" style="fill:{RED}"'))

# 10. 125 kilos on the scale
ticks = "".join(f'<path d="M0 -118 V-{94 if i % 2 else 84}" transform="rotate({-120 + i * 24})" stroke="#2a2a32" stroke-width="7"/>' for i in range(11))
scene("scale", f"""
{shadow(500, 950, 420, 28)}
<g><animateTransform attributeName="transform" type="translate" values="0 -160;0 12;0 0" keyTimes="0;0.8;1" dur="0.5s" fill="freeze"/>{place(500, 565, 1.75, shade())}</g>
<rect x="200" y="582" width="600" height="46" rx="20" fill="url(#steel)" stroke="#5d534c" stroke-width="5"/>
<rect x="440" y="626" width="120" height="50" fill="#77717a"/>
<path d="M270 940 L330 670 H670 L730 940 z" fill="url(#metal)" stroke="#fff" stroke-opacity="0.35" stroke-width="5"/>
<g transform="translate(500 805)"><circle r="128" fill="url(#paper)" stroke="#8d8d9a" stroke-width="9"/>{ticks}
<g transform="rotate(-120)"><animateTransform attributeName="transform" type="rotate" values="-120;84;62;70" keyTimes="0;0.6;0.8;1" begin="0.4s" dur="1s" fill="freeze"/><path d="M-9 16 L0 -100 L9 16 z" fill="{RED}"/></g><circle r="16" fill="#2a2a32"/></g>
{badge(845, 735, "125 KG", 1.2, "fa2")}
""")

# 11. Extra weight: more fuel burned, instruments affected
scene("fuel", f"""{STARS}
{place(470, 1380, 1, mercury(560, "u"))}
<g transform="translate(400 420) rotate(-14)">{bob(place(0, 0, 0.98,
    '<g transform="translate(-38 250)"><path d="M-30 0 Q-40 80 0 190 Q40 80 30 0 z" fill="url(#flame)"><animateTransform attributeName="transform" type="scale" values="1 1;0.85 1.25;1 1" dur="0.3s" repeatCount="indefinite"/></path></g>'
    + '<path d="M96 200 L6 452 L112 500 L122 200 z" class="fa2" opacity="0.4"><animate attributeName="opacity" values="0.5;0.1;0.45;0;0.5" dur="0.9s" repeatCount="indefinite"/></path>'
    + probe()), 8, 2)}</g>
<g transform="translate(820 -20) scale(0.72)"><rect x="0" y="0" width="130" height="330" rx="26" fill="url(#metal)" stroke="#fff" stroke-opacity="0.4" stroke-width="5"/>
<rect x="18" y="18" width="94" height="294" rx="14" fill="#0a0808"/>
<rect x="18" y="50" width="94" height="262" rx="14" class="fa"><animate attributeName="y" from="50" to="225" begin="0.4s" dur="2.4s" fill="freeze"/><animate attributeName="height" from="262" to="87" begin="0.4s" dur="2.4s" fill="freeze"/></rect></g>
{label(867, 275, "Fuel", 54)}
""")
