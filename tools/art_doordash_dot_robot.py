"""Illustrations for the 'doordash-dot-robot' video. Run:  python tools/art_doordash_dot_robot.py

Objects (DoorDash's Dot robot from the side and from above, a person, a car, a drone, a pizza box) are
drawn once in their own coordinates and placed with place(), so every scene can reuse them.
"""
from artlib import appear, badge, bob, fade, label, phone, pop, save, shadow, waves

SLUG = "doordash-dot-robot"
RED = "#ff3b1f"
GREEN = "#3ddc84"
AMBER = "#ff9a1f"

EXTRA_DEFS = """<defs>
<linearGradient id="dotbody" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ffffff"/><stop offset="0.6" stop-color="#dcdce4"/><stop offset="1" stop-color="#a9a9b6"/></linearGradient>
<linearGradient id="cavity" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#050507"/><stop offset="1" stop-color="#1d1d24"/></linearGradient>
<linearGradient id="cardboard" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#e2ae72"/><stop offset="1" stop-color="#b47a42"/></linearGradient>
<linearGradient id="road" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#2c2c36" stop-opacity="0"/><stop offset="0.1" stop-color="#2c2c36"/><stop offset="0.9" stop-color="#2c2c36"/><stop offset="1" stop-color="#2c2c36" stop-opacity="0"/></linearGradient>
<linearGradient id="beam" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#fff6d0" stop-opacity="0.55"/><stop offset="1" stop-color="#fff6d0" stop-opacity="0"/></linearGradient>
<linearGradient id="carpaint" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#6fa8ff"/><stop offset="1" stop-color="#2a56b0"/></linearGradient>
</defs>"""


def place(x: float, y: float, s: float, inner: str) -> str:
    return f'<g transform="translate({x} {y}) scale({s})">{inner}</g>'


def scene(name: str, body: str) -> None:
    save(SLUG, name, EXTRA_DEFS + body)


# ---------------------------------------------------------------------------------------------
def wheel(x: float, y: float, r: float, spin: bool = True, dur: float = 0.8) -> str:
    rot = (f'<animateTransform attributeName="transform" type="rotate" from="0" to="360" dur="{dur}s" '
           f'repeatCount="indefinite"/>') if spin else ""
    spokes = "".join(f'<rect x="{-r * 0.08:.1f}" y="{-r * 0.56:.1f}" width="{r * 0.16:.1f}" height="{r * 1.12:.1f}" '
                     f'rx="{r * 0.08:.1f}" fill="#6a6a78" transform="rotate({a})"/>' for a in (0, 60, 120))
    return (f'<g transform="translate({x} {y})"><circle r="{r}" fill="#15151a"/>'
            f'<circle r="{r * 0.64:.1f}" fill="url(#steel)"/><g>{rot}{spokes}</g>'
            f'<circle r="{r * 0.2:.1f}" fill="#3a3a46"/></g>')


def cam(x: float, y: float, r: float = 9) -> str:
    return (f'<circle cx="{x}" cy="{y}" r="{r}" fill="#0a0a0d" stroke="#6a6a78" stroke-width="3"/>'
            f'<circle cx="{x - r * 0.3:.1f}" cy="{y - r * 0.3:.1f}" r="{r * 0.3:.1f}" fill="#fff" opacity="0.6"/>')


def pizza_box(x: float, y: float, w: float, h: float) -> str:
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="5" fill="url(#cardboard)" stroke="#7a4f24" stroke-width="3"/>'
            f'<rect x="{x + 6}" y="{y + 4}" width="{w - 12}" height="{max(3, h * 0.14):.0f}" rx="2" fill="#f3cf9a" opacity="0.7"/>')


def dot(open_box: bool = False, spin: bool = True, alarm: bool = False) -> str:
    """DoorDash's Dot, side view facing right. (0,0) = ground centre. Fits in x -240..240, y -575..0."""
    if alarm:
        led = (f'<rect x="-170" y="-350" width="300" height="20" rx="10" fill="{RED}">'
               f'<animate attributeName="opacity" values="1;0.25;1" dur="0.5s" repeatCount="indefinite"/></rect>')
    else:
        led = ('<rect x="-170" y="-350" width="300" height="20" rx="10" class="fa"/>'
               '<rect y="-347" width="44" height="14" rx="7" fill="#fff" opacity="0.7">'
               '<animate attributeName="x" values="-166;82;-166" dur="2s" repeatCount="indefinite"/></rect>')
    if open_box:
        door = (f'<rect x="-190" y="-300" width="300" height="160" rx="22" fill="url(#cavity)" stroke="#6a6a78" stroke-width="5"/>'
                f'{pizza_box(-160, -176, 240, 30)}{pizza_box(-154, -206, 228, 30)}{pizza_box(-148, -236, 216, 30)}'
                f'<polygon points="-40,-284 -170,-146 90,-146" class="fa" opacity="0.15">'
                f'<animate attributeName="opacity" values="0.08;0.3;0.08" dur="1.2s" repeatCount="indefinite"/></polygon>'
                f'<path d="M-56 -296 a16 16 0 0 0 32 0 z" fill="#3a3a46"/>'
                f'<circle cx="-40" cy="-290" r="6" fill="{RED}"><animate attributeName="opacity" values="1;0.2;1" dur="0.8s" repeatCount="indefinite"/></circle>')
    else:
        door = ('<rect x="-190" y="-300" width="300" height="160" rx="22" fill="none" stroke="#9a9aa8" stroke-width="5"/>'
                '<rect x="-70" y="-168" width="70" height="12" rx="6" fill="#6a6a78"/>')
    return f"""{shadow(0, 2, 250, 24)}
<line x1="-205" y1="-330" x2="-205" y2="-540" stroke="#d8d8e0" stroke-width="9" stroke-linecap="round"/>
<rect x="-223" y="-578" width="36" height="44" rx="11" fill="{AMBER}" filter="url(#glow)">
  <animate attributeName="opacity" values="1;0.35;1" dur="0.9s" repeatCount="indefinite"/></rect>
<rect x="-235" y="-332" width="470" height="244" rx="58" fill="url(#dotbody)" stroke="#fff" stroke-opacity="0.6" stroke-width="3"/>
<rect x="-226" y="-206" width="452" height="16" fill="{RED}"/>
<rect x="-224" y="-132" width="448" height="44" rx="18" fill="#2a2a32"/>
{door}
<rect x="138" y="-304" width="88" height="84" rx="28" fill="url(#screen)" stroke="#000" stroke-width="3"/>
<g class="fa2"><rect x="158" y="-284" width="14" height="40" rx="7"/><rect x="192" y="-284" width="14" height="40" rx="7"/>
  <animate attributeName="opacity" values="1;1;0.1;1" keyTimes="0;0.9;0.95;1" dur="3s" repeatCount="indefinite"/></g>
{led}
<rect x="150" y="-374" width="56" height="44" rx="10" fill="url(#metal)"/>
<ellipse cx="178" cy="-374" rx="28" ry="8" fill="#5a5a68"/>
<rect x="153" y="-362" width="50" height="9" rx="4" class="fa2"><animate attributeName="opacity" values="1;0.3;1" dur="0.6s" repeatCount="indefinite"/></rect>
{cam(214, -176)}{cam(-218, -250)}{cam(-20, -110, 8)}
<rect x="214" y="-162" width="22" height="34" rx="8" fill="#fff6d0" filter="url(#glow)"/>
{wheel(-150, -60, 60, spin)}{wheel(150, -60, 60, spin)}"""


def dot_top() -> str:
    """Dot seen from above, facing +x. (0,0) = centre, about 130x96."""
    tyres = "".join(f'<rect x="{x}" y="{y}" width="30" height="12" rx="5" fill="#15151a"/>' for x in (-48, 22) for y in (-50, 38))
    return (f'{tyres}<rect x="-62" y="-42" width="124" height="84" rx="22" fill="url(#dotbody)" stroke="#fff" stroke-width="2"/>'
            f'<rect x="-44" y="-6" width="80" height="12" rx="6" class="fa"/>'
            f'<rect x="40" y="-34" width="18" height="68" rx="8" fill="#0a0a0d"/>'
            f'<circle cx="58" cy="-28" r="7" fill="#fff6d0" filter="url(#glow)"/><circle cx="58" cy="28" r="7" fill="#fff6d0" filter="url(#glow)"/>')


def person(color: str = "#5a8dee", vest: bool = False, arms: str = "down") -> str:
    """A stylised standing person (no face). (0,0) = between the feet, about 420 tall."""
    if arms == "up":
        arm = ('<rect x="40" y="-330" width="30" height="130" rx="15" fill="{c}" transform="rotate(-60 55 -320)"/>'
               '<rect x="-70" y="-330" width="30" height="130" rx="15" fill="{c}" transform="rotate(-40 -55 -320)"/>')
    else:
        arm = ('<rect x="52" y="-325" width="30" height="150" rx="15" fill="{c}" transform="rotate(-8 67 -320)"/>'
               '<rect x="-82" y="-325" width="30" height="150" rx="15" fill="{c}" transform="rotate(8 -67 -320)"/>')
    stripes = ('<rect x="-56" y="-292" width="112" height="12" fill="#e8ff5a"/>'
               '<rect x="-56" y="-240" width="112" height="12" fill="#e8ff5a"/>') if vest else ""
    return (f'{shadow(0, 0, 80, 14)}'
            f'<rect x="-36" y="-190" width="30" height="190" rx="14" fill="#2a2a38"/>'
            f'<rect x="6" y="-190" width="30" height="190" rx="14" fill="#2a2a38"/>'
            f'{arm.format(c=color)}'
            f'<rect x="-56" y="-340" width="112" height="170" rx="42" fill="{color}"/>{stripes}'
            f'<circle cy="-385" r="44" fill="#c99a76"/>'
            f'<path d="M-44 -392 a44 44 0 0 1 88 0 q-44 -16 -88 0 z" fill="#2a1d14"/>')


def car() -> str:
    """A small car, side view facing right. (0,0) = ground centre, about 320 wide, 140 tall."""
    return (f'{shadow(0, 2, 170, 16)}'
            f'<path d="M-160 -40 q0 -40 40 -46 l50 -50 h120 l60 50 q50 6 50 46 v10 h-320 z" fill="url(#carpaint)" stroke="#fff" stroke-opacity="0.35" stroke-width="3"/>'
            f'<path d="M-58 -88 l38 -38 h46 v38 z M40 -88 v-38 h22 l42 38 z" fill="#bfe6ff" opacity="0.85"/>'
            f'{wheel(-95, -28, 30, True, 0.5)}{wheel(100, -28, 30, True, 0.5)}'
            f'<rect x="146" y="-62" width="14" height="14" rx="4" fill="#fff6d0"/>')


def drone() -> str:
    """A delivery drone from the side. (0,0) = centre, about 300 wide."""
    rotors = "".join(
        f'<line x1="{x}" y1="-10" x2="{x}" y2="-36" stroke="#8a8a96" stroke-width="6"/>'
        f'<ellipse cx="{x}" cy="-40" rx="56" ry="6" fill="#d8d8e0" opacity="0.7">'
        f'<animate attributeName="rx" values="56;12;56" dur="0.18s" repeatCount="indefinite"/></ellipse>'
        for x in (-120, 120))
    return (f'<line x1="-120" y1="-10" x2="120" y2="-10" stroke="url(#metal)" stroke-width="14" stroke-linecap="round"/>'
            f'{rotors}<rect x="-55" y="-30" width="110" height="52" rx="18" fill="url(#steel)"/>'
            f'<circle cx="34" cy="-4" r="8" fill="#0a0a0d"/>'
            f'<line x1="0" y1="22" x2="0" y2="56" stroke="#8a8a96" stroke-width="4"/>'
            f'{pizza_box(-38, 56, 76, 26)}')


def static_badge(cx: float, cy: float, text: str, size: int = 46, cls: str = "fa") -> str:
    """A badge that is already on screen from frame one (for the hook and the loop)."""
    w = len(text) * size * 0.6 + 90
    return (f'<g transform="translate({cx} {cy})"><rect x="{-w / 2:.0f}" y="{-size * 1.05:.0f}" width="{w:.0f}" '
            f'height="{size * 2.1:.0f}" rx="20" class="{cls}"/><text x="0" y="{size * 0.35:.0f}" font-size="{size}" '
            f'font-weight="700" text-anchor="middle" style="fill:#0a0a0a">{text}</text></g>')


# 1. Hook (and loop): a convoy of Dots crossing a Phoenix street at night, no driver -------------------
def buildings() -> str:
    out = []
    for x, w, h in ((40, 150, 260), (200, 120, 200), (330, 170, 300), (520, 130, 220), (660, 160, 280), (830, 130, 230)):
        out.append(f'<rect x="{x}" y="{700 - h}" width="{w}" height="{h}" rx="8" fill="#1d1d26"/>')
        for i in range(w // 40):
            for j in range(h // 60):
                if (i * 3 + j * 5 + x) % 4:
                    continue
                out.append(f'<rect x="{x + 16 + i * 40}" y="{700 - h + 24 + j * 60}" width="18" height="24" rx="3" fill="#ffd27a" opacity="0.75">'
                           f'<animate attributeName="opacity" values="0.75;0.3;0.75" dur="{2 + (i + j) % 3}s" repeatCount="indefinite"/></rect>')
    return "".join(out)


DASHES = "".join(f'<rect x="{x}" y="962" width="70" height="12" rx="6" fill="#e8e8ef" opacity="0.8"/>' for x in range(-200, 1200, 160))
ZEBRA = "".join(f'<polygon points="{x},880 {x + 40},880 {x + 20},945 {x - 20},945" fill="#e8e8ef" opacity="0.55"/>' for x in range(60, 960, 90))

HOOK = f"""
{buildings()}
<rect x="0" y="700" width="1000" height="300" fill="url(#road)"/>
<g opacity="0.9">{ZEBRA}</g>
<g>{DASHES}<animateTransform attributeName="transform" type="translate" from="0 0" to="-160 0" dur="0.6s" repeatCount="indefinite"/></g>
<line x1="930" y1="720" x2="930" y2="420" stroke="#55555f" stroke-width="12"/>
<path d="M930 420 q0 -26 -40 -26 h-30" fill="none" stroke="#55555f" stroke-width="12"/>
<ellipse cx="856" cy="400" rx="30" ry="12" fill="#ffe7a8" filter="url(#glow)"/>
{bob(place(150, 760, 0.38, dot()), 4, 1.1)}
{bob(place(760, 750, 0.34, dot()), 4, 1.3, 0.4)}
<polygon points="718,758 960,700 960,900 718,790" fill="url(#beam)"/>
{bob(place(490, 905, 0.95, dot()), 5, 0.9)}
<text x="500" y="150" font-size="104" text-anchor="middle" class="display fw">DOORDASH DOT</text>
{static_badge(500, 262, "1 IN 10: NO DRIVER", 50)}
"""
scene("hook", HOOK)

# 2. A 350-pound robot that drives itself: Dot on a floor scale next to a person -------------------------
READOUT = "".join(
    f'<text x="0" y="22" font-size="64" font-weight="700" text-anchor="middle" class="fa" opacity="0">'
    f'<set attributeName="opacity" to="1" begin="{b}s"/>' + (f'<set attributeName="opacity" to="0" begin="{e}s"/>' if e else "")
    + f'{n}</text>'
    for n, b, e in (("0", 0.0, 0.5), ("120", 0.5, 0.9), ("260", 0.9, 1.3), ("350 LB", 1.3, None)))
scene("weight", f"""
<rect x="150" y="840" width="560" height="40" rx="14" fill="url(#metal)" stroke="#fff" stroke-opacity="0.3" stroke-width="3"/>
<g transform="translate(430 940)"><rect x="-150" y="-44" width="300" height="88" rx="18" fill="url(#screen)" stroke="#55555f" stroke-width="4"/>{READOUT}</g>
<g><animateTransform attributeName="transform" type="translate" values="0 -60;0 0;0 -6;0 0" keyTimes="0;0.5;0.75;1" dur="0.7s" fill="freeze"/>
{place(430, 840, 0.95, dot(spin=False))}</g>
{place(840, 880, 0.78, person("#5a8dee"))}
{appear(label(500, 150, "Drives itself", 70, "display fw"), 0.4)}
""")

# 3. So how does it find your door? A top-down neighbourhood map with a route ----------------------------
def house_top(x: float, y: float, roof: str = "#b85c3c", glow: bool = False) -> str:
    ring = (f'<rect x="{x - 14}" y="{y - 14}" width="118" height="108" rx="16" fill="none" class="sa" stroke-width="7">'
            f'<animate attributeName="opacity" values="1;0.3;1" dur="0.8s" repeatCount="indefinite"/></rect>') if glow else ""
    return (f'{ring}<rect x="{x}" y="{y}" width="90" height="80" rx="6" fill="{roof}"/>'
            f'<polygon points="{x},{y} {x + 45},{y + 40} {x},{y + 80}" fill="#000" opacity="0.18"/>'
            f'<polygon points="{x + 90},{y} {x + 45},{y + 40} {x + 90},{y + 80}" fill="#fff" opacity="0.12"/>'
            f'<line x1="{x + 45}" y1="{y + 4}" x2="{x + 45}" y2="{y + 76}" stroke="#000" stroke-opacity="0.3" stroke-width="3"/>')


ROUTE = "M70 400 H640 V700 H800"
HOUSES = "".join(house_top(x, y, c) for x, y, c in (
    (110, 250, "#b85c3c"), (240, 250, "#8f6a4a"), (390, 250, "#6a7a8f"), (110, 480, "#7a5a8f"), (260, 480, "#b85c3c"),
    (420, 480, "#8f6a4a"), (700, 250, "#6a7a8f"), (830, 250, "#b85c3c"), (700, 480, "#8f6a4a"), (110, 760, "#6a7a8f"),
    (300, 760, "#b85c3c"), (460, 760, "#7a5a8f")))
scene("question", f"""
<g stroke="#3a3a46" stroke-width="64" stroke-linecap="round" fill="none">
  <path d="M50 400 H950"/><path d="M50 700 H950"/><path d="M640 200 V920"/></g>
<g stroke="#e8e8ef" stroke-width="5" stroke-dasharray="22 22" fill="none" opacity="0.5">
  <path d="M50 400 H950"/><path d="M50 700 H950"/><path d="M640 200 V920"/></g>
{HOUSES}
{house_top(800, 760, "#c9a14a", glow=True)}
<path d="{ROUTE}" class="nf sa" stroke-width="10" stroke-dasharray="4 20" stroke-linecap="round" opacity="0.9">
  <animate attributeName="stroke-dashoffset" from="0" to="-48" dur="0.5s" repeatCount="indefinite"/></path>
<g><animateMotion path="{ROUTE}" dur="3.2s" rotate="auto" fill="freeze"/><g transform="scale(0.9)">{dot_top()}</g></g>
{bob(f'<g transform="translate(845 772)"><path d="M0 0 C-50 -60 -46 -120 0 -120 C46 -120 50 -60 0 0 z" class="fa2"/><circle cy="-80" r="18" fill="#fff"/></g>', 10, 1.4)}
{pop(500, 110, '<circle r="76" class="fa"/><text y="48" font-size="140" font-weight="700" text-anchor="middle" style="fill:#0a0a0a">?</text>', 0.5)}
""")

# 4. Nine cameras, four radars and three lidars watch every side ------------------------------------------
LASER = "".join(f'<line x1="0" y1="0" x2="250" y2="0" class="sa2" stroke-width="4" stroke-dasharray="3 10" opacity="0.8" transform="rotate({a})"/>'
                for a in (0, 120, 240))
CONE = ('<path d="M0 0 l-44 -110 h88 z" fill="#ff7a1f"/><rect x="-60" y="-8" width="120" height="16" rx="6" fill="#ff7a1f"/>'
        '<path d="M-26 -66 h52 l-8 -20 h-36 z" fill="#fff"/>')
HITS = "".join(f'<circle cx="{x}" cy="{y}" r="7" class="fa2" opacity="0"><animate attributeName="opacity" values="0;1;0" '
               f'begin="{0.3 + k * 0.25:.2f}s" dur="1.2s" repeatCount="indefinite"/></circle>'
               for k, (x, y) in enumerate(((862, 812), (900, 792), (876, 850), (912, 845), (890, 880))))
scene("sensors", f"""
{place(880, 896, 1.0, CONE)}
{HITS}
<polygon points="732,672 960,560 960,800" class="fa" opacity="0.14"><animate attributeName="opacity" values="0.08;0.22;0.08" dur="1.5s" repeatCount="indefinite"/></polygon>
{place(430, 900, 1.3, dot(spin=False))}
{waves(735, 640, "sa", 3, 20, 220, 1.8, 6)}
<g transform="translate(661 414)"><g>{LASER}<animateTransform attributeName="transform" type="rotate" from="0" to="360" dur="1.4s" repeatCount="indefinite"/></g></g>
{appear(label(500, 110, "9 cameras · 4 radars · 3 lidars", 50, "fw"), 0.3)}
""")

# 5. It switches between road, bike lane and crosswalk, at up to twenty miles an hour --------------------
def bike_mark(x: float, y: float) -> str:
    return (f'<g transform="translate({x} {y})" fill="none" stroke="#e8e8ef" stroke-width="5" opacity="0.8">'
            f'<circle cx="-24" cy="8" r="16"/><circle cx="24" cy="8" r="16"/><path d="M-24 8 L-6 -14 H14 L24 8 M-6 -14 L4 8 H-24"/></g>')


LANE_PATH = "M80 450 H300 C360 450 360 580 420 580 H640 C700 580 690 540 690 500 V250"
STRIPES = "".join(f'<rect x="610" y="{y}" width="160" height="26" rx="4" fill="#e8e8ef" opacity="0.85"/>' for y in range(236, 520, 50))
scene("lanes", f"""
<rect x="40" y="220" width="920" height="300" rx="30" fill="#33333d"/>
<path d="M60 370 H940" stroke="#ffd24a" stroke-width="6" stroke-dasharray="40 30"/>
<rect x="40" y="520" width="920" height="120" fill="#2f7a4f"/>
<rect x="40" y="640" width="920" height="12" fill="#d8d8e0"/>
<rect x="40" y="652" width="920" height="110" rx="20" fill="#8a8a96"/>
{STRIPES}
{bike_mark(200, 580)}{bike_mark(860, 580)}
<g><animateMotion path="M1000 295 H-120" dur="2.6s" repeatCount="indefinite"/>
  <g transform="scale(-1 1)"><rect x="-80" y="-42" width="160" height="84" rx="24" fill="url(#carpaint)"/><rect x="-20" y="-34" width="56" height="68" rx="12" fill="#bfe6ff" opacity="0.7"/></g></g>
<path d="{LANE_PATH}" class="nf sa" stroke-width="8" stroke-dasharray="4 18" stroke-linecap="round" opacity="0.7"/>
<g><animateMotion path="{LANE_PATH}" dur="3.6s" rotate="auto" repeatCount="indefinite"/>{dot_top()}</g>
{badge(500, 880, "UP TO 20 MPH", 0.6)}
""")

# 6. But one camera points the other way: into the food box --------------------------------------------
SCAN = ('<line x1="300" y1="0" x2="700" y2="0" class="sa" stroke-width="5" opacity="0.8">'
        '<animateTransform attributeName="transform" type="translate" values="0 360;0 690;0 360" dur="2s" repeatCount="indefinite"/></line>')
scene("inside", f"""
{shadow(500, 790, 380, 28)}
<rect x="140" y="200" width="720" height="580" rx="50" fill="url(#dotbody)" stroke="#fff" stroke-width="3"/>
<rect x="140" y="560" width="720" height="22" fill="{RED}"/>
<rect x="196" y="256" width="608" height="470" rx="26" fill="url(#cavity)" stroke="#55555f" stroke-width="6"/>
{pizza_box(250, 640, 500, 70)}{pizza_box(262, 570, 476, 70)}{pizza_box(274, 500, 452, 70)}
<polygon points="500,300 236,720 764,720" class="fa" opacity="0.15"><animate attributeName="opacity" values="0.08;0.28;0.08" dur="1.4s" repeatCount="indefinite"/></polygon>
{SCAN}
<path d="M454 262 a46 46 0 0 0 92 0 z" fill="#2a2a32" stroke="#6a6a78" stroke-width="4"/>
<circle cx="500" cy="282" r="16" fill="#0a0a0d"/><circle cx="494" cy="276" r="5" fill="#fff" opacity="0.7"/>
<circle cx="580" cy="276" r="9" fill="{RED}"><animate attributeName="opacity" values="1;0.2;1" dur="0.8s" repeatCount="indefinite"/></circle>
{appear(label(500, 900, "A camera inside the box", 56, "fw"), 0.5)}
""")

# 7. It's there so small children can't climb inside ------------------------------------------------------
scene("child", f"""
{place(380, 900, 1.0, dot(open_box=True, spin=False, alarm=True))}
<g><animateTransform attributeName="transform" type="translate" values="90 0;0 0;0 0;14 0" keyTimes="0;0.5;0.8;1" dur="1.6s" fill="freeze"/>
{place(790, 900, 0.6, person("#f0a03c", arms="up"))}</g>
{waves(380, 560, "sa2", 2, 40, 260, 1.2, 6)}
{pop(640, 520, f'<circle r="44" fill="{RED}"/><path d="M-18 -18 L18 18 M18 -18 L-18 18" stroke="#fff" stroke-width="11" stroke-linecap="round"/>', 1.1)}
{badge(500, 190, "KIDS STAY OUT", 0.9, "fa2")}
""")

# 8. Tip one over, and a human crew comes to flip it back -------------------------------------------------
scene("flip", f"""
<rect x="30" y="860" width="940" height="20" rx="10" fill="#55555f" opacity="0.7"/>
<g><animateTransform attributeName="transform" type="translate" values="440 0;440 0;640 0" keyTimes="0;0.5;1" dur="3s" fill="freeze"/>
{appear(place(0, 870, 0.85, person("#3a6ad8", vest=True, arms="up")), 0.5)}</g>
<g transform="translate(300 860) scale(0.8)"><g>
  <animateTransform attributeName="transform" type="rotate" values="90 235 0;90 235 0;0 235 0" keyTimes="0;0.5;1" dur="3s" fill="freeze"/>
  {dot()}</g></g>
{badge(500, 190, "FLIPPED BACK UP", 2.8)}
""")

# 9. So an AI now picks a driver, a Dot or a drone for each order ----------------------------------------
ORDER_SCREEN = ('<rect x="20" y="70" width="196" height="26" rx="8" fill="#fff" opacity="0.85"/>'
                '<rect x="20" y="110" width="140" height="18" rx="8" fill="#fff" opacity="0.4"/>'
                '<g transform="translate(118 260)"><path d="M0 -90 L80 70 Q0 100 -80 70 Z" fill="#f3c25a"/>'
                '<path d="M-80 70 Q0 100 80 70 L86 82 Q0 116 -86 82 Z" fill="#c98f55"/>'
                '<circle cx="-14" cy="0" r="14" fill="#d8452e"/><circle cx="22" cy="40" r="14" fill="#d8452e"/><circle cx="-30" cy="52" r="12" fill="#d8452e"/></g>'
                '<rect x="30" y="380" width="176" height="46" rx="23" class="fa"/>')
PINS = "".join(f'<rect x="{-62 + i * 34}" y="-92" width="14" height="22" rx="4" fill="#9a9aa8"/>'
               f'<rect x="{-62 + i * 34}" y="70" width="14" height="22" rx="4" fill="#9a9aa8"/>'
               f'<rect x="-92" y="{-62 + i * 34}" width="22" height="14" rx="4" fill="#9a9aa8"/>'
               f'<rect x="70" y="{-62 + i * 34}" width="22" height="14" rx="4" fill="#9a9aa8"/>' for i in range(5))
CHIP = (f'{PINS}<rect x="-72" y="-72" width="144" height="144" rx="18" fill="url(#metal)" stroke="#fff" stroke-opacity="0.35" stroke-width="3"/>'
        f'<text y="26" font-size="72" font-weight="700" text-anchor="middle" class="fa">AI</text>')
TARGETS = ((660, 290), (660, 560), (660, 810))


def pick(k: int) -> str:
    x1, y1 = TARGETS[k]
    path = f"M550 540 L{x1} {y1}"
    b = k * 1.0
    return (f'<path d="{path}" class="nf sw" stroke-width="5" stroke-dasharray="8 12" opacity="0.4"/>'
            f'<circle r="18" class="fa2" filter="url(#glow)" opacity="0">'
            f'<animateMotion path="{path}" keyPoints="0;1;1" keyTimes="0;0.25;1" calcMode="linear" begin="{b}s" dur="3s" repeatCount="indefinite"/>'
            f'<animate attributeName="opacity" values="0;1;1;0;0" keyTimes="0;0.03;0.3;0.33;1" begin="{b}s" dur="3s" repeatCount="indefinite"/></circle>')


def glow_ring(cx: float, cy: float, rx: float, ry: float, k: int) -> str:
    return (f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" class="nf sa2" stroke-width="7" opacity="0">'
            f'<animate attributeName="opacity" values="0;0;1;1;0;0" keyTimes="0;0.2;0.25;0.32;0.36;1" begin="{k * 1.0}s" dur="3s" repeatCount="indefinite"/></ellipse>')


scene("dispatch", f"""
{phone(40, 300, 260, 480, ORDER_SCREEN)}
<path d="M300 540 H400" class="nf sa" stroke-width="7" stroke-dasharray="6 12"><animate attributeName="stroke-dashoffset" from="0" to="-36" dur="0.5s" repeatCount="indefinite"/></path>
{pick(0)}{pick(1)}{pick(2)}
{place(480, 540, 1.0, CHIP)}
{glow_ring(810, 255, 165, 95, 0)}{glow_ring(810, 515, 140, 135, 1)}{glow_ring(810, 805, 160, 100, 2)}
{place(810, 320, 0.85, car())}
{place(810, 640, 0.42, dot())}
{bob(place(810, 790, 0.85, drone()), 10, 1.2)}
{appear(label(500, 150, "Driver, Dot or drone?", 60, "display fw"), 0.3)}
""")

# 10. Loop: the same picture as the hook ------------------------------------------------------------------
scene("loop", HOOK)
