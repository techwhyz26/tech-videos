"""Illustrations for the 'claude-lattice-quantum-attack' video. Run:  python tools/art_claude_lattice_quantum_attack.py

Objects (lattice padlock, quantum computer "chandelier", lattice grid, browser, server rack, people)
are drawn once in their own coordinates and placed with translate+scale, so every scene reuses them.
"""
from artlib import appear, badge, bob, draw, fade, label, phone, pop, save, shadow, waves

SLUG = "claude-lattice-quantum-attack"
RED = "#ff4d4d"
GREEN = "#3ddc84"

GOLD = ('<defs><linearGradient id="qgold" x1="0" y1="0" x2="1" y2="0">'
        '<stop offset="0" stop-color="#7a5418"/><stop offset="0.35" stop-color="#ffd977"/>'
        '<stop offset="0.6" stop-color="#e0a73a"/><stop offset="1" stop-color="#6e4a12"/></linearGradient>'
        '<linearGradient id="copper" x1="0" y1="0" x2="1" y2="0">'
        '<stop offset="0" stop-color="#8a4b22"/><stop offset="0.5" stop-color="#f0a46a"/><stop offset="1" stop-color="#7a3f1a"/></linearGradient></defs>')


def place(x: float, y: float, s: float, inner: str) -> str:
    return f'<g transform="translate({x} {y}) scale({s})">{inner}</g>'


def blink(dur: float = 0.8, begin: float = 0, low: float = 0.2, high: float = 1) -> str:
    return (f'<animate attributeName="opacity" values="{high};{low};{high}" begin="{begin}s" dur="{dur}s" '
            f'repeatCount="indefinite"/>')


def shake(inner: str, dur: float = 1.4, amp: float = 7) -> str:
    return (f'<g><animateTransform attributeName="transform" type="translate" '
            f'values="0 0;{-amp} 0;{amp} 0;{-amp * .6} 0;0 0;0 0" keyTimes="0;0.08;0.16;0.24;0.32;1" '
            f'dur="{dur}s" repeatCount="indefinite"/>{inner}</g>')


def tick(r: float = 50) -> str:
    return (f'<circle r="{r}" fill="{GREEN}"/><path d="M{-r * .45} 0 l{r * .3} {r * .35} l{r * .6} {-r * .7}" fill="none" '
            f'stroke="#fff" stroke-width="{r * .24}" stroke-linecap="round" stroke-linejoin="round"/>')


def red_x(r: float = 60) -> str:
    return (f'<circle r="{r}" fill="{RED}"/><path d="M{-r * .42} {-r * .42} L{r * .42} {r * .42} M{r * .42} {-r * .42} '
            f'L{-r * .42} {r * .42}" stroke="#fff" stroke-width="{r * .22}" stroke-linecap="round"/>')


def bolt(cls: str = "fa2") -> str:
    """A lightning bolt around (0,0), about 120 tall."""
    return f'<path d="M14 -64 L-30 6 L-2 6 L-16 64 L34 -12 L4 -12 L20 -64 z" class="{cls}" filter="url(#glow)"/>'


# ---- objects ---------------------------------------------------------------------------------

def lattice_points(cx, cy, b1, b2, box, n=9):
    x0, y0, x1, y1 = box
    pts = []
    for i in range(-n, n + 1):
        for j in range(-n, n + 1):
            x = cx + i * b1[0] + j * b2[0]
            y = cy + i * b1[1] + j * b2[1]
            if x0 <= x <= x1 and y0 <= y <= y1:
                pts.append((i, j, x, y))
    return pts


def lattice(cx, cy, box, b1=(96, 22), b2=(34, 92), r=9, cls="fa", lines=True, glow_wave=True, op=1.0):
    """A skewed grid of points (a 2-D slice of a lattice), clipped to `box`."""
    pts = lattice_points(cx, cy, b1, b2, box)
    out = []
    if lines:
        seen = {(i, j): (x, y) for i, j, x, y in pts}
        for (i, j), (x, y) in seen.items():
            for di, dj in ((1, 0), (0, 1)):
                if (i + di, j + dj) in seen:
                    x2, y2 = seen[(i + di, j + dj)]
                    out.append(f'<line x1="{x:.0f}" y1="{y:.0f}" x2="{x2:.0f}" y2="{y2:.0f}" stroke="#fff" stroke-opacity="0.13" stroke-width="3"/>')
    for i, j, x, y in pts:
        d = (abs(i) + abs(j)) * 0.12
        anim = (f'<animate attributeName="r" values="{r};{r * 1.5:.1f};{r}" begin="{d:.2f}s" dur="2.4s" repeatCount="indefinite"/>'
                if glow_wave else "")
        out.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{r}" class="{cls}">{anim}</circle>')
    return f'<g opacity="{op}">{"".join(out)}</g>'


def padlock(uid: str, face: str = "lattice", body_cls: str = "fa", open_: bool = False) -> str:
    """A padlock with its body at (0,0), 300 wide and 260 tall; the shackle reaches up to y=-170."""
    lift = -40 if open_ else 0
    shackle = (f'<g transform="translate(0 {lift})">'
               f'<path d="M62 30 V-80 a88 88 0 0 1 176 0 V30" fill="none" stroke="#8f8f9a" stroke-width="40"/>'
               f'<path d="M62 30 V-80 a88 88 0 0 1 176 0 V30" fill="none" stroke="url(#steel)" stroke-width="30"/>'
               f'<path d="M52 -60 V-82 a98 98 0 0 1 60 -88" fill="none" stroke="#fff" stroke-opacity="0.6" stroke-width="7" stroke-linecap="round"/></g>')
    clip = f'<clipPath id="{uid}f"><rect x="24" y="24" width="252" height="212" rx="22"/></clipPath>'
    if face == "lattice":
        pattern = lattice(150, 130, (20, 20, 280, 240), (52, 12), (18, 50), 6, "fw", True, True, 0.55)
    elif face == "tiles":
        tiles = []
        for ti in range(3):
            for tj in range(2):
                tx, ty = 30 + ti * 82, 32 + tj * 100
                k = ti + tj * 3
                cell = "".join(f'<circle cx="{tx + 18 + a * 22 + b * 8}" cy="{ty + 18 + b * 30}" r="6" fill="#fff"/>'
                               for a in range(3) for b in range(3))
                tiles.append(f'<rect x="{tx}" y="{ty}" width="76" height="94" rx="10" fill="#fff" fill-opacity="0.08" '
                             f'stroke="#fff" stroke-opacity="0.35" stroke-width="3"/>'
                             f'<rect x="{tx}" y="{ty}" width="76" height="94" rx="10" class="fa2" opacity="0">'
                             f'<animate attributeName="opacity" values="0;0.75;0" begin="{0.4 + k * 0.35:.2f}s" dur="2.1s" '
                             f'repeatCount="indefinite"/></rect>{cell}')
        pattern = "".join(tiles)
    else:
        pattern = ""
    keyhole = ('<circle cx="150" cy="118" r="30" fill="#0b0b10"/><path d="M134 128 h32 l12 70 h-56 z" fill="#0b0b10"/>'
               '<circle cx="150" cy="118" r="30" fill="none" stroke="#fff" stroke-opacity="0.25" stroke-width="4"/>')
    if face == "tiles":
        keyhole = ""
    return f"""{shadow(150, 278, 190, 20)}{shackle}
<rect x="0" y="0" width="300" height="260" rx="40" class="{body_cls}"/>
<rect x="0" y="0" width="300" height="260" rx="40" fill="url(#metal)" opacity="0.45"/>
<rect x="0" y="0" width="300" height="260" rx="40" fill="none" stroke="#fff" stroke-opacity="0.35" stroke-width="5"/>
<rect x="20" y="12" width="200" height="12" rx="6" fill="#fff" opacity="0.35"/>
{clip}<rect x="24" y="24" width="252" height="212" rx="22" fill="#0b0b10" opacity="0.55"/>
<g clip-path="url(#{uid}f)">{pattern}</g>{keyhole}"""


def combo_lock() -> str:
    """A different kind of lock: a combination padlock, body at (0,0) 260x280, shackle up to -150."""
    wheels = "".join(
        f'<g><rect x="{40 + k * 64}" y="86" width="52" height="110" rx="12" fill="#1a1a20" stroke="#fff" stroke-opacity="0.25" stroke-width="3"/>'
        f'<text x="{66 + k * 64}" y="160" font-size="56" font-weight="700" text-anchor="middle" fill="#fff">{d}'
        f'<animate attributeName="opacity" values="1;0.3;1" begin="{k * 0.3}s" dur="1.6s" repeatCount="indefinite"/></text></g>'
        for k, d in enumerate("739"))
    return f"""{shadow(130, 298, 170, 18)}
<path d="M56 30 V-70 a74 74 0 0 1 148 0 V30" fill="none" stroke="#8f8f9a" stroke-width="36"/>
<path d="M56 30 V-70 a74 74 0 0 1 148 0 V30" fill="none" stroke="url(#steel)" stroke-width="26"/>
<rect x="0" y="0" width="260" height="280" rx="34" class="fa2"/>
<rect x="0" y="0" width="260" height="280" rx="34" fill="url(#metal)" opacity="0.5"/>
<rect x="0" y="0" width="260" height="280" rx="34" fill="none" stroke="#fff" stroke-opacity="0.35" stroke-width="5"/>
<rect x="18" y="12" width="170" height="12" rx="6" fill="#fff" opacity="0.35"/>
{wheels}<rect x="30" y="220" width="200" height="22" rx="11" fill="#0b0b10" opacity="0.5"/>"""


def quantum(glow: bool = True) -> str:
    """A dilution-fridge quantum computer ("chandelier"), top centre at (0,0), about 360 wide, 470 tall."""
    tiers = [(0, 360), (120, 300), (225, 236), (320, 170)]
    out = ['<rect x="-16" y="-40" width="32" height="48" fill="url(#metal)"/>']
    for k in range(len(tiers) - 1):
        y0, w0 = tiers[k]
        y1, w1 = tiers[k + 1]
        for c in range(-3, 4):
            xa, xb = c * w0 / 8, c * w1 / 8
            out.append(f'<path d="M{xa:.0f} {y0 + 22} C{xa:.0f} {y0 + 60} {xb:.0f} {y1 - 40} {xb:.0f} {y1}" fill="none" '
                       f'stroke="url(#copper)" stroke-width="7"/>')
        for c in (-1, 1):
            out.append(f'<rect x="{c * w1 / 2.6 - 9:.0f}" y="{y0 + 22}" width="18" height="{y1 - y0 - 22}" fill="url(#qgold)"/>')
    for y, w in tiers:
        out.append(f'<rect x="{-w / 2}" y="{y}" width="{w}" height="26" rx="13" fill="url(#qgold)"/>'
                   f'<rect x="{-w / 2 + 14}" y="{y + 4}" width="{w - 28}" height="6" rx="3" fill="#fff" opacity="0.45"/>')
    # bottom stage with the chip
    out.append('<path d="M-46 346 h92 l-14 70 h-64 z" fill="url(#qgold)"/>'
               '<rect x="-34" y="416" width="68" height="40" rx="8" fill="#1a1a22" stroke="#ffd977" stroke-width="4"/>')
    if glow:
        out.append('<rect x="-22" y="426" width="44" height="20" rx="4" class="fa2">' + blink(0.6) + '</rect>')
    return GOLD + "".join(out)


def browser(w=560, h=400, content="") -> str:
    """A browser window at (0,0) with a padlock in the address bar."""
    return (f'{shadow(w / 2, h + 20, w * 0.55, 18)}'
            f'<rect x="0" y="0" width="{w}" height="{h}" rx="24" fill="url(#steel)"/>'
            f'<rect x="0" y="0" width="{w}" height="70" rx="24" fill="#d9d9e2"/><rect x="0" y="46" width="{w}" height="24" fill="#d9d9e2"/>'
            + "".join(f'<circle cx="{32 + k * 30}" cy="35" r="10" fill="{c}"/>' for k, c in enumerate(("#ff5f57", "#febc2e", "#28c840")))
            + f'<rect x="130" y="16" width="{w - 160}" height="40" rx="20" fill="#fff"/>'
            f'<g transform="translate(158 36)"><path d="M-7 -2 v-6 a7 7 0 0 1 14 0 v6" fill="none" stroke="{GREEN}" stroke-width="4"/>'
            f'<rect x="-11" y="-3" width="22" height="17" rx="4" fill="{GREEN}"/></g>'
            f'<rect x="184" y="28" width="{w - 260}" height="16" rx="8" fill="#c8c8d2"/>'
            f'<g transform="translate(0 70)">{content}</g>')


def chat_screen(lock: bool = True) -> str:
    """Chat bubbles for a phone screen about 236 wide."""
    bubbles = [(16, 70, 160, "#2c2c36"), (70, 150, 150, "fa"), (16, 230, 180, "#2c2c36"), (90, 310, 130, "fa")]
    out = []
    for k, (x, y, w, c) in enumerate(bubbles):
        fill = f'class="{c}"' if c == "fa" else f'fill="{c}"'
        out.append(f'<g opacity="0">{fade(0.2 + k * 0.3, 0.25)}<rect x="{x}" y="{y}" width="{w}" height="56" rx="22" {fill}/>'
                   f'<rect x="{x + 18}" y="{y + 18}" width="{w - 40}" height="10" rx="5" fill="#fff" opacity="0.6"/>'
                   f'<rect x="{x + 18}" y="{y + 34}" width="{w - 80}" height="8" rx="4" fill="#fff" opacity="0.4"/></g>')
    if lock:
        out.append(f'<g transform="translate(118 40)"><path d="M-9 -2 v-8 a9 9 0 0 1 18 0 v8" fill="none" stroke="{GREEN}" stroke-width="5"/>'
                   f'<rect x="-14" y="-4" width="28" height="22" rx="5" fill="{GREEN}"/></g>')
    return "".join(out)


def server() -> str:
    """A server rack at (0,0), 280 wide and 560 tall."""
    units = []
    for i in range(6):
        y = 50 + i * 82
        units.append(f'<rect x="20" y="{y}" width="240" height="66" rx="10" fill="#15151b"/>'
                     + "".join(f'<rect x="{38 + k * 12}" y="{y + 14}" width="6" height="38" rx="3" fill="#3a3a46"/>' for k in range(6))
                     + "".join(f'<rect x="{124 + k * 24}" y="{y + 18}" width="18" height="30" rx="4" fill="#2a2a33"/>' for k in range(3))
                     + f'<circle cx="222" cy="{y + 24}" r="7" class="fa">{blink(0.4 + i * 0.11, i * 0.1)}</circle>'
                     + f'<circle cx="242" cy="{y + 24}" r="7" fill="{GREEN}">{blink(0.7, i * 0.17)}</circle>')
    return (f'{shadow(140, 585, 180, 18)}'
            f'<rect x="0" y="0" width="280" height="565" rx="22" fill="url(#metal)" stroke="#fff" stroke-opacity="0.3" stroke-width="4"/>'
            f'<rect x="12" y="10" width="256" height="10" rx="5" fill="#fff" opacity="0.14"/>' + "".join(units))


def person(shirt: str = "fa2", hair: str = "#2a1d18", skin: str = "#f2c6a0") -> str:
    """A person facing us, feet centre at (0,0), about 520 tall."""
    return f"""{shadow(0, 8, 110, 14)}
<rect x="-50" y="-230" width="42" height="236" rx="20" fill="#2b3550"/>
<rect x="8" y="-230" width="42" height="236" rx="20" fill="#2b3550"/>
<path d="M-84 -226 q0 -156 84 -162 q84 6 84 162 z" class="{shirt}"/>
<path d="M-84 -226 q0 -156 84 -162 q84 6 84 162 z" fill="#000" opacity="0.12"/>
<path d="M-70 -340 q-34 60 -30 126" fill="none" stroke="{skin}" stroke-width="28" stroke-linecap="round"/>
<path d="M70 -340 q34 60 30 126" fill="none" stroke="{skin}" stroke-width="28" stroke-linecap="round"/>
<rect x="-16" y="-410" width="32" height="34" rx="10" fill="{skin}" opacity="0.85"/>
<circle cx="0" cy="-458" r="62" fill="{skin}"/>
<path d="M-64 -462 q0 -70 64 -70 q64 0 64 70 q-20 -34 -64 -36 q-44 2 -64 36 z" fill="{hair}"/>
<circle cx="-22" cy="-452" r="7" fill="#1a1a1a"/><circle cx="22" cy="-452" r="7" fill="#1a1a1a"/>
<path d="M-16 -422 q16 10 32 0" fill="none" stroke="#7a3f30" stroke-width="5" stroke-linecap="round"/>"""


def magnifier(r: float = 80) -> str:
    return (f'<circle r="{r}" fill="#fff" fill-opacity="0.1" stroke="url(#steel)" stroke-width="{r * .18}"/>'
            f'<path d="M{-r * .5} {-r * .35} a{r * .62} {r * .62} 0 0 1 {r * .45} {-r * .3}" fill="none" stroke="#fff" stroke-opacity="0.7" stroke-width="{r * .08}" stroke-linecap="round"/>'
            f'<line x1="{r * .72}" y1="{r * .72}" x2="{r * 1.45}" y2="{r * 1.45}" stroke="url(#metal)" stroke-width="{r * .3}" stroke-linecap="round"/>'
            f'<line x1="{r * .72}" y1="{r * .72}" x2="{r * 1.45}" y2="{r * 1.45}" stroke="#fff" stroke-opacity="0.25" stroke-width="{r * .3}" stroke-linecap="round"/>')


def paper() -> str:
    """A research paper at (0,0), 240x310."""
    return (f'<rect x="0" y="0" width="240" height="310" rx="10" fill="url(#paper)"/>'
            f'<rect x="30" y="30" width="180" height="18" rx="6" fill="#333"/>'
            + "".join(f'<rect x="30" y="{70 + k * 24}" width="{180 - (k % 3) * 30}" height="10" rx="5" fill="#c9c5ba"/>' for k in range(4))
            + "".join(f'<circle cx="{60 + a * 36 + b * 12}" cy="{190 + b * 30}" r="6" fill="#555"/>' for a in range(4) for b in range(3))
            + '<rect x="30" y="276" width="140" height="10" rx="5" fill="#c9c5ba"/>')


def qmark(size: int = 170, cls: str = "fa2") -> str:
    return f'<text y="{size * 0.35:.0f}" font-size="{size}" font-weight="700" text-anchor="middle" class="display {cls}" filter="url(#glow)">?</text>'


# 1. An AI found a new attack on the locks built to survive quantum computers ------------------
beam = (f'<line x1="250" y1="560" x2="600" y2="560" class="sa2" stroke-width="14" stroke-dasharray="30 22" '
        f'stroke-linecap="round" opacity="0" filter="url(#glow)">{fade(1.0, 0.3)}'
        f'<animate attributeName="stroke-dashoffset" from="0" to="-52" dur="0.4s" repeatCount="indefinite"/></line>')
save(SLUG, "hook", f"""
{waves(250, 530, "sa2", 3, 30, 240, 2.0, 6, 0.6)}
{place(250, 70, 0.95, quantum())}
{beam}
{shake(place(580, 400, 1.08, padlock("h")), 1.1, 6)}
{pop(560, 350, bolt(), 1.3)}{pop(930, 470, bolt(), 1.6)}
{badge(500, 905, "NEW ATTACK", 2.0)}
""")

# 2. So... is your encryption broken? ----------------------------------------------------------
save(SLUG, "question", f"""
{bob(phone(120, 150, 300, 600, chat_screen()), 8, 3)}
{shake(place(570, 520, 0.8, padlock("q")), 1.6, 5)}
{pop(690, 260, qmark(230), 0.9)}
""")

# 3. No. The attack is real, but far too big to run today -------------------------------------
save(SLUG, "answer", f"""
<g opacity="0.4">{place(700, 70, 1.05, quantum(False))}</g>
<rect x="490" y="30" width="420" height="560" rx="30" fill="none" stroke="#fff" stroke-opacity="0.4" stroke-width="5" stroke-dasharray="22 16">
  <animate attributeName="stroke-dashoffset" from="0" to="-76" dur="1.2s" repeatCount="indefinite"/></rect>
{pop(700, 320, red_x(78), 0.9)}
{place(90, 420, 1.05, padlock("a"))}
{pop(400, 360, tick(62), 1.4)}
{badge(500, 890, "NOT BROKEN", 1.8)}
""")

# 4. Browsers and chat apps are switching to new lattice locks ----------------------------------
page = "".join(f'<rect x="40" y="{40 + k * 44}" width="{300 - k * 40}" height="20" rx="10" fill="#c8c8d2"/>' for k in range(3))
save(SLUG, "switch", f"""
{place(50, 140, 1.0, browser(560, 420, page))}
{bob(phone(680, 250, 270, 520, chat_screen(False)), 7, 3.2)}
{pop(450, 470, place(-90, -40, 0.55, padlock("s1")), 0.6)}
{pop(815, 560, place(-75, -30, 0.5, padlock("s2")), 1.0)}
{badge(500, 890, "NEW LATTICE LOCKS", 1.5)}
""")

# 5. A lattice is a grid of points across hundreds of dimensions --------------------------------
layers = "".join(
    f'<g opacity="0">{fade(0.6 + k * 0.4, 0.5, 0.35 - k * 0.08)}<g transform="translate({k * 26} {-k * 22})">'
    f'{lattice(500, 450, (110, 150, 850, 790), r=7, cls="fa2", lines=False, glow_wave=False)}</g></g>'
    for k in (3, 2, 1))
arrows = (draw("M500 430 L596 452", 0.8, 0.5, "nf sw", 9) + draw("M500 430 L534 522", 1.0, 0.5, "nf sw", 9)
          + f'<circle cx="500" cy="430" r="16" fill="#fff"/>')
save(SLUG, "grid", f"""
{layers}
<g><animateTransform attributeName="transform" type="rotate" values="-3 500 430;3 500 430;-3 500 430" dur="6s" repeatCount="indefinite"/>
{lattice(500, 430, (110, 130, 850, 790))}{arrows}</g>
{appear(label(500, 900, "Hundreds of dimensions", 54), 1.2)}
""")

# 6. Your secret key hides near one point, blurred with noise -----------------------------------
tx, ty = 500 + 96 + 34, 430 + 22 + 92     # the hidden lattice point
secret = (f'<g><animateTransform attributeName="transform" type="translate" '
          f'values="38 -26;30 -40;46 -18;26 -30;42 -36;38 -26" dur="0.9s" repeatCount="indefinite"/>'
          f'<circle cx="{tx}" cy="{ty}" r="22" class="fa2" filter="url(#glow)"/>'
          f'<circle cx="{tx}" cy="{ty}" r="10" fill="#fff"/></g>')
save(SLUG, "noise", f"""
{lattice(500, 430, (70, 70, 930, 790), r=8, glow_wave=False, op=0.8)}
<circle cx="{tx}" cy="{ty}" r="20" fill="#fff"/>
<circle cx="{tx + 38}" cy="{ty - 28}" r="80" fill="none" class="sa2" stroke-width="6" stroke-dasharray="14 12" opacity="0">{fade(0.6)}
  <animateTransform attributeName="transform" type="rotate" from="0 {tx + 38} {ty - 28}" to="360 {tx + 38} {ty - 28}" dur="8s" repeatCount="indefinite"/></circle>
{appear(secret, 0.3)}
{appear(label(500, 900, "Secret + random noise", 54, "fa2"), 1.0)}
""")

# 7. Finding that point is so hard even quantum computers were expected to get lost -------------
hops = "30 180;520 120;300 460;640 400;180 600;460 640;30 180"
cross = (f'<g><animateTransform attributeName="transform" type="translate" values="{hops}" dur="4.2s" repeatCount="indefinite"/>'
         f'<circle cx="0" cy="0" r="46" fill="none" class="sa2" stroke-width="7"/>'
         f'<path d="M-66 0 h30 M36 0 h30 M0 -66 v30 M0 36 v30" class="sa2" stroke-width="7" stroke-linecap="round"/></g>')
save(SLUG, "lost", f"""
{lattice(560, 520, (300, 120, 930, 800), r=8, glow_wave=False, op=0.85)}
<g transform="translate(300 0)">{cross}</g>
{place(160, 120, 0.6, quantum())}
{pop(390, 760, qmark(130), 0.8)}{pop(860, 120, qmark(110), 1.4)}{pop(870, 790, qmark(120), 2.0)}
""")

# 8. Anthropic says unreleased Claude models helped find a quantum shortcut ----------------------
slow = ("M520 760 L560 640 L470 600 L600 520 L520 440 L660 400 L600 300 L760 270 L700 180 L860 150")
save(SLUG, "shortcut", f"""
{waves(170, 280, "sa", 3, 20, 220, 2.0, 6, 0.6)}
{place(30, 230, 0.95, server())}
{lattice(690, 460, (420, 110, 950, 800), r=7, glow_wave=False, op=0.7)}
<path d="{slow}" fill="none" stroke="#fff" stroke-opacity="0.35" stroke-width="6" stroke-dasharray="12 12"/>
{draw("M520 760 L860 150", 0.8, 0.9, "nf sa2", 14, 'filter="url(#glow)"')}
{pop(520, 760, '<circle r="22" fill="#fff"/>', 0.4)}
{pop(860, 150, '<circle r="30" class="fa2" filter="url(#glow)"/><circle r="12" fill="#fff"/>', 1.6)}
{appear(label(690, 890, "Quantum shortcut", 54, "fa2"), 1.4)}
""")

# 9. But here's the part most people miss: it exploits a repeating pattern ----------------------
save(SLUG, "pattern", f"""
{place(250, 330, 1.6, padlock("p", face="tiles"))}
{bob(place(735, 290, 1.0, magnifier(90)), 10, 3)}
{appear(label(500, 930, "The same block, repeated", 54, "fa2"), 0.8)}
""")

# 10. It only beats older attacks on locks far bigger than ours ---------------------------------
save(SLUG, "bigger", f"""
<rect x="40" y="770" width="920" height="10" rx="5" fill="#fff" opacity="0.18"/>
{place(70, 640, 0.42, padlock("b1"))}
{place(250, 580, 0.66, padlock("b2"))}
{shake(place(540, 450, 1.08, padlock("b3")), 1.0, 5)}
{pop(700, 300, bolt(), 0.9)}{pop(600, 340, bolt(), 1.2)}{pop(820, 330, bolt(), 1.5)}
{pop(133, 570, tick(40), 0.5)}
{appear(label(190, 850, "Locks in use", 44), 0.4)}
{appear(label(705, 850, "Far bigger locks", 44, "fa2"), 1.0)}
""")

# 11. For today's smallest lock: far more than 2^1000 quantum steps ------------------------------
save(SLUG, "cost", f"""
{place(200, 110, 0.78, quantum())}
{appear('<text x="700" y="430" font-size="230" text-anchor="middle" class="display fa">2<tspan font-size="120" dy="-110">1000</tspan></text>', 0.4)}
{appear(label(680, 530, "quantum steps, at least", 46), 0.8)}
<rect x="120" y="760" width="560" height="40" rx="20" fill="#fff" opacity="0.12"/>
<rect x="120" y="760" width="40" height="40" rx="20" class="fa"><animate attributeName="width" from="40" to="70" dur="6s" fill="freeze"/></rect>
{place(730, 650, 0.58, padlock("c"))}
{pop(900, 640, tick(40), 1.6)}
""")

# 12. Twenty-one cryptographers reviewed it, advice: keep switching -----------------------------
crowd = "".join(place(x, 830, 0.74, person(*p)) for x, p in (
    (170, ("fa2", "#2a1d18", "#f2c6a0")), (390, ("fa", "#111", "#8d5a3c")),
    (610, ("fa2", "#6b4a2a", "#e8b48c")), (830, ("fa", "#3a2a20", "#c48a62"))))
save(SLUG, "reviewers", f"""
{bob(place(330, 40, 0.95, paper()), 6, 3)}
{bob(place(560, 210, 0.75, magnifier(80)), 8, 2.4)}
{pop(640, 70, tick(46), 1.0)}
{crowd}
<rect x="50" y="700" width="900" height="34" rx="10" fill="#6b4a32"/>
<rect x="80" y="734" width="840" height="100" fill="#4a3324"/>
{badge(500, 920, "21 CRYPTOGRAPHERS", 0.6)}
""")

# 13. Pick the strongest setting, and pair it with a different kind of lock ----------------------
links = "".join(
    f'<ellipse cx="{410 + k * 44}" cy="{300 + (k % 2) * 4}" rx="30" ry="{18 if k % 2 else 22}" fill="none" stroke="url(#steel)" stroke-width="11"/>'
    for k in range(5))
save(SLUG, "hybrid", f"""
{place(80, 330, 1.0, padlock("hy"))}
{place(640, 330, 1.0, combo_lock())}
<g opacity="0">{fade(0.6)}{links}</g>
<rect x="200" y="800" width="600" height="20" rx="10" fill="#fff" opacity="0.15"/>
<rect x="200" y="800" width="60" height="20" rx="10" class="fa"><animate attributeName="width" from="60" to="600" begin="1.0s" dur="1.0s" fill="freeze"/></rect>
<circle cx="220" cy="810" r="30" fill="url(#steel)"><animate attributeName="cx" from="220" to="790" begin="1.0s" dur="1.0s" fill="freeze"/></circle>
{appear(label(500, 900, "Strongest setting", 50, "fa"), 1.3)}
""")

# 14. Safe today, but AI is now hunting for cracks in the math ----------------------------------
crack = draw("M600 220 L650 300 L620 360 L700 430 L670 500 L760 590", 1.2, 1.4, "nf", 9, f'stroke="{RED}" filter="url(#glow)"')
scan = (f'<g><animateTransform attributeName="transform" type="translate" values="620 300;760 430;640 520;780 260;620 300" '
        f'dur="5s" repeatCount="indefinite"/>{magnifier(85)}</g>')
save(SLUG, "payoff", f"""
{bob(phone(70, 170, 290, 560, chat_screen()), 7, 3)}
{pop(215, 790, tick(44), 0.5)}
{lattice(690, 420, (450, 120, 940, 720), r=7, glow_wave=False, op=0.75)}
{crack}
{scan}
{appear(label(690, 880, "AI is hunting for cracks", 48, "fa2"), 1.0)}
""")
