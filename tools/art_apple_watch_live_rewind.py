"""Illustrations for the 'apple-watch-live-rewind' video. Run:  python tools/art_apple_watch_live_rewind.py

Objects (the Apple Watch with its Digital Crown, the S11 chip with the Secure Exclave vault inside,
the iPhone, Apple's Private Cloud Compute, stylised people talking, speech waveforms) are drawn once in
their own coordinates and placed with place(), so every scene reuses the same things.
"""
from artlib import appear, badge, bob, draw, fade, label, pop, save, shadow, waves

SLUG = "apple-watch-live-rewind"
GOLD = "#f5c451"
CORAL = "#ff7a59"
RED = "#ff4d4d"
GREEN = "#3ddc84"
BLUE = "#5fb8ff"

EXTRA_DEFS = """<defs>
<linearGradient id="case" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#f2f2f6"/><stop offset="0.45" stop-color="#b8b8c4"/><stop offset="1" stop-color="#6e6e7a"/></linearGradient>
<linearGradient id="band" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#3b3b46"/><stop offset="0.5" stop-color="#55555f"/><stop offset="1" stop-color="#2a2a33"/></linearGradient>
<linearGradient id="die" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#3a3a46"/><stop offset="1" stop-color="#14141a"/></linearGradient>
<linearGradient id="vault" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#ffe08a"/><stop offset="0.5" stop-color="#d9a332"/><stop offset="1" stop-color="#7a5418"/></linearGradient>
<radialGradient id="cloudg" cx="0.4" cy="0.3" r="0.8"><stop offset="0" stop-color="#ffffff"/><stop offset="1" stop-color="#b9c6d8"/></radialGradient>
<linearGradient id="wood" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#a0703f"/><stop offset="1" stop-color="#5e3d1e"/></linearGradient>
</defs>"""


def place(x: float, y: float, s: float, inner: str) -> str:
    return f'<g transform="translate({x} {y}) scale({s})">{inner}</g>'


def scene(name: str, body: str) -> None:
    save(SLUG, name, EXTRA_DEFS + body)


# --- the Apple Watch ------------------------------------------------------------------------------
def watch(screen: str = "", uid: str = "w", press: float | None = None, dim: float | None = None) -> str:
    """Apple Watch at (0,0) = centre of the screen. Fits in x -165..195, y -335..335.
    `screen` is drawn in screen coordinates (0,0 = screen centre, 280 x 350).
    `press` = time the Digital Crown is double-pressed; `dim` = time the screen goes dark."""
    ridges = "".join(f'<line x1="{168 + i * 5}" y1="-108" x2="{168 + i * 5}" y2="-42" stroke="#7a7a86" stroke-width="2"/>'
                     for i in range(5))
    crown_anim = ""
    if press is not None:
        crown_anim = (f'<animateTransform attributeName="transform" type="translate" values="0 0;-10 0;0 0;-10 0;0 0" '
                      f'keyTimes="0;0.2;0.45;0.7;1" begin="{press}s" dur="0.6s" fill="freeze"/>')
    dimmer = ""
    if dim is not None:
        dimmer = (f'<rect x="-140" y="-175" width="280" height="350" rx="72" fill="#000" opacity="0">'
                  f'<animate attributeName="opacity" from="0" to="0.85" begin="{dim}s" dur="0.6s" fill="freeze"/></rect>')
    return f"""{shadow(0, 345, 190, 22)}
<rect x="-112" y="-335" width="224" height="180" rx="30" fill="url(#band)"/>
<rect x="-112" y="155" width="224" height="180" rx="30" fill="url(#band)"/>
<rect x="-30" y="230" width="60" height="22" rx="11" fill="#20202a"/><circle cx="0" cy="285" r="9" fill="#20202a"/>
<rect x="-165" y="-198" width="330" height="396" rx="96" fill="url(#case)"/>
<rect x="-150" y="-184" width="300" height="368" rx="84" fill="#050507"/>
<clipPath id="{uid}sc"><rect x="-140" y="-175" width="280" height="350" rx="72"/></clipPath>
<g clip-path="url(#{uid}sc)"><rect x="-140" y="-175" width="280" height="350" fill="url(#screen)"/>{screen}{dimmer}</g>
<path d="M-120 -120 q10 -40 50 -48" class="nf" stroke="#fff" stroke-opacity="0.18" stroke-width="10" stroke-linecap="round"/>
<g>{crown_anim}<rect x="160" y="-112" width="34" height="74" rx="12" fill="url(#steel)"/>{ridges}
<rect x="186" y="-100" width="6" height="50" rx="3" class="fa"/></g>
<rect x="163" y="10" width="16" height="96" rx="8" fill="#9c9cab"/>"""


def rewind_icon(r: float = 46, cls: str = "sa", spin_begin: float | None = None) -> str:
    """Counter-clockwise arrow with '15' in the middle, at (0,0)."""
    spin = ""
    if spin_begin is not None:
        spin = (f'<animateTransform attributeName="transform" type="rotate" from="0" to="-360" begin="{spin_begin}s" '
                f'dur="0.9s" fill="freeze"/>')
    return (f'<g>{spin}<path d="M{-r * 0.71:.0f} {-r * 0.71:.0f} A{r} {r} 0 1 1 {-r:.0f} 0" class="nf {cls}" stroke-width="{r * 0.16:.0f}" '
            f'stroke-linecap="round"/>'
            f'<path d="M{-r * 0.71 - r * 0.32:.0f} {-r * 0.71 - r * 0.05:.0f} L{-r * 0.71:.0f} {-r * 0.71:.0f} L{-r * 0.6:.0f} {-r * 0.71 - r * 0.4:.0f}" '
            f'class="nf {cls}" stroke-width="{r * 0.16:.0f}" stroke-linecap="round" stroke-linejoin="round"/></g>'
            f'<text x="0" y="{r * 0.3:.0f}" font-size="{r * 0.85:.0f}" font-weight="700" text-anchor="middle" class="fw">15</text>')


SNIPPET = ["\u201c...so meet me", "at six, and bring", "the spare keys.\u201d"]


def rewind_screen(begin: float | None = 0.4, lines=SNIPPET) -> str:
    """Live Rewind on the watch screen: the rewind icon, then the last words typed out as text.
    begin=None shows everything already in place (the hook and loop frames must match)."""
    if begin is None:
        rows = "".join(f'<text x="-118" y="{14 + k * 44}" font-size="33" class="fw">{t}</text>' for k, t in enumerate(lines))
        return (f'<g transform="translate(0 -95)"><g filter="url(#glow)">{rewind_icon(44, "sa")}</g></g>'
                f'<text x="0" y="-18" font-size="24" text-anchor="middle" class="fa">LIVE REWIND</text>{rows}')
    rows = "".join(appear(f'<text x="-118" y="{14 + k * 44}" font-size="33" class="fw">{t}</text>', begin + 0.5 + k * 0.45, 0.25)
                   for k, t in enumerate(lines))
    return (f'<g transform="translate(0 -95)"><g filter="url(#glow)">{rewind_icon(44, "sa", begin)}</g></g>'
            f'<text x="0" y="-18" font-size="24" text-anchor="middle" class="fa" opacity="0">{fade(begin + 0.2)}LIVE REWIND</text>'
            f'{rows}')


def mic_screen(begin: float = 0) -> str:
    """Orange microphone dot and a live level meter: the watch is listening."""
    bars = "".join(
        f'<rect x="{-100 + i * 25}" y="-40" width="14" height="80" rx="7" class="fa">'
        f'<animate attributeName="height" values="20;{60 + (i * 37) % 70};30;{40 + (i * 53) % 60};20" dur="{0.9 + (i % 3) * 0.2:.1f}s" '
        f'begin="{begin + i * 0.05:.2f}s" repeatCount="indefinite"/>'
        f'<animate attributeName="y" values="-10;{-30 - (i * 37) % 70 // 2};-15;{-20 - (i * 53) % 60 // 2};-10" dur="{0.9 + (i % 3) * 0.2:.1f}s" '
        f'begin="{begin + i * 0.05:.2f}s" repeatCount="indefinite"/></rect>' for i in range(9))
    return (f'<circle cx="92" cy="-132" r="12" fill="{CORAL}"><animate attributeName="opacity" values="1;0.3;1" dur="1s" repeatCount="indefinite"/></circle>'
            f'<g transform="translate(0 20)">{bars}</g>')


# --- speech, people ------------------------------------------------------------------------------
def speech(x0: float, x1: float, y: float, cls: str = "fa", h: float = 90, step: float = 26, begin: float = 0) -> str:
    """A row of bouncing speech bars from x0 to x1, centred on y."""
    out = []
    n = int((x1 - x0) / step)
    for i in range(n):
        a = 0.25 + ((i * 37) % 11) / 14
        b = 0.15 + ((i * 53) % 13) / 16
        hh = [h * a, h * b, h * (a + b) / 2, h * a]
        vals = ";".join(f"{v:.0f}" for v in hh)
        ys = ";".join(f"{y - v / 2:.0f}" for v in hh)
        d = 0.8 + (i % 4) * 0.15
        out.append(f'<rect x="{x0 + i * step:.0f}" y="{y - hh[0] / 2:.0f}" width="{step * 0.55:.0f}" height="{hh[0]:.0f}" rx="{step * 0.27:.0f}" class="{cls}">'
                   f'<animate attributeName="height" values="{vals}" dur="{d:.2f}s" begin="{begin + i * 0.04:.2f}s" repeatCount="indefinite"/>'
                   f'<animate attributeName="y" values="{ys}" dur="{d:.2f}s" begin="{begin + i * 0.04:.2f}s" repeatCount="indefinite"/></rect>')
    return "".join(out)


def person(colour: str, talk: bool = False, flip: bool = False) -> str:
    """Stylised person, head and shoulders; (0,0) = bottom centre, about 260 tall."""
    mouth = ""
    if talk:
        mouth = (f'<ellipse cx="{-14 if flip else 14}" cy="-182" rx="9" ry="5" fill="#2a1a12">'
                 f'<animate attributeName="ry" values="3;9;3" dur="0.35s" repeatCount="indefinite"/></ellipse>')
    return (f'<path d="M-95 0 v-60 a95 80 0 0 1 190 0 v60 z" fill="{colour}"/>'
            f'<rect x="-20" y="-150" width="40" height="30" fill="#c98e68"/>'
            f'<circle cx="0" cy="-200" r="62" fill="#e0a27c"/>'
            f'<path d="M-62 -205 a62 62 0 0 1 124 0 q-30 -30 -62 -24 q-36 0 -62 24 z" fill="#2c2018"/>'
            f'<circle cx="{-22 if flip else 22}" cy="-206" r="6" fill="#1a1210"/>{mouth}')


def bubble(w: float = 150, h: float = 90, cls: str = "fa", left: bool = True) -> str:
    """Speech bubble with three dots, (0,0) = centre."""
    tail = f"M{-w / 4} {h / 2 - 2} l-30 34 l60 -34 z" if left else f"M{w / 4} {h / 2 - 2} l30 34 l-60 -34 z"
    dots = "".join(f'<circle cx="{(k - 1) * 34}" cy="0" r="11" fill="#0b0a08"><animate attributeName="opacity" values="0.3;1;0.3" '
                   f'dur="0.9s" begin="{k * 0.2:.1f}s" repeatCount="indefinite"/></circle>' for k in range(3))
    return f'<rect x="{-w / 2}" y="{-h / 2}" width="{w}" height="{h}" rx="{h / 2}" class="{cls}"/><path d="{tail}" class="{cls}"/>{dots}'


# --- the S11 chip and its Secure Exclave vault ---------------------------------------------------------
def vault_door(r: float = 90, spin: bool = True, open_at: float | None = None) -> str:
    """A round vault door with a spoked wheel, (0,0) = centre."""
    bolts = "".join(f'<circle cx="{(r - 14) * __import__("math").cos(k * 0.785):.1f}" cy="{(r - 14) * __import__("math").sin(k * 0.785):.1f}" '
                    f'r="{r * 0.07:.1f}" fill="#5a3d10"/>' for k in range(8))
    wheel_anim = ('<animateTransform attributeName="transform" type="rotate" values="0;90;90;0" keyTimes="0;0.4;0.7;1" '
                  'dur="3s" repeatCount="indefinite"/>') if spin else ""
    spokes = "".join(f'<line x1="0" y1="0" x2="{r * 0.5 * c:.1f}" y2="{r * 0.5 * s:.1f}" stroke="#3a2808" stroke-width="{r * 0.09:.1f}" stroke-linecap="round"/>'
                     for c, s in ((1, 0), (-1, 0), (0, 1), (0, -1)))
    return (f'<circle r="{r + 8}" fill="#3a2808"/><circle r="{r}" fill="url(#vault)"/>'
            f'<circle r="{r * 0.78:.1f}" fill="none" stroke="#7a5418" stroke-width="4"/>{bolts}'
            f'<g>{wheel_anim}{spokes}<circle r="{r * 0.14:.1f}" fill="#3a2808"/></g>')


def chip(inner: str = "", text: str = "S11") -> str:
    """The S11 system chip, 420 x 420 centred at (0,0), with pins; `inner` sits in the middle."""
    pins = []
    for k in range(9):
        p = -176 + k * 44
        pins.append(f'<rect x="{p - 9}" y="-236" width="18" height="34" rx="4" fill="#c9a24a"/>')
        pins.append(f'<rect x="{p - 9}" y="202" width="18" height="34" rx="4" fill="#c9a24a"/>')
        pins.append(f'<rect x="-236" y="{p - 9}" width="34" height="18" rx="4" fill="#c9a24a"/>')
        pins.append(f'<rect x="202" y="{p - 9}" width="34" height="18" rx="4" fill="#c9a24a"/>')
    return (f'{shadow(0, 250, 230, 20)}{"".join(pins)}'
            f'<rect x="-210" y="-210" width="420" height="420" rx="30" fill="url(#die)" stroke="#fff" stroke-opacity="0.25" stroke-width="4"/>'
            f'<rect x="-186" y="-186" width="372" height="372" rx="18" fill="none" stroke="#fff" stroke-opacity="0.08" stroke-width="3"/>'
            f'<text x="-176" y="-148" font-size="36" font-weight="700" fill="#9c9cab">{text}</text>'
            f'{inner}')


def exclave(r: float = 100, spin: bool = True) -> str:
    """The Secure Exclave: a walled square inside the chip with the vault door in it."""
    s = r * 1.5
    return (f'<rect x="{-s}" y="{-s}" width="{2 * s}" height="{2 * s}" rx="20" fill="#0b0a08" class="sa" stroke-width="8"/>'
            f'<rect x="{-s}" y="{-s}" width="{2 * s}" height="{2 * s}" rx="20" fill="none" class="sa" stroke-width="18" opacity="0.25" filter="url(#glow)"/>'
            f'{vault_door(r, spin)}')


# --- iPhone and cloud --------------------------------------------------------------------------------
def iphone(screen: str = "", uid: str = "p") -> str:
    """iPhone, 300 x 600 with (0,0) = top-left; `screen` in screen coordinates (276 x 576)."""
    return (f'{shadow(150, 615, 180, 20)}'
            f'<rect x="0" y="0" width="300" height="600" rx="52" fill="url(#metal)" stroke="#fff" stroke-opacity="0.35" stroke-width="4"/>'
            f'<clipPath id="{uid}ps"><rect x="12" y="12" width="276" height="576" rx="42"/></clipPath>'
            f'<g clip-path="url(#{uid}ps)"><rect x="12" y="12" width="276" height="576" fill="url(#screen)"/>'
            f'<g transform="translate(12 12)">{screen}</g></g>'
            f'<rect x="108" y="28" width="84" height="26" rx="13" fill="#000"/>'
            f'<rect x="300" y="150" width="6" height="80" rx="3" fill="#5a5a66"/>')


def cloud() -> str:
    """Apple's Private Cloud Compute: a cloud with a server stack inside, (0,0) = centre, ~420 wide."""
    leds = "".join(f'<circle cx="60" cy="{-30 + k * 34}" r="6" fill="{GREEN}"><animate attributeName="opacity" values="1;0.2;1" '
                   f'dur="{0.6 + k * 0.2:.1f}s" repeatCount="indefinite"/></circle>' for k in range(3))
    racks = "".join(f'<rect x="-80" y="{-46 + k * 34}" width="160" height="26" rx="6" fill="url(#metal)"/>'
                    f'<rect x="-64" y="{-38 + k * 34}" width="80" height="8" rx="4" fill="#fff" opacity="0.3"/>' for k in range(3))
    return (f'<path d="M-200 90 a80 80 0 0 1 20 -158 a110 110 0 0 1 200 -40 a90 90 0 0 1 160 60 a70 70 0 0 1 20 138 z" '
            f'fill="url(#cloudg)"/>{racks}{leds}')


def lock(colour: str = GOLD, s: float = 1) -> str:
    return (f'<g transform="scale({s})"><path d="M-24 -6 v-20 a24 24 0 0 1 48 0 v20" class="nf" stroke="{colour}" stroke-width="10"/>'
            f'<rect x="-36" y="-8" width="72" height="58" rx="12" fill="{colour}"/><circle cx="0" cy="18" r="8" fill="#000" opacity="0.5"/></g>')


def locked_packets(x0, y0, x1, y1, n=3, dur=1.6, begin=0.0, colour=GOLD):
    out = []
    for i in range(n):
        b = begin + i * dur / n
        out.append(f'<g opacity="0"><animateMotion path="M{x0} {y0} L{x1} {y1}" begin="{b:.2f}s" dur="{dur}s" repeatCount="indefinite"/>'
                   f'<animate attributeName="opacity" values="0;1;1;0" keyTimes="0;0.1;0.85;1" begin="{b:.2f}s" dur="{dur}s" repeatCount="indefinite"/>'
                   f'{lock(colour, 0.8)}</g>')
    return "".join(out)


def flow(x0, y0, x1, y1, cls="fa", n=5, dur=1.4, begin=0.0, r=12):
    """Glowing sound dots flowing along a straight line."""
    out = []
    for i in range(n):
        b = begin + i * dur / n
        out.append(f'<circle r="{r}" class="{cls}" filter="url(#glow)" opacity="0">'
                   f'<animateMotion path="M{x0} {y0} L{x1} {y1}" begin="{b:.2f}s" dur="{dur}s" repeatCount="indefinite"/>'
                   f'<animate attributeName="opacity" values="0;1;1;0" keyTimes="0;0.1;0.8;1" begin="{b:.2f}s" dur="{dur}s" repeatCount="indefinite"/></circle>')
    return "".join(out)


def finger(press: float) -> str:
    """A fingertip coming from the right to double-press the crown; tip at (0,0)."""
    return (f'<g transform="translate(90 0)"><animateTransform attributeName="transform" type="translate" '
            f'values="90 0;0 0;16 0;0 0;16 0;0 0" keyTimes="0;0.35;0.5;0.65;0.8;1" begin="{max(0, press - 0.3)}s" dur="0.9s" fill="freeze"/>'
            f'<path d="M0 -44 h300 v88 h-300 a44 44 0 0 1 0 -88 z" fill="#e0a27c"/>'
            f'<path d="M10 -30 h40 a30 30 0 0 1 0 60 h-40 a30 30 0 0 1 0 -60 z" fill="#f3c4a6"/>'
            f'<path d="M150 -44 v88" stroke="#c98e68" stroke-width="4"/></g>')


CROSS = f'<circle r="38" fill="{RED}"/><path d="M-15 -15 L15 15 M15 -15 L-15 15" stroke="#fff" stroke-width="10" stroke-linecap="round"/>'
CHECK = f'<circle r="38" fill="{GREEN}"/><path d="M-16 0 l11 13 l22 -26" fill="none" stroke="#fff" stroke-width="9" stroke-linecap="round" stroke-linejoin="round"/>'


# 1. Hook: the new Apple Watch can rewind the last fifteen seconds of talk -------------------------------
def hook_body(uid: str) -> str:
    return f"""
<text x="500" y="128" font-size="104" text-anchor="middle" class="display fw">APPLE WATCH</text>
<g opacity="0.9">{speech(50, 330, 560, "fa2", 150, 30)}</g>
{flow(250, 560, 420, 560, "fa2", 4, 1.0)}
{bob(place(610, 585, 1.1, watch(rewind_screen(None), uid)), 8, 3.6)}
"""


scene("hook", hook_body("h"))

# 2. So how does it show words said before you even pressed? ----------------------------------------------
tape = "".join(
    f'<rect x="{90 + i * 26}" y="{170 - (30 + (i * 41) % 90) / 2:.0f}" width="16" height="{30 + (i * 41) % 90}" rx="8" '
    f'class="{"fa" if i >= 10 and i < 26 else "fw"}" opacity="{1 if i >= 10 and i < 26 else 0.35}"/>' for i in range(32))
scene("question", f"""
<g>{tape}</g>
<line x1="760" y1="90" x2="760" y2="250" stroke="{CORAL}" stroke-width="8" stroke-linecap="round"/>
<text x="760" y="290" font-size="40" font-weight="700" text-anchor="middle" class="fa2">PRESS</text>
<path d="M740 330 H360" class="nf sa" stroke-width="10" stroke-linecap="round" pathLength="1" stroke-dasharray="1" stroke-dashoffset="1">
  <animate attributeName="stroke-dashoffset" from="1" to="0" begin="0.4s" dur="0.7s" fill="freeze"/></path>
<path d="M390 305 L355 330 L390 355" class="nf sa" stroke-width="10" stroke-linecap="round" stroke-linejoin="round" opacity="0">{fade(1.05, 0.15)}</path>
{appear(label(550, 395, "15 seconds back", 46, "fa"), 1.0)}
{place(390, 700, 0.72, watch(mic_screen(), "q"))}
{pop(760, 640, f'<circle r="95" class="fa"/><text y="58" font-size="170" font-weight="700" text-anchor="middle" style="fill:#0a0a0a">?</text>', 1.5)}
""")

# 3. Its microphones already feed the sound into a sealed vault inside the chip -------------------------
scene("vault", f"""
{place(230, 540, 0.8, watch(mic_screen(), "v"))}
{speech(40, 240, 150, "fa2", 100, 28)}
{flow(140, 210, 230, 330, "fa2", 3, 1.0)}
<path d="M395 480 C 470 480 500 520 565 520" class="nf sa" stroke-width="6" stroke-dasharray="4 16" stroke-linecap="round" opacity="0.7">
  <animate attributeName="stroke-dashoffset" from="0" to="-40" dur="0.6s" repeatCount="indefinite"/></path>
{flow(395, 480, 565, 520, "fa", 4, 1.2, 0.3)}
{place(750, 520, 0.76, chip(exclave(92)))}
{appear(label(750, 800, "Sealed vault", 56, "fa"), 0.8)}
""")

# 4. Apple calls it the Secure Exclave. Not even Apple can look inside ---------------------------------
apps = [("#3a76f0", -1), ("#3ddc84", 0), ("#c27dff", 1)]
knock = "".join(
    f'<g><animateTransform attributeName="transform" type="translate" values="0 0;{-150 + 0 * k} 0;0 0" keyTimes="0;0.5;1" '
    f'begin="{0.8 + k * 0.5:.1f}s" dur="1.6s" repeatCount="indefinite"/>'
    f'<rect x="830" y="{330 + k * 170}" width="100" height="100" rx="24" fill="{c}"/>'
    f'<rect x="852" y="{352 + k * 170}" width="56" height="56" rx="12" fill="#fff" opacity="0.35"/></g>'
    for k, (c, _) in enumerate(apps))
scene("exclave", f"""
<text x="420" y="150" font-size="84" text-anchor="middle" class="display fa">SECURE EXCLAVE</text>
{place(420, 560, 0.95, chip(exclave(95)))}
<line x1="700" y1="300" x2="700" y2="820" stroke="{GOLD}" stroke-width="10" stroke-linecap="round" opacity="0.6"/>
{knock}
{pop(705, 900, CROSS, 1.6)}
""")

# 5. Double-press the crown, and it turns that sound into text, right on your wrist -----------------------
scene("crown", f"""
{place(400, 520, 1.25, watch(rewind_screen(1.2), "c", press=0.8))}
<g transform="translate(655 400)">{finger(0.8)}</g>
<g transform="translate(640 400)" opacity="0">{fade(0.85, 0.1)}{waves(0, 0, "sa", 2, 20, 110, 0.8, 6)}</g>
{appear(label(780, 300, "x2", 64, "fa"), 0.9)}
""")

# 6. A chime plays, even on silent, to warn everyone nearby ------------------------------------------------
note = '<path d="M0 0 v-80 l50 -14 v80" class="nf sw" stroke-width="9" stroke-linejoin="round"/><ellipse cx="-12" cy="2" rx="18" ry="13" fill="#fff"/><ellipse cx="38" cy="-12" rx="18" ry="13" fill="#fff"/>'
chime_screen = (f'<g filter="url(#glow)"><path d="M-60 40 q0 -110 60 -110 q60 0 60 110 l16 22 h-152 z" class="fa"/>'
                f'<circle cx="0" cy="84" r="16" class="fa"/>'
                f'<animateTransform attributeName="transform" type="rotate" values="0;-14;14;-10;8;0" dur="0.8s" begin="0.3s" repeatCount="indefinite"/></g>')
scene("chime", f"""
{waves(500, 470, "sa", 4, 160, 470, 2.0, 6)}
{place(500, 470, 0.78, watch(chime_screen, "ch"))}
{place(130, 900, 0.95, person("#3a76f0", flip=False))}
{place(870, 900, 0.95, person("#c27dff", flip=True))}
{pop(300, 230, note, 0.6)}
{pop(720, 210, note, 0.9)}
<g transform="translate(500 900)" opacity="0">{fade(1.2)}
  <rect x="-170" y="-50" width="340" height="96" rx="48" fill="#fff" fill-opacity="0.12" stroke="#fff" stroke-opacity="0.3" stroke-width="3"/>
  <path d="M-130 -18 h20 l26 -22 v76 l-26 -22 h-20 z" fill="#fff"/>
  <line x1="-140" y1="-34" x2="-74" y2="34" stroke="{RED}" stroke-width="8" stroke-linecap="round"/>
  <text x="30" y="16" font-size="44" font-weight="700" text-anchor="middle" class="fw">SILENT</text></g>
""")

# 7. When the screen dims, the text vanishes. Apple says no recording is kept ---------------------------
gone_screen = rewind_screen(None)
scene("vanish", f"""
{place(330, 520, 1.05, watch(gone_screen, "g", dim=0.9))}
<g transform="translate(330 470)" opacity="0">{fade(1.0, 0.3)}<animate attributeName="opacity" values="0;1;1;0" keyTimes="0;0.1;0.8;1" begin="1.0s" dur="1.6s" fill="freeze"/>
  {''.join(f'<rect x="{-90 + (k % 3) * 70}" y="{-50 + (k // 3) * 50}" width="40" height="12" rx="6" fill="#fff"><animateMotion path="M0 0 L{(k % 3 - 1) * 60} {-160 - k * 14}" begin="1.0s" dur="1.6s" fill="freeze"/></rect>' for k in range(9))}</g>
<g transform="translate(790 330)">
  <rect x="-110" y="-130" width="220" height="260" rx="20" fill="url(#paper)"/>
  <path d="M-60 -70 h120 M-60 -30 h120 M-60 10 h80" stroke="#999" stroke-width="10" stroke-linecap="round"/>
  <text x="0" y="90" font-size="38" font-weight="700" text-anchor="middle" style="fill:#333">AUDIO</text>
</g>
{pop(860, 470, CROSS, 1.4)}
{badge(640, 880, "NO RECORDING", 1.8)}
""")

# 8. And Siri Recap turns a whole day of your conversations into notes ----------------------------------
day = "".join(
    f'<g opacity="0">{fade(0.4 + k * 0.35, 0.25)}<rect x="560" y="{290 + k * 120}" width="370" height="96" rx="18" fill="url(#paper)"/>'
    f'<text x="584" y="{332 + k * 120}" font-size="30" font-weight="700" style="fill:#7a5418">{t}</text>'
    f'<rect x="584" y="{350 + k * 120}" width="{260 - k * 30}" height="12" rx="6" fill="#555" opacity="0.6"/></g>'
    for k, t in enumerate(["9:00  Team meeting", "13:00  Lunch plans", "18:30  Call with Mom", "21:00  Weekend trip"]))
scene("recap", f"""
<text x="500" y="140" font-size="92" text-anchor="middle" class="display fa">SIRI RECAP</text>
{place(290, 560, 0.85, watch(mic_screen(), "r"))}
<path d="M470 560 H540" class="nf sa" stroke-width="8" stroke-linecap="round"/><path d="M525 540 l20 20 l-20 20" class="nf sa" stroke-width="8" stroke-linecap="round"/>
{day}
""")

# 9. The watch encrypts the sound and sends it to a matching vault in your iPhone -----------------------
phone_vault = f'<g transform="translate(138 300)">{exclave(70)}</g>'
scene("encrypt", f"""
{place(220, 520, 0.72, watch(f'<g transform="scale(0.8)">{exclave(70, True)}</g>', "e"))}
<path d="M380 500 H600" class="nf sw" stroke-width="5" stroke-dasharray="8 14" opacity="0.4"/>
{locked_packets(380, 500, 600, 500, 3, 1.5, 0.3)}
{place(630, 200, 1.0, iphone(phone_vault, "e"))}
{appear(label(220, 900, "Watch", 48), 0.3)}
{appear(label(780, 900, "iPhone", 48), 0.6)}
""")

# 10. Your iPhone transcribes it, and Apple's cloud writes the summary --------------------------------------
lines = "".join(appear(f'<rect x="30" y="{150 + k * 46}" width="{210 - (k * 47) % 90}" height="18" rx="9" fill="#fff" opacity="0.8"/>', 0.3 + k * 0.2, 0.2)
                for k in range(6))
summary = (f'<rect x="-120" y="-80" width="240" height="160" rx="18" fill="url(#paper)"/>'
           f'<text x="0" y="-32" font-size="30" font-weight="700" text-anchor="middle" style="fill:#7a5418">SUMMARY</text>'
           f'<path d="M-80 4 h160 M-80 40 h110" stroke="#555" stroke-width="12" stroke-linecap="round" opacity="0.6"/>')
scene("cloud", f"""
{place(90, 300, 0.95, iphone(lines, "c"))}
{place(700, 260, 0.9, cloud())}
<path d="M400 520 Q 560 480 640 360" class="nf sa" stroke-width="6" stroke-dasharray="6 14" opacity="0.7" stroke-linecap="round"/>
{locked_packets(400, 520, 640, 360, 3, 1.4, 0.6)}
<g opacity="0"><set attributeName="opacity" to="1" begin="1.8s"/>
  <animateTransform attributeName="transform" type="translate" from="720 380" to="720 700" begin="1.8s" dur="0.8s" fill="freeze"/>{summary}</g>
{appear(label(240, 930, "Transcribe", 46), 0.3)}
{appear(label(720, 110, "Apple's cloud", 46, "fa"), 0.9)}
""")

# 11. But reports say it also caught people nearby, in conversations you weren't part of ------------------
arm = (f'<rect x="150" y="712" width="260" height="54" rx="27" fill="#e0a27c"/>'
       f'<g transform="translate(330 739) rotate(90) scale(0.42)">{watch(mic_screen(), "u")}</g>')
scene("overheard", f"""
{place(200, 760, 1.0, person("#3a76f0"))}
<rect x="40" y="760" width="420" height="36" rx="10" fill="url(#wood)"/>
<rect x="580" y="760" width="380" height="36" rx="10" fill="url(#wood)"/>
{arm}
{place(690, 760, 0.85, person("#ff7a59", talk=True))}
{place(870, 760, 0.85, person("#c27dff", talk=True, flip=True))}
{pop(720, 360, bubble(150, 86, "fa2", True), 0.4)}
{pop(870, 300, bubble(150, 86, "fa2", False), 0.8)}
{flow(780, 400, 320, 700, "fa2", 5, 1.3, 0.6, 11)}
{pop(300, 230, f'<path d="M0 -70 L74 60 H-74 Z" fill="{RED}"/><rect x="-7" y="-28" width="14" height="50" rx="7" fill="#fff"/><circle cy="40" r="8" fill="#fff"/>', 1.6)}
{appear(label(500, 900, "Not your conversation", 50, "fa2"), 1.2)}
""")

# 12. So on December fourteenth, Apple held both features back. They stay in beta --------------------------
pause_screen = (f'<rect x="-60" y="-80" width="40" height="160" rx="12" class="fa"/><rect x="20" y="-80" width="40" height="160" rx="12" class="fa"/>')
scene("paused", f"""
{place(330, 500, 1.05, watch(pop(0, 0, pause_screen, 0.5), "pz"))}
<g transform="translate(790 410)">{shadow(0, 190, 140, 16)}
  <g opacity="0">{fade(0.3, 0.25)}
  <rect x="-130" y="-150" width="260" height="300" rx="24" fill="url(#paper)"/>
  <rect x="-130" y="-150" width="260" height="84" rx="24" class="fa2"/><rect x="-130" y="-96" width="260" height="30" class="fa2"/>
  <circle cx="-70" cy="-150" r="12" fill="#55555f"/><circle cx="70" cy="-150" r="12" fill="#55555f"/>
  <text x="0" y="-92" font-size="44" font-weight="700" text-anchor="middle" style="fill:#0a0a0a">DEC</text>
  <text x="0" y="100" font-size="150" font-weight="700" text-anchor="middle" style="fill:#16161c">14</text></g></g>
{badge(500, 900, "BETA ONLY", 1.4)}
""")

# 13. So the vault keeps the sound safe. It just can't choose whose voice goes in ---------------------------
voices = [("#3a76f0", 150, 230), ("#ff7a59", 150, 740), ("#c27dff", 850, 230), ("#3ddc84", 850, 740)]
streams = "".join(
    f'<circle r="16" fill="{c}" filter="url(#glow)" opacity="0"><animateMotion path="M{x} {y} L500 500" begin="{k * 0.3:.1f}s" dur="1.4s" repeatCount="indefinite"/>'
    f'<animate attributeName="opacity" values="0;1;1;0" keyTimes="0;0.1;0.8;1" begin="{k * 0.3:.1f}s" dur="1.4s" repeatCount="indefinite"/></circle>'
    f'<circle r="16" fill="{c}" filter="url(#glow)" opacity="0"><animateMotion path="M{x} {y} L500 500" begin="{k * 0.3 + 0.7:.1f}s" dur="1.4s" repeatCount="indefinite"/>'
    f'<animate attributeName="opacity" values="0;1;1;0" keyTimes="0;0.1;0.8;1" begin="{k * 0.3 + 0.7:.1f}s" dur="1.4s" repeatCount="indefinite"/></circle>'
    for k, (c, x, y) in enumerate(voices))
heads = "".join(place(x, y + 120, 0.62, person(c, talk=True, flip=x > 500)) for c, x, y in voices)
scene("payoff", f"""
{heads}
{streams}
{place(500, 500, 0.75, exclave(120))}
{appear('<text x="500" y="940" font-size="70" text-anchor="middle" class="display fw">WHOSE VOICE?</text>', 1.0)}
""")

# 14. Loop: Follow, because Apple says nothing is recorded, and yet -> back to the hook drawing --------------
scene("loop", hook_body("l"))
