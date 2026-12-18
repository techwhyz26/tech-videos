"""Illustrations for the 'chatgpt-live-video' video. Run:  python tools/art_chatgpt_live_video.py

Objects (a phone running live video, the voice orb, a menu, a spare-part gear, flat-pack shelf boards,
walkie-talkies, a person, a server rack, ear/eye/mouth icons, a gauge, a checklist, a magnifier) are drawn
once in their own coordinates and placed with place(), so every scene can reuse them at any size.
"""
import math

from artlib import appear, badge, bob, fade, label, phone, pop, save, shadow, waves

SLUG = "chatgpt-live-video"
RED = "#ff4d4d"
GREEN = "#3ddc84"
SKIN = "#f2c6a0"
WOOD = "#c8955a"

EXTRA_DEFS = """<defs>
<radialGradient id="orbg" cx="0.38" cy="0.32" r="0.75"><stop offset="0" stop-color="#ffffff"/><stop offset="0.35" stop-color="#bfe8ff"/><stop offset="0.75" stop-color="#3d8bff"/><stop offset="1" stop-color="#1b3fb8"/></radialGradient>
<linearGradient id="room" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#4a3a30"/><stop offset="1" stop-color="#1c1512"/></linearGradient>
<linearGradient id="wood" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#9b6a3c"/><stop offset="1" stop-color="#5c3b1f"/></linearGradient>
<linearGradient id="board" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#e2b77f"/><stop offset="1" stop-color="#b98249"/></linearGradient>
<linearGradient id="drape" x1="0" y1="0" x2="1" y2="0" spreadMethod="repeat"><stop offset="0" stop-color="#8c1d26"/><stop offset="0.5" stop-color="#c8323e"/><stop offset="1" stop-color="#8c1d26"/></linearGradient>
<filter id="blur3" x="-20%" y="-20%" width="140%" height="140%"><feGaussianBlur stdDeviation="3.2"/></filter>
</defs>"""


def place(x: float, y: float, s: float, inner: str) -> str:
    return f'<g transform="translate({x} {y}) scale({s})">{inner}</g>'


# --- objects ------------------------------------------------------------------------------------

def orb(r: float = 60) -> str:
    """ChatGPT's voice orb at (0,0): a glowing, breathing ball."""
    return (f'<circle r="{r * 1.6:.0f}" fill="#7fc8ff" opacity="0.35" filter="url(#soft)"/>'
            f'<circle r="{r}" fill="url(#orbg)"><animate attributeName="r" values="{r};{r * 1.12:.1f};{r * 0.94:.1f};{r * 1.08:.1f};{r}" '
            f'dur="1.3s" repeatCount="indefinite"/></circle>'
            f'<g><animateTransform attributeName="transform" type="rotate" from="0" to="360" dur="3s" repeatCount="indefinite"/>'
            f'<ellipse cx="{-r * 0.25:.0f}" cy="{-r * 0.3:.0f}" rx="{r * 0.45:.0f}" ry="{r * 0.2:.0f}" fill="#fff" opacity="0.6"/></g>')


def menu() -> str:
    """A restaurant menu card centred at (0,0), about 240x320."""
    rows = "".join(
        f'<rect x="-88" y="{-62 + i * 38}" width="{110 - (i * 37) % 50}" height="13" rx="6" fill="#3a3122" opacity="0.7"/>'
        f'<rect x="56" y="{-62 + i * 38}" width="32" height="13" rx="6" fill="#b33a2a" opacity="0.8"/>' for i in range(6))
    return (f'{shadow(0, 170, 130, 16)}<g transform="rotate(-4)">'
            f'<rect x="-120" y="-160" width="240" height="320" rx="14" fill="url(#paper)" stroke="#c9c0a8" stroke-width="3"/>'
            f'<text x="0" y="-102" font-size="44" font-weight="700" text-anchor="middle" style="fill:#2a1d08">MENU</text>'
            f'<rect x="-60" y="-90" width="120" height="5" rx="2" fill="#2a1d08"/>{rows}</g>')


def gear(spin: bool = True) -> str:
    """A metal spare part (a gear on a shaft) centred at (0,0), about 260 wide."""
    teeth = []
    for i in range(12):
        a = i * 30
        teeth.append(f'<rect x="-18" y="-128" width="36" height="40" rx="6" fill="url(#steel)" transform="rotate({a})"/>')
    rot = ('<animateTransform attributeName="transform" type="rotate" from="0" to="360" dur="6s" repeatCount="indefinite"/>'
           if spin else "")
    bolts = "".join(f'<circle cx="{70 * math.cos(math.radians(a + 45)):.0f}" cy="{70 * math.sin(math.radians(a + 45)):.0f}" '
                    f'r="11" fill="#6a6a78"/>' for a in (0, 90, 180, 270))
    return (f'{shadow(0, 150, 130, 16)}<g>{rot}{"".join(teeth)}'
            f'<circle r="100" fill="url(#steel)" stroke="#8a8a98" stroke-width="4"/>'
            f'<circle r="64" fill="none" stroke="#9a9aa8" stroke-width="6"/>'
            f'{bolts}'
            f'<circle r="32" fill="url(#metal)"/><rect x="-8" y="-40" width="16" height="16" fill="#2a2a32"/></g>'
            f'<path d="M-60 -70 a90 90 0 0 1 60 -30" fill="none" stroke="#fff" stroke-width="8" stroke-linecap="round" opacity="0.6"/>')


def shelf() -> str:
    """Flat-pack furniture: boards, screws and an Allen key, centred at (0,0), about 300 wide."""
    holes = "".join(f'<circle cx="{-90 + k * 60}" cy="{-30 + (k % 2) * 6}" r="6" fill="#6b4520"/>' for k in range(4))
    screws = "".join(
        f'<g transform="translate({-110 + k * 36} 120) rotate({20 + k * 25})"><rect x="-4" y="-22" width="8" height="34" rx="2" fill="#bdbdc8"/>'
        f'<rect x="-11" y="-28" width="22" height="9" rx="3" fill="#e8e8ef"/></g>' for k in range(3))
    return (f'{shadow(0, 150, 160, 16)}'
            f'<rect x="-140" y="-120" width="280" height="56" rx="6" fill="url(#board)" stroke="#8a5a2c" stroke-width="3" transform="rotate(-8)"/>'
            f'<rect x="-150" y="-60" width="300" height="56" rx="6" fill="url(#board)" stroke="#8a5a2c" stroke-width="3"/>{holes}'
            f'<rect x="-120" y="10" width="56" height="150" rx="6" fill="url(#board)" stroke="#8a5a2c" stroke-width="3" transform="rotate(-18 -92 85)"/>'
            f'{screws}'
            f'<path d="M60 30 L130 30 L130 130" fill="none" stroke="#2a2a32" stroke-width="16" stroke-linejoin="round" stroke-linecap="round"/>'
            f'<path d="M64 26 L126 26" stroke="#fff" stroke-opacity="0.3" stroke-width="4"/>')


SUBJECTS = {"menu": menu, "gear": gear, "shelf": shelf}


def cam_view(uid: str, w: float, h: float, subject: str = "menu", rx: float = 30, orb_on: bool = True) -> str:
    """The live video screen of ChatGPT: the camera picture, a viewfinder, LIVE pill and the voice orb."""
    s = min(w, h * 0.62) / 330
    sx, sy = w / 2, h * 0.40
    bw = 170 * s
    corners = "".join(
        f'<path d="M{dx * bw:.0f} {dy * bw + -dy * 44 * s:.0f} V{dy * bw:.0f} H{dx * bw - dx * 44 * s:.0f}" fill="none" stroke="#fff" '
        f'stroke-width="{max(4, 7 * s):.0f}" stroke-linecap="round"/>' for dx in (-1, 1) for dy in (-1, 1))
    finder = (f'<g transform="translate({sx:.0f} {sy:.0f})"><g><animateTransform attributeName="transform" type="scale" '
              f'values="1.08;0.97;1.08" dur="1.6s" repeatCount="indefinite"/>{corners}</g></g>')
    pill_w = 92 * s + 30
    pill = (f'<g transform="translate({18 + 14 * s:.0f} {30 + 30 * s:.0f})"><rect x="0" y="0" width="{pill_w:.0f}" height="{26 + 18 * s:.0f}" rx="{13 + 9 * s:.0f}" fill="{RED}"/>'
            f'<circle cx="{15 + 6 * s:.0f}" cy="{13 + 9 * s:.0f}" r="{4 + 3 * s:.0f}" fill="#fff"><animate attributeName="opacity" values="1;0.2;1" dur="1s" repeatCount="indefinite"/></circle>'
            f'<text x="{30 + 12 * s:.0f}" y="{20 + 14 * s:.0f}" font-size="{16 + 14 * s:.0f}" font-weight="700" style="fill:#fff">LIVE</text></g>')
    o = place(w / 2, h * 0.83, 1, orb(w * 0.12)) if orb_on else ""
    return (f'<clipPath id="{uid}c"><rect x="0" y="0" width="{w}" height="{h}" rx="{rx}"/></clipPath>'
            f'<g clip-path="url(#{uid}c)">'
            f'<rect x="0" y="0" width="{w}" height="{h}" fill="url(#room)"/>'
            f'<rect x="0" y="{h * 0.58:.0f}" width="{w}" height="{h * 0.42:.0f}" fill="url(#wood)"/>'
            f'<rect x="0" y="{h * 0.58:.0f}" width="{w}" height="6" fill="#fff" opacity="0.12"/>'
            f'{bob(place(sx, sy, s * 0.95, SUBJECTS[subject]()), 4 * s, 2.6)}{finder}{pill}'
            f'<rect x="0" y="{h * 0.70:.0f}" width="{w}" height="{h * 0.30:.0f}" fill="#000" opacity="0.35"/>{o}</g>')


def live_phone(uid: str, w: float, h: float, subject: str = "menu", island: bool = True, orb_on: bool = True) -> str:
    """A phone at (0,0) (top-left) w x h, running ChatGPT live video."""
    r = w * 0.14
    cam = (f'<rect x="{w / 2 - w * 0.14:.0f}" y="{12 + 10:.0f}" width="{w * 0.28:.0f}" height="{w * 0.07:.0f}" rx="{w * 0.035:.0f}" fill="#000"/>'
           if island else f'<circle cx="{w / 2:.0f}" cy="{12 + 22:.0f}" r="{w * 0.03:.0f}" fill="#000"/>')
    return (shadow(w / 2, h + 14, w * 0.55, 18)
            + phone(0, 0, w, h, cam_view(uid, w - 24, h - 24, subject, r - 8, orb_on)) + cam)


def person(look: str = "right", shirt: str = "fa2", talking: bool = False, hair: str = "#2a1d18", skin: str = SKIN) -> str:
    """A standing person at (0,0) = feet centre, about 520 tall, facing `look`."""
    flip = "" if look == "right" else ' transform="scale(-1 1)"'
    if talking:
        mouth = (f'<ellipse cx="40" cy="-424" rx="12" ry="6" fill="#7a3f30">'
                 f'<animate attributeName="ry" values="3;11;5;12;4;9;3" dur="0.7s" repeatCount="indefinite"/></ellipse>')
    else:
        mouth = '<path d="M28 -426 q14 8 26 -2" fill="none" stroke="#7a3f30" stroke-width="5" stroke-linecap="round"/>'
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
<ellipse cx="-40" cy="-448" rx="13" ry="19" fill="#e8b48c"/>
<circle cx="34" cy="-458" r="8" fill="#1a1a1a"/>
{mouth}</g>"""


def voice(x: float, y: float, d: int = 1, cls: str = "sa2", n: int = 3, step: float = 34, width: float = 9,
          begin: float = 0) -> str:
    """Sound arcs leaving a point (x, y) in direction d (+1 right, -1 left)."""
    out = []
    for i in range(1, n + 1):
        r = step * i
        dx, dy = r * math.cos(math.radians(45)), r * math.sin(math.radians(45))
        sweep = 1 if d > 0 else 0
        out.append(f'<path d="M{x + d * dx:.0f} {y - dy:.0f} A{r} {r} 0 0 {sweep} {x + d * dx:.0f} {y + dy:.0f}" '
                   f'class="nf {cls}" stroke-width="{width}" stroke-linecap="round" opacity="0">'
                   f'<animate attributeName="opacity" values="0;1;0" begin="{begin + i * 0.18:.2f}s" dur="1.1s" repeatCount="indefinite"/></path>')
    return "".join(out)


def walkie(led: str = "fa") -> str:
    """A walkie-talkie centred at (0,0), about 130 wide and 330 tall."""
    grille = "".join(f'<rect x="-40" y="{-10 + k * 20}" width="80" height="8" rx="4" fill="#0c0c10"/>' for k in range(5))
    return (f'{shadow(0, 140, 80, 12)}'
            f'<rect x="-46" y="-200" width="18" height="100" rx="9" fill="#2a2a32"/>'
            f'<rect x="-62" y="-120" width="124" height="250" rx="24" fill="url(#metal)" stroke="#fff" stroke-opacity="0.3" stroke-width="4"/>'
            f'<rect x="-72" y="-70" width="14" height="70" rx="6" class="fa2"/>'
            f'<rect x="-42" y="-96" width="84" height="48" rx="8" fill="url(#screen)"/>'
            f'<circle cx="26" cy="-72" r="7" class="{led}"><animate attributeName="opacity" values="1;0.2;1" dur="0.8s" repeatCount="indefinite"/></circle>'
            f'{grille}<rect x="-50" y="-112" width="10" height="80" rx="5" fill="#fff" opacity="0.15"/>')


def rack(lit: bool = True) -> str:
    """A server rack: the big model in a data centre. (0,0) = bottom centre, 300 wide, 520 tall."""
    units = []
    for i in range(7):
        y = -500 + i * 70
        leds = "".join(
            f'<circle cx="{88 + k * 18}" cy="{y + 28}" r="5" class="{"fa" if (i + k) % 2 else "fa2"}">'
            + (f'<animate attributeName="opacity" values="1;0.15;1" begin="{(i * 3 + k) % 7 * 0.11:.2f}s" dur="{0.5 + (i + k) % 3 * 0.2:.1f}s" repeatCount="indefinite"/>' if lit else "")
            + '</circle>' for k in range(3))
        slots = "".join(f'<rect x="{-118 + k * 14}" y="{y + 14}" width="8" height="28" rx="2" fill="#2e2e38"/>' for k in range(10))
        units.append(f'<rect x="-132" y="{y}" width="264" height="56" rx="8" fill="#14141b" stroke="#3a3a46" stroke-width="2"/>{slots}{leds}')
    return (f'{shadow(0, 6, 190, 20)}'
            f'<rect x="-150" y="-520" width="300" height="520" rx="18" fill="url(#metal)" stroke="#fff" stroke-opacity="0.3" stroke-width="4"/>'
            f'{"".join(units)}<rect x="-140" y="-512" width="12" height="500" rx="6" fill="#fff" opacity="0.08"/>')


def ear_icon() -> str:
    """An ear centred at (0,0), about 130 tall."""
    return ('<path d="M-10 70 C-50 70 -58 30 -46 0 C-62 -40 -30 -76 10 -76 C52 -76 66 -40 56 -10 C48 12 26 16 20 36 C14 60 6 70 -10 70Z" '
            f'fill="{SKIN}" stroke="#c98d68" stroke-width="5"/>'
            '<path d="M-16 -30 C-10 -56 32 -56 33 -24 C34 -4 10 0 8 22" fill="none" stroke="#c98d68" stroke-width="8" stroke-linecap="round"/>')


def eye_icon() -> str:
    """An open eye centred at (0,0), 200 wide, blinking now and then."""
    return ('<g><animateTransform attributeName="transform" type="scale" values="1 1;1 1;1 0.1;1 1" keyTimes="0;0.9;0.95;1" '
            'dur="3s" repeatCount="indefinite"/>'
            '<path d="M-100 0 Q0 -84 100 0 Q0 84 -100 0Z" fill="url(#paper)" stroke="#222" stroke-width="5"/>'
            '<circle r="40" class="fa"/><circle r="18" fill="#111"/><circle cx="-12" cy="-13" r="8" fill="#fff"/></g>')


def mouth_icon() -> str:
    """Talking lips centred at (0,0), 180 wide."""
    return ('<path d="M-90 0 Q-45 -46 0 -24 Q45 -46 90 0 Q45 62 0 62 Q-45 62 -90 0Z" fill="#e0565b"/>'
            '<ellipse cx="0" cy="10" rx="62" ry="10" fill="#3a0f14"><animate attributeName="ry" values="4;22;8;26;5;18;4" '
            'dur="0.9s" repeatCount="indefinite"/></ellipse>'
            '<path d="M-60 -16 Q-30 -30 -6 -18" fill="none" stroke="#fff" stroke-opacity="0.45" stroke-width="6" stroke-linecap="round"/>')


def stop_icon() -> str:
    return (f'<rect x="-58" y="-58" width="116" height="116" rx="22" fill="{RED}"/>'
            f'<rect x="-26" y="-26" width="52" height="52" rx="6" fill="#fff"/>')


def disc(inner: str, r: float = 105) -> str:
    """An icon sitting on a soft glass disc."""
    return (f'<circle r="{r}" fill="#fff" fill-opacity="0.08" stroke="#fff" stroke-opacity="0.3" stroke-width="3"/>{inner}')


def check(r: float = 40, col: str = GREEN) -> str:
    return (f'<circle r="{r}" fill="{col}"/><path d="M{-r * .45:.0f} 0 l{r * .3:.0f} {r * .35:.0f} l{r * .6:.0f} {-r * .7:.0f}" fill="none" '
            f'stroke="#fff" stroke-width="{r * .25:.0f}" stroke-linecap="round" stroke-linejoin="round"/>')


def cross(r: float = 40) -> str:
    return (f'<circle r="{r}" fill="{RED}"/><path d="M{-r * .4:.0f} {-r * .4:.0f} L{r * .4:.0f} {r * .4:.0f} M{r * .4:.0f} {-r * .4:.0f} L{-r * .4:.0f} {r * .4:.0f}" '
            f'stroke="#fff" stroke-width="{r * .25:.0f}" stroke-linecap="round"/>')


def flow(path: str, n: int = 4, dur: float = 1.6, begin: float = 0, cls: str = "fa", size: float = 24) -> str:
    """Little glowing data packets running along `path`."""
    out = []
    for i in range(n):
        b = begin + i * dur / n
        out.append(f'<rect x="{-size / 2}" y="{-size / 2}" width="{size}" height="{size}" rx="6" class="{cls}" opacity="0">'
                   f'<animateMotion path="{path}" begin="{b:.2f}s" dur="{dur}s" repeatCount="indefinite"/>'
                   f'<animate attributeName="opacity" values="0;1;1;0" keyTimes="0;0.1;0.85;1" begin="{b:.2f}s" dur="{dur}s" repeatCount="indefinite"/></rect>')
    return "".join(out)


def dashes(d: str, cls: str = "sa", width: float = 10, extra: str = "") -> str:
    """A dashed line whose dashes march along it."""
    return (f'<path d="{d}" class="nf {cls}" stroke-width="{width}" stroke-dasharray="4 22" stroke-linecap="round" {extra}>'
            f'<animate attributeName="stroke-dashoffset" from="0" to="-52" dur="0.6s" repeatCount="indefinite"/></path>')


def scene(name: str, body: str) -> None:
    save(SLUG, name, EXTRA_DEFS + body)


# 1. Hook: ChatGPT now watches through your phone camera while you both talk -------------------------
scene("hook", f"""
{voice(250, 560, -1, "sa2", 3, 46, 11)}
{voice(750, 560, 1, "sa", 3, 46, 11, 0.5)}
{bob(place(310, 210, 1, live_phone("hk", 380, 720, "menu")), 6, 3.6)}
<text x="500" y="150" font-size="124" font-weight="700" text-anchor="middle" class="display fw">ChatGPT</text>
""")

# 2. Point it at a menu, a broken part or flat-pack furniture, and it helps -------------------------
FRAME = ''.join(
    f'<path d="M{dx * 150} {dy * 150 - dy * 50} V{dy * 150} H{dx * 150 - dx * 50}" fill="none" class="sa" stroke-width="12" stroke-linecap="round"/>'
    for dx in (-1, 1) for dy in (-1, 1))
scene("uses", f"""
{pop(180, 430, place(0, 0, 0.78, menu()), 0.2)}
{pop(500, 430, place(0, 0, 0.78, gear()), 0.9)}
{pop(820, 430, place(0, 0, 0.72, shelf()), 1.6)}
<g transform="translate(180 430)"><animateTransform attributeName="transform" type="translate"
  values="180 430;180 430;500 430;500 430;820 430;820 430" keyTimes="0;0.2;0.33;0.53;0.66;1" dur="3s" fill="freeze"/>{FRAME}</g>
{pop(180, 650, check(36), 0.6)}
{pop(500, 650, check(36), 1.3)}
{pop(820, 650, check(36), 2.4)}
{bob(place(500, 840, 1, orb(62)), 6, 2.4)}
{voice(570, 840, 1, "sa", 3, 34, 8)}
{voice(430, 840, -1, "sa", 3, 34, 8, 0.4)}
""")

# 3. So how does it listen, watch and talk at the same time? -----------------------------------------
scene("question", f"""
{place(390, 330, 1, live_phone("qs", 220, 420, "gear"))}
{pop(500, 175, disc(eye_icon(), 110), 0.3)}
{pop(185, 560, disc(ear_icon(), 110), 0.6)}
{pop(815, 560, disc(place(0, 0, 0.9, mouth_icon()), 110), 0.9)}
{dashes("M500 285 V340", "sa", 8)}
{dashes("M295 560 H385", "sa", 8)}
{dashes("M705 560 H615", "sa", 8)}
{pop(500, 880, '<circle r="70" class="fa"/><text y="44" font-size="130" font-weight="700" text-anchor="middle" style="fill:#0a0a0a">?</text>', 1.3)}
""")

# 4. It's full duplex: a phone call, not a walkie-talkie --------------------------------------------
ALT_A = '<animate attributeName="opacity" values="1;0" calcMode="discrete" dur="1.6s" repeatCount="indefinite"/>'
ALT_B = '<animate attributeName="opacity" values="0;1" calcMode="discrete" dur="1.6s" repeatCount="indefinite"/>'
small_screen = lambda uid, subj: live_phone(uid, 180, 340, subj)
scene("duplex", f"""
{place(190, 250, 1.05, walkie())}
{place(630, 250, 1.05, walkie("fa2"))}
<g>{ALT_A}{dashes("M280 200 H540", "sa", 10)}{flow("M280 200 H540", 3, 0.8, 0, "fa", 22)}</g>
<g opacity="0">{ALT_B}{dashes("M540 300 H280", "sa2", 10)}{flow("M540 300 H280", 3, 0.8, 0, "fa2", 22)}</g>
{pop(860, 250, cross(46), 0.6)}
<line x1="80" y1="470" x2="920" y2="470" stroke="#fff" stroke-opacity="0.2" stroke-width="4"/>
{place(90, 545, 1, small_screen("d1", "menu"))}
{place(560, 545, 1, small_screen("d2", "gear"))}
{dashes("M295 650 H545", "sa", 10)}{flow("M295 650 H545", 3, 0.8, 0, "fa", 22)}
{dashes("M545 780 H295", "sa2", 10)}{flow("M545 780 H295", 3, 0.8, 0.2, "fa2", 22)}
{pop(860, 715, check(46), 1.2)}
{badge(500, 470, "FULL DUPLEX", 1.6)}
""")

# 5. The old voice mode waited for silence before it answered ----------------------------------------
dots = "".join(
    f'<circle cx="{-50 + k * 50}" cy="0" r="16" fill="#fff"><animate attributeName="opacity" values="0.2;1;0.2" begin="{k * 0.25}s" '
    f'dur="1s" repeatCount="indefinite"/></circle>' for k in range(3))
hourglass = (f'<rect x="-60" y="-92" width="120" height="16" rx="6" fill="#8a5a36"/><rect x="-60" y="76" width="120" height="16" rx="6" fill="#8a5a36"/>'
             f'<path d="M-42 -76 H42 C42 -30 8 -10 5 0 C8 10 42 30 42 76 H-42 C-42 30 -8 10 -5 0 C-8 -10 -42 -30 -42 -76 Z" '
             f'fill="#fff" fill-opacity="0.18" stroke="#fff" stroke-opacity="0.5" stroke-width="4"/>'
             f'<g transform="translate(0 -6)"><g><animateTransform attributeName="transform" type="scale" values="1;0.25" dur="4s" fill="freeze"/>'
             f'<path d="M-34 -58 H34 L0 0 Z" fill="#f2c66d"/></g></g>'
             f'<g transform="translate(0 74)"><g><animateTransform attributeName="transform" type="scale" values="0.3;1" dur="4s" fill="freeze"/>'
             f'<path d="M-36 0 Q0 -50 36 0 Z" fill="#f2c66d"/></g></g>')
wait_screen = (f'<rect x="0" y="0" width="256" height="496" rx="32" fill="url(#screen)"/>'
               f'<g transform="translate(128 250)">{dots}</g>'
               f'<circle cx="128" cy="400" r="34" fill="#fff" opacity="0.15"/>')
scene("oldmode", f"""
{place(260, 900, 1.15, person("right", "fa2", True))}
{voice(355, 410, 1, "sa2", 3, 36, 9)}
{shadow(720, 905, 170, 18)}
{place(580, 380, 1, phone(0, 0, 280, 520, wait_screen))}
{bob(place(720, 240, 0.9, hourglass), 6, 2.2)}
{appear(label(500, 990, "Waits for silence", 54, "fa"), 0.5)}
""")

# 6. A short pause, or a noisy room, could cut you off -----------------------------------------------
bars = []
heights = [60, 110, 80, 150, 120, 70, 130, 90, 40]
for i, hgt in enumerate(heights):
    x = 110 + i * 34
    bars.append(f'<rect x="{x}" y="{380 - hgt / 2}" width="20" height="{hgt}" rx="10" class="fa2">'
                f'<animate attributeName="height" values="{hgt};{hgt * 0.6:.0f};{hgt}" begin="{i * 0.07:.2f}s" dur="0.7s" repeatCount="indefinite"/>'
                f'<animate attributeName="y" values="{380 - hgt / 2};{380 - hgt * 0.3:.0f};{380 - hgt / 2}" begin="{i * 0.07:.2f}s" dur="0.7s" repeatCount="indefinite"/></rect>')
after = []
for i, hgt in enumerate([90, 140, 100, 60, 120, 80]):
    x = 640 + i * 34
    after.append(f'<rect x="{x}" y="{380 - hgt / 2}" width="20" height="{hgt}" rx="10" class="fa2">'
                 f'<animate attributeName="opacity" from="1" to="0.18" begin="1.3s" dur="0.3s" fill="freeze"/></rect>')
noise = "M110 560 " + " ".join(f"L{110 + k * 14} {560 + (18 if k % 2 else -18) * (1 + (k * 7) % 3 * 0.4):.0f}" for k in range(1, 58))
scene("cutoff", f"""
<rect x="70" y="230" width="860" height="300" rx="34" fill="#fff" fill-opacity="0.06" stroke="#fff" stroke-opacity="0.2" stroke-width="3"/>
{''.join(bars)}
<text x="510" y="400" font-size="54" font-weight="700" text-anchor="middle" class="fw" opacity="0.8">um...</text>
{''.join(after)}
<path d="{noise}" class="nf sw" stroke-width="5" stroke-linejoin="round" opacity="0.45">
  <animateTransform attributeName="transform" type="translate" values="0 0;0 -6;0 4;0 0" dur="0.25s" repeatCount="indefinite"/></path>
<g opacity="0">{fade(1.1, 0.15)}
  <line x1="605" y1="210" x2="605" y2="600" stroke="{RED}" stroke-width="10" stroke-linecap="round"/>
  {place(605, 190, 1, cross(40))}</g>
{bob(place(780, 820, 1, orb(70)), 5, 1.2)}
{voice(860, 820, 1, "sa", 3, 34, 9, 1.3)}
{place(250, 990, 0.6, person("right", "fa2", False))}
{badge(470, 700, "CUT OFF", 1.4, "fa2")}
""")

# 7. GPT-Live one point two takes in your voice and camera as one nonstop stream ---------------------
frames = []
for k, subj in enumerate(("menu", "gear", "shelf", "menu", "gear", "shelf")):
    frames.append(f'<g transform="translate({k * 170} 0)"><rect x="0" y="0" width="150" height="130" rx="12" fill="url(#room)" stroke="#fff" stroke-opacity="0.5" stroke-width="3"/>'
                  f'{place(75, 64, 0.32, SUBJECTS[subj]())}</g>')
strip = "".join(frames)
wave = "".join(f'<rect x="{k * 30}" y="{-((k * 37) % 70 + 20)}" width="16" height="{2 * ((k * 37) % 70 + 20)}" rx="8" class="fa2"/>' for k in range(36))
chip = (f'{shadow(0, 190, 170, 18)}'
        + "".join(f'<rect x="{-120 + k * 40}" y="-178" width="14" height="36" rx="4" fill="#bdbdc8"/><rect x="{-120 + k * 40}" y="142" width="14" height="36" rx="4" fill="#bdbdc8"/>' for k in range(7))
        + f'<rect x="-160" y="-150" width="320" height="300" rx="30" fill="url(#metal)" stroke="#fff" stroke-opacity="0.35" stroke-width="4"/>'
        + f'<rect x="-120" y="-110" width="240" height="220" rx="20" fill="#0c0c12"/>'
        + place(0, 0, 1, orb(62)))
scene("stream", f"""
<defs><clipPath id="stc"><rect x="60" y="170" width="580" height="460" rx="30"/></clipPath></defs>
<rect x="60" y="170" width="580" height="460" rx="30" fill="#fff" fill-opacity="0.05" stroke="#fff" stroke-opacity="0.2" stroke-width="3"/>
<g clip-path="url(#stc)">
  <g transform="translate(0 210)"><g><animateTransform attributeName="transform" type="translate" from="-510 0" to="0 0" dur="3s" repeatCount="indefinite"/>{strip}<g transform="translate(-1020 0)">{strip}</g></g></g>
  <g transform="translate(0 520)"><g><animateTransform attributeName="transform" type="translate" from="-540 0" to="0 0" dur="3s" repeatCount="indefinite"/>{wave}<g transform="translate(-1080 0)">{wave}</g></g></g>
</g>
<path d="M600 275 C660 275 650 470 720 470 M600 520 C660 520 650 470 720 470" class="nf sw" stroke-width="5" opacity="0.4"/>
{place(800, 470, 0.95, chip)}
{badge(500, 860, "GPT-LIVE-1.2", 1.0)}
""")

# 8. Many times a second, it decides: talk, keep listening, or stop ----------------------------------
cx, cy, R = 500, 620, 340


def arc(a0: float, a1: float, r: float) -> str:
    x0, y0 = cx + r * math.cos(math.radians(a0)), cy + r * math.sin(math.radians(a0))
    x1, y1 = cx + r * math.cos(math.radians(a1)), cy + r * math.sin(math.radians(a1))
    return f"M{x0:.0f} {y0:.0f} A{r} {r} 0 0 1 {x1:.0f} {y1:.0f}"


def at(a: float, r: float) -> tuple[float, float]:
    return cx + r * math.cos(math.radians(a)), cy + r * math.sin(math.radians(a))


segs = "".join(f'<path d="{arc(180 + i * 60 + 2, 240 + i * 60 - 2, R)}" fill="none" stroke="{col}" stroke-width="44" opacity="0.85"/>'
               for i, col in enumerate(("#e0565b", "#3d8bff", RED)))
ix = [at(210, 228), at(270, 228), at(330, 228)]
ticks = "".join(f'<line x1="{at(180 + k * 10, R - 34)[0]:.0f}" y1="{at(180 + k * 10, R - 34)[1]:.0f}" x2="{at(180 + k * 10, R - 54)[0]:.0f}" '
                f'y2="{at(180 + k * 10, R - 54)[1]:.0f}" stroke="#fff" stroke-opacity="0.4" stroke-width="4"/>' for k in range(19))
scene("decide", f"""
{shadow(cx, cy + 40, 380, 22)}
<path d="{arc(180, 360, R + 40)} L{cx - R + 40 - 80} {cy}" fill="#fff" fill-opacity="0.05"/>
{segs}{ticks}
{place(ix[0][0], ix[0][1], 0.62, mouth_icon())}
{place(ix[1][0], ix[1][1], 0.72, ear_icon())}
{place(ix[2][0], ix[2][1], 0.62, stop_icon())}
<g transform="translate({cx} {cy})"><g>
  <animateTransform attributeName="transform" type="rotate" values="-60;0;-60;60;0;-55;0;0;60;-60" dur="2.2s" repeatCount="indefinite"/>
  <path d="M-16 0 L0 -300 L16 0 Z" fill="url(#steel)"/></g>
  <circle r="40" fill="url(#metal)" stroke="#fff" stroke-opacity="0.4" stroke-width="4"/><circle r="12" class="fa"/></g>
{badge(500, 800, "MANY TIMES A SECOND", 0.8)}
""")

# 9. But the voice you hear isn't the one doing the hard thinking ------------------------------------


def drape(x0: float, x1: float, origin: float, to: float, begin: float) -> str:
    folds = "".join(f'<path d="M{x0 + k * (x1 - x0) / 5:.0f} 190 V880" stroke="#5a0f16" stroke-width="5" opacity="0.6"/>' for k in range(1, 5))
    return (f'<g transform="translate({origin} 0)"><g><animateTransform attributeName="transform" type="scale" from="1 1" to="{to} 1" '
            f'begin="{begin}s" dur="1.2s" fill="freeze"/><g transform="translate({-origin} 0)">'
            f'<path d="M{x0} 180 H{x1} V860 Q{(x0 + x1) / 2} 900 {x0} 860 Z" fill="url(#drape)"/>{folds}</g></g></g>')


scene("behind", f"""
<rect x="470" y="180" width="470" height="700" fill="#08080c"/>
<circle cx="705" cy="560" r="230" fill="#3d8bff" opacity="0.25" filter="url(#soft)"/>
{place(705, 880, 1.15, rack())}
{drape(470, 705, 470, 0.35, 0.6)}
{drape(705, 940, 940, 0.35, 0.6)}
<rect x="455" y="160" width="500" height="26" rx="13" fill="url(#steel)"/>
{place(80, 330, 1, live_phone("bh", 260, 480, "gear"))}
{voice(350, 700, 1, "sa", 3, 30, 8)}
{pop(705, 120, '<circle r="56" class="fa"/><text y="36" font-size="100" font-weight="700" text-anchor="middle" style="fill:#0a0a0a">?</text>', 1.6)}
""")

# 10. Tough questions go to a bigger model in the background, while it keeps chatting -----------------
pipe = "M470 430 C470 250 800 250 800 330"
back = "M800 330 C800 250 470 250 470 430"
scene("delegate", f"""
{place(170, 940, 0.78, person("right", "fa2", False))}
{place(370, 430, 1, live_phone("dg", 200, 380, "shelf"))}
{voice(370, 620, -1, "sa", 3, 30, 8)}
<path d="{pipe}" fill="none" stroke="#fff" stroke-opacity="0.18" stroke-width="30" stroke-linecap="round"/>
{flow(pipe, 3, 1.4, 0, "fa", 24)}
{flow(back, 3, 1.4, 0.7, "fa2", 18)}
{place(800, 890, 1.05, rack())}
{appear(label(800, 230, "Bigger model", 48, "fa"), 0.6)}
""")

# 11. OpenAI admits it can misread small text, or think you did a step you skipped --------------------
tiny = "".join(f'<rect x="-110" y="{-60 + k * 26}" width="{220 - (k * 41) % 80}" height="10" rx="5" fill="#3a3122"/>' for k in range(6))
lens = (f'<defs><clipPath id="lensc"><circle r="140"/></clipPath></defs>'
        f'<g clip-path="url(#lensc)"><rect x="-150" y="-150" width="300" height="300" fill="url(#paper)"/>'
        f'<g filter="url(#blur3)" transform="scale(1.3)">{tiny}</g></g>'
        f'<circle r="140" fill="none" stroke="#2a2a32" stroke-width="26"/><circle r="140" fill="none" stroke="url(#steel)" stroke-width="12"/>'
        f'<line x1="100" y1="100" x2="210" y2="210" stroke="#2a2a32" stroke-width="40" stroke-linecap="round"/>')
rows = "".join(
    f'<rect x="40" y="{70 + k * 110}" width="60" height="60" rx="12" fill="#fff" stroke="#2a2a32" stroke-width="5"/>'
    f'<rect x="130" y="{90 + k * 110}" width="{150 - k * 20}" height="18" rx="9" fill="#3a3122" opacity="0.7"/>' for k in range(3))
checklist = (f'{shadow(170, 420, 190, 16)}<rect x="0" y="0" width="340" height="410" rx="22" fill="url(#paper)" stroke="#c9c0a8" stroke-width="3"/>'
             f'<rect x="120" y="-20" width="100" height="40" rx="10" fill="url(#metal)"/>{rows}'
             f'{pop(70, 100, check(34), 0.4)}'
             f'{pop(70, 210, check(34, RED), 1.4)}')
scene("limits", f"""
{bob(place(250, 470, 1.25, lens), 8, 2.6)}
{place(555, 280, 1.15, checklist)}
{pop(250, 470, '<text y="40" font-size="130" font-weight="700" text-anchor="middle" class="fa2">?</text>', 0.8)}
{appear(label(750, 830, "Skipped step", 50, "fa2"), 1.6)}
""")

# 12. It's live today for paid users on iPhone and Android ---------------------------------------------
scene("today", f"""
{bob(place(150, 200, 1, live_phone("t1", 300, 580, "menu", True)), 8, 3.2)}
{bob(place(550, 200, 1, live_phone("t2", 300, 580, "shelf", False)), 8, 3.2, 0.6)}
{appear(label(300, 870, "iPhone", 50), 0.3)}
{appear(label(700, 870, "Android", 50), 0.6)}
""")

# 13. So it never waits its turn. It listens, watches and talks at once --------------------------------
RC = (500, 470)
ring = []
for k, (icon, sc) in enumerate(((eye_icon(), 0.62), (ear_icon(), 0.8), (mouth_icon(), 0.6))):
    a = -90 + k * 120
    x, y = 330 * math.cos(math.radians(a)), 330 * math.sin(math.radians(a))
    ring.append(f'<g transform="translate({x:.0f} {y:.0f})"><g><animateTransform attributeName="transform" type="rotate" '
                f'from="0" to="-360" dur="9s" repeatCount="indefinite"/>{disc(place(0, 0, sc, icon), 78)}</g></g>')
scene("payoff", f"""
{waves(RC[0], RC[1], "sa", 3, 180, 420, 2.4, 6)}
<circle cx="{RC[0]}" cy="{RC[1]}" r="330" fill="none" stroke="#fff" stroke-opacity="0.18" stroke-width="4" stroke-dasharray="10 16"/>
<g transform="translate({RC[0]} {RC[1]})"><g><animateTransform attributeName="transform" type="rotate" from="0" to="360" dur="9s" repeatCount="indefinite"/>{"".join(ring)}</g></g>
{place(385, 250, 1, live_phone("po", 230, 440, "menu"))}
{appear('<text x="500" y="975" font-size="84" text-anchor="middle" class="display fw">ALL AT ONCE</text>', 0.8)}
""")
