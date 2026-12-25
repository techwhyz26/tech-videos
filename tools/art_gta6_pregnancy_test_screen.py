"""Illustrations for the 'gta6-pregnancy-test-screen' video. Run:  python tools/art_gta6_pregnancy_test_screen.py

A creator (MORPH) fitted a 160x80 colour screen and an ESP32-S3 Wi-Fi chip inside a Clearblue digital pregnancy
test. An Xbox Series X runs GTA 6; a capture device feeds a computer running MicroStream, which shrinks each
frame and sends it over Wi-Fi to the test. First try: about half a frame a second; after two days, past 12.

Objects (the test stick, its little screen picture, the console, the computer, a controller, a person) are drawn
once in their own coordinates and placed with place(). The game picture is a generic sunset city with a car: no
game logos or characters.
"""
from artlib import appear, badge, bob, draw, fade, label, pop, save, shadow, waves

SLUG = "gta6-pregnancy-test-screen"
SUN = "#ffd36b"
PINK = "#ff6b9a"
CYAN = "#38c6ff"
GREEN = "#3ddc84"
RED = "#ff4d4d"

EXTRA_DEFS = f"""<defs>
<linearGradient id="plastic" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ffffff"/><stop offset="0.6" stop-color="#e6e8f0"/><stop offset="1" stop-color="#aeb2c2"/></linearGradient>
<linearGradient id="capblue" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#6f8cff"/><stop offset="1" stop-color="#2a3a9c"/></linearGradient>
<linearGradient id="xbox" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#2a2a30"/><stop offset="0.5" stop-color="#16161a"/><stop offset="1" stop-color="#0b0b0e"/></linearGradient>
<linearGradient id="pcb" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#1f8a4c"/><stop offset="1" stop-color="#0d4a28"/></linearGradient>
<radialGradient id="vent" cx="0.5" cy="0.5" r="0.5"><stop offset="0" stop-color="{GREEN}" stop-opacity="0.9"/><stop offset="1" stop-color="#0b3a1e"/></radialGradient>
</defs>"""


def place(x: float, y: float, s: float, inner: str) -> str:
    return f'<g transform="translate({x} {y}) scale({s})">{inner}</g>'


def tilt(inner: str, deg: float, x: float = 0, y: float = 0) -> str:
    return f'<g transform="rotate({deg} {x} {y})">{inner}</g>'


# --- the game picture on the tiny screen (200 x 100 units = the 160 x 80 panel) ----------------------

def mini_car(color: str = PINK) -> str:
    """A tiny sports car, (0,0) = between the wheels, about 46 wide."""
    return (f'<path d="M-23 -4 q0 -5 4 -6 l8 -1 q4 -6 11 -6 q8 0 12 5 l9 2 q3 1 3 5 v2 h-47 z" fill="{color}"/>'
            f'<path d="M-9 -11 q3 -4 9 -5 q6 0 9 4 z" fill="#1d2440"/>'
            f'<circle cx="-13" cy="-1" r="4.5" fill="#0d0d10"/><circle cx="13" cy="-1" r="4.5" fill="#0d0d10"/>'
            f'<rect x="21" y="-8" width="3" height="2.4" fill="{SUN}"/>')


def car_motion(fps: float | None, dur: float = 2.4, x0: float = -30, x1: float = 230) -> str:
    """The car drives across; with fps set it jumps in steps, like a stream that only shows `fps` frames a second."""
    if fps is None:
        return (f'<animateTransform attributeName="transform" type="translate" values="{x0} 84;{x1} 84" '
                f'dur="{dur}s" repeatCount="indefinite"/>')
    steps = max(2, int(round(dur * fps)))
    vals = ";".join(f"{x0 + (x1 - x0) * k / steps:.1f} 84" for k in range(steps))
    return (f'<animateTransform attributeName="transform" type="translate" calcMode="discrete" values="{vals}" '
            f'dur="{dur}s" repeatCount="indefinite"/>')


def game(uid: str, fps: float | None = 12, dur: float = 2.4, grid: bool = True, x0: float = -30, x1: float = 230) -> str:
    """A sunset city with a car on the coast road, drawn in a 200 x 100 box at (0,0)."""
    towers = "".join(
        f'<rect x="{x}" y="{62 - h}" width="13" height="{h}" fill="#2a1840"/>'
        f'<rect x="{x + 3}" y="{66 - h}" width="3" height="3" fill="{SUN}" opacity="0.7"/>'
        f'<rect x="{x + 8}" y="{72 - h}" width="3" height="3" fill="{SUN}" opacity="0.5"/>'
        for x, h in ((8, 22), (24, 34), (40, 26), (118, 30), (134, 42), (150, 24), (168, 36)))
    palm = ('<path d="M186 82 q-4 -22 0 -40" stroke="#3a2418" stroke-width="3" fill="none"/>'
            + "".join(f'<path d="M186 42 q{dx * 0.5} {dy - 6} {dx} {dy}" stroke="#1d3b2a" stroke-width="3.5" fill="none" stroke-linecap="round"/>'
                      for dx, dy in ((-16, 4), (-12, -8), (10, -8), (16, 4), (4, 10))))
    pix = ""
    if grid:
        pix = (f'<pattern id="{uid}px" width="5" height="5" patternUnits="userSpaceOnUse">'
               f'<path d="M5 0 H0 V5" fill="none" stroke="#000" stroke-width="0.7" opacity="0.35"/></pattern>'
               f'<rect width="200" height="100" fill="url(#{uid}px)"/>')
    return f"""
<linearGradient id="{uid}sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#2b1458"/>
<stop offset="0.6" stop-color="{PINK}"/><stop offset="1" stop-color="#ffb057"/></linearGradient>
<clipPath id="{uid}c"><rect width="200" height="100"/></clipPath>
<g clip-path="url(#{uid}c)">
<rect width="200" height="64" fill="url(#{uid}sky)"/>
<circle cx="88" cy="56" r="17" fill="{SUN}"/>
{towers}
<rect y="62" width="200" height="14" fill="#3b2a6e"/>
<rect x="30" y="67" width="40" height="2" fill="{SUN}" opacity="0.6"/><rect x="100" y="70" width="30" height="2" fill="{SUN}" opacity="0.5"/>
<rect y="76" width="200" height="24" fill="#2c2c36"/>
<rect y="87" width="200" height="2" fill="#fff" opacity="0.15"/>
<g>{car_motion(fps, dur, x0, x1)}{mini_car()}</g>
{palm}
{pix}
</g>"""


def screen_text(text: str, size: float = 34, cls: str = "fw") -> str:
    return f'<rect width="200" height="100" fill="#0b0b10"/><text x="100" y="{50 + size * 0.36:.0f}" font-size="{size}" font-weight="700" text-anchor="middle" class="{cls}">{text}</text>'


# --- the test stick -----------------------------------------------------------------------------------

def test_stick(screen: str = "", open_top: bool = False, xray: str = "", glow: bool = True) -> str:
    """A digital pregnancy test lying flat, (0,0) = centre of its screen. About 940 wide, 160 tall.
    `screen` is drawn in the 200 x 100 screen box. `xray` is drawn over a see-through shell (insides)."""
    ridges = "".join(f'<rect x="{-420 + k * 22}" y="-40" width="8" height="80" rx="4" fill="#c9ccd8"/>' for k in range(5))
    body = '<rect x="-460" y="-62" width="820" height="124" rx="62" fill="url(#plastic)" stroke="#8d91a3" stroke-width="3"/>'
    bezel = '<rect x="-140" y="-80" width="280" height="160" rx="50" fill="url(#plastic)" stroke="#8d91a3" stroke-width="3"/>'
    cap = ('<rect x="320" y="-58" width="160" height="116" rx="54" fill="url(#capblue)"/>'
           '<rect x="330" y="-50" width="140" height="22" rx="11" fill="#fff" opacity="0.25"/>')
    shine = '<rect x="-430" y="-52" width="740" height="14" rx="7" fill="#fff" opacity="0.7"/>'
    lid = ""
    if open_top:
        body = body.replace('fill="url(#plastic)"', 'fill="url(#plastic)" opacity="0.35"')
        bezel = bezel.replace('fill="url(#plastic)"', 'fill="url(#plastic)" opacity="0.35"')
    glowing = (f'<rect x="-108" y="-58" width="216" height="116" rx="12" fill="{CYAN}" opacity="0.35" filter="url(#glow)">'
               f'<animate attributeName="opacity" values="0.2;0.5;0.2" dur="2s" repeatCount="indefinite"/></rect>') if glow else ""
    return f"""{shadow(0, 120, 430, 22)}
{body}{ridges}{cap}{bezel}{shine}
{xray}{lid}
{glowing}
<rect x="-104" y="-54" width="208" height="108" rx="10" fill="#050507"/>
<g transform="translate(-100 -50)">{screen}</g>
<rect x="-104" y="-54" width="208" height="108" rx="10" fill="none" stroke="#000" stroke-width="4"/>
<path d="M-100 -50 h60 l-30 100 h-30 z" fill="#fff" opacity="0.08"/>"""


def esp32() -> str:
    """The ESP32-S3 board: a green board 230 x 120 at (0,0) centre with a metal shield and a zigzag antenna."""
    pads = "".join(f'<rect x="{-104 + k * 18}" y="50" width="9" height="12" fill="#e0b44a"/>' for k in range(12))
    return f"""<rect x="-115" y="-60" width="230" height="120" rx="10" fill="url(#pcb)" stroke="#0a2c18" stroke-width="3"/>
<rect x="-90" y="-44" width="120" height="86" rx="6" fill="url(#steel)"/>
<rect x="-82" y="-36" width="104" height="70" rx="4" fill="none" stroke="#9c9cab" stroke-width="2"/>
<path d="M48 -40 h50 v14 h-50 v14 h50 v14 h-50 v14 h50" fill="none" stroke="#e0b44a" stroke-width="6" stroke-linejoin="round"/>
{pads}"""


# --- the console, computer and friends ---------------------------------------------------------------

def console() -> str:
    """A tall matte-black console standing up, (0,0) = foot centre, about 470 tall, green glow in its top vent."""
    holes = "".join(f'<circle cx="{-70 + (k % 8) * 20}" cy="{-452 + (k // 8) * 12}" r="4" fill="#000" opacity="0.7"/>' for k in range(16))
    return f"""{shadow(0, 8, 160, 20)}
<rect x="-120" y="-440" width="240" height="440" rx="16" fill="url(#xbox)" stroke="#fff" stroke-opacity="0.18" stroke-width="3"/>
<ellipse cx="0" cy="-440" rx="120" ry="30" fill="#1b1b20"/>
<ellipse cx="0" cy="-440" rx="96" ry="22" fill="url(#vent)">
<animate attributeName="opacity" values="0.6;1;0.6" dur="1.8s" repeatCount="indefinite"/></ellipse>
{holes}
<circle cx="-82" cy="-392" r="10" fill="#fff" opacity="0.9"/>
<rect x="-90" y="-60" width="60" height="10" rx="5" fill="#000"/>
<rect x="100" y="-430" width="10" height="420" rx="5" fill="#fff" opacity="0.06"/>"""


def controller(s: float = 1) -> str:
    """A gamepad centred at (0,0), about 300 wide."""
    return place(0, 0, s, f"""
<path d="M-150 -30 q0 -60 60 -60 h180 q60 0 60 60 l20 90 q8 50 -36 50 q-30 0 -50 -40 h-168 q-20 40 -50 40 q-44 0 -36 -50 z" fill="url(#xbox)" stroke="#fff" stroke-opacity="0.25" stroke-width="4"/>
<path d="M-100 -20 h20 v-20 h20 v20 h20 v20 h-20 v20 h-20 v-20 h-20 z" fill="#3a3a44"/>
<circle cx="70" cy="-40" r="14" fill="{GREEN}"/><circle cx="100" cy="-14" r="14" fill="{RED}"/>
<circle cx="40" cy="-14" r="14" fill="{CYAN}"/><circle cx="70" cy="12" r="14" fill="{SUN}"/>
<circle cx="-30" cy="30" r="22" fill="#2a2a32"/><circle cx="30" cy="30" r="22" fill="#2a2a32"/>""")


def monitor(uid: str, inner: str, w: float = 380, h: float = 240) -> str:
    """A computer monitor at (0,0) top-left with a w x h screen; `inner` in screen coordinates."""
    return f"""{shadow(w / 2, h + 90, w * 0.4, 16)}
<rect x="{w / 2 - 18}" y="{h + 16}" width="36" height="60" fill="#2a2a32"/>
<rect x="{w / 2 - 110}" y="{h + 70}" width="220" height="16" rx="8" fill="url(#metal)"/>
<rect x="-16" y="-16" width="{w + 32}" height="{h + 32}" rx="16" fill="#101015" stroke="#fff" stroke-opacity="0.28" stroke-width="4"/>
<clipPath id="{uid}m"><rect width="{w}" height="{h}" rx="6"/></clipPath>
<g clip-path="url(#{uid}m)"><rect width="{w}" height="{h}" fill="url(#screen)"/>{inner}</g>"""


def capture_box() -> str:
    """A small capture device, 160 x 70 centred at (0,0)."""
    return (f'{shadow(0, 50, 90, 10)}<rect x="-80" y="-35" width="160" height="70" rx="14" fill="url(#metal)" stroke="#fff" stroke-opacity="0.3" stroke-width="3"/>'
            f'<circle cx="50" cy="0" r="7" fill="{RED}"><animate attributeName="opacity" values="1;0.2;1" dur="0.8s" repeatCount="indefinite"/></circle>'
            f'<rect x="-60" y="-10" width="60" height="20" rx="4" fill="#000"/>')


def person() -> str:
    """A stylised person sitting, holding a controller, seen from behind-left. (0,0) = seat."""
    return f"""{shadow(0, 20, 120, 14)}
<rect x="-90" y="-40" width="180" height="60" rx="24" fill="#3b2a6e"/>
<path d="M-60 -40 q0 -150 60 -160 q60 10 60 160 z" fill="{CYAN}"/>
<circle cx="0" cy="-236" r="44" fill="#e8b48c"/>
<path d="M-46 -246 q4 -46 48 -44 q42 4 44 40 q-36 -18 -92 4 z" fill="#2a1d18"/>
<path d="M40 -150 q60 10 80 -20" stroke="{CYAN}" stroke-width="30" fill="none" stroke-linecap="round"/>
<g transform="translate(140 -175) rotate(-15)">{controller(0.38)}</g>"""


def frames_flying(x0: float, y0: float, x1: float, y1: float, uid: str, n: int = 4, dur: float = 1.6,
                  begin: float = 0, size: float = 60) -> str:
    """Little picture frames flying along a line (the compressed frames)."""
    out = []
    for i in range(n):
        b = begin + i * dur / n
        out.append(f'<g opacity="0"><animateMotion path="M{x0} {y0} L{x1} {y1}" begin="{b:.2f}s" dur="{dur}s" repeatCount="indefinite"/>'
                   f'<animate attributeName="opacity" values="0;1;1;0" keyTimes="0;0.1;0.85;1" begin="{b:.2f}s" dur="{dur}s" repeatCount="indefinite"/>'
                   f'<g transform="translate({-size / 2} {-size / 4}) scale({size / 200})">'
                   f'<rect x="-8" y="-8" width="216" height="116" rx="10" fill="#fff"/>{game(f"{uid}{i}", None, 3, False)}</g></g>')
    return "".join(out)


def wifi(cx: float, cy: float, begin: float = 0, cls: str = "sa", s: float = 1) -> str:
    arcs = "".join(
        f'<path d="M{-r} {-r * 0.2} A{r} {r} 0 0 1 {r} {-r * 0.2}" class="nf {cls}" stroke-width="16" stroke-linecap="round" opacity="0.2">'
        f'<animate attributeName="opacity" values="0.2;1;0.2" begin="{begin + k * 0.25}s" dur="1.2s" repeatCount="indefinite"/></path>'
        for k, r in enumerate((40, 80, 120)))
    return place(cx, cy, s, f'<circle r="16" class="fa"/>{arcs}')


def scene(name: str, body: str) -> None:
    save(SLUG, name, EXTRA_DEFS + body)


QMARK = '<circle r="90" class="fa"/><text y="56" font-size="170" font-weight="700" text-anchor="middle" style="fill:#0a0a0a">?</text>'
CROSS = f'<circle r="54" fill="{RED}"/><path d="M-22 -22 L22 22 M22 -22 L-22 22" stroke="#fff" stroke-width="13" stroke-linecap="round"/>'

# 1. Hook: GTA Six is running on a pregnancy test. (visible from frame one; reused as the loop's last scene)
scene("hook", f"""
<text x="500" y="200" font-size="190" text-anchor="middle" class="display fa">GTA 6</text>
{bob(place(500, 520, 0.92, tilt(test_stick(game("h", 12)), -8)), 10, 3.4)}
<text x="500" y="860" font-size="72" text-anchor="middle" class="display fw">ON A PREGNANCY TEST</text>
""")

# 2. So how does a test stick play GTA?
scene("question", f"""
{place(330, 600, 0.62, tilt(test_stick(screen_text("?", 80, "fa")), -70))}
{bob(place(720, 640, 0.95, controller()), 8, 2.6)}
<path d="M430 560 Q 560 440 680 540" class="nf sw" stroke-width="6" stroke-dasharray="10 14" opacity="0.6">
<animate attributeName="stroke-dashoffset" from="0" to="-48" dur="0.8s" repeatCount="indefinite"/></path>
{pop(560, 260, QMARK, 0.5)}
""")

# 3. It doesn't. An Xbox plays; the test just watches.
scene("answer", f"""
{place(300, 860, 1.25, console())}
{pop(300, 240, '<rect x="-150" y="-44" width="300" height="88" rx="22" fill="#3ddc84"/><text y="17" font-size="48" font-weight="700" text-anchor="middle" style="fill:#0a0a0a">PLAYS GTA</text>', 0.8)}
{place(770, 560, 0.42, tilt(test_stick(game("a", 12)), -90))}
<path d="M470 520 H690" class="nf sa" stroke-width="10" stroke-dasharray="6 18" stroke-linecap="round">
<animate attributeName="stroke-dashoffset" from="0" to="-48" dur="0.6s" repeatCount="indefinite"/></path>
{appear(label(770, 900, "Just a screen", 48, "fa2"), 1.4)}
""")

# 4. A creator called Morph hid a color screen inside a Clearblue digital test.
panel = (f'<g><animateTransform attributeName="transform" type="translate" values="0 -330;0 -330;0 0" keyTimes="0;0.3;1" '
         f'dur="1.6s" fill="freeze"/>'
         f'<rect x="-120" y="-66" width="240" height="132" rx="12" fill="url(#metal)" stroke="#fff" stroke-opacity="0.4" stroke-width="3"/>'
         f'<g transform="translate(-100 -50)">{game("p", 12)}</g>'
         f'<rect x="-30" y="66" width="60" height="40" fill="#e0b44a"/></g>')
scene("inside", f"""
{place(500, 560, 0.95, test_stick(screen="", open_top=True, glow=False) + panel)}
{appear('<g transform="translate(500 300)">' + "".join(f'<path d="M{dx} -40 v60 l-18 -18 M{dx} 20 l18 -18" class="nf sw" stroke-width="8" stroke-linecap="round"/>' for dx in (-60, 60)) + '</g>', 0.1)}
{appear(label(500, 830, "Color screen inside", 56, "fa2"), 1.4)}
""")

# 5. One hundred sixty by eighty pixels. A four K TV has over six hundred times more.
tvgrid = "".join(f'<line x1="{x}" y1="0" x2="{x}" y2="300" stroke="#000" stroke-width="1" opacity="0.12"/>' for x in range(0, 520, 8))
big = (f'<g transform="translate(40 160)">{shadow(260, 370, 220, 16)}'
       f'<rect x="-16" y="-16" width="552" height="332" rx="16" fill="#0c0c10" stroke="#fff" stroke-opacity="0.28" stroke-width="4"/>'
       f'<g transform="scale(2.6 3)">{game("t", None, 2.4, False)}</g>{tvgrid}'
       f'<rect x="240" y="316" width="40" height="40" fill="#2a2a32"/><rect x="150" y="350" width="220" height="14" rx="7" fill="url(#metal)"/></g>')
tiny = place(810, 340, 0.62, tilt(test_stick(game("s", 12)), -90))
scene("pixels", f"""
{big}
{tiny}
{appear(label(300, 640, "4K TV", 56), 1.6)}
{label(810, 720, "160 x 80", 56, "fa2")}
{badge(500, 860, "600x MORE PIXELS", 2.0)}
""")

# 6. Beside it sits a tiny chip with Wi-Fi built in.
scene("chip", f"""
{place(500, 400, 0.95, test_stick(game("c", 12), open_top=True, glow=False, xray='<g transform="translate(230 0) scale(0.42)">' + esp32() + '</g>'))}
{pop(720, 720, '<g transform="scale(1.45)">' + esp32() + '</g>', 0.6)}
<path d="M718 470 L720 610" class="nf sw" stroke-width="5" stroke-dasharray="8 10" opacity="0.6"/>
{waves(860, 680, "sa", 3, 30, 170, 1.6, 7, start=0.9)}
{appear(label(300, 720, "ESP32-S3", 58, "fa"), 1.0)}
{appear(label(300, 790, "Wi-Fi chip", 46, "fw"), 1.2)}
""")

# 7. A computer grabs the Xbox picture and shrinks every frame.
shrink = (f'<g transform="translate(190 130)"><g>'
          f'<animateTransform attributeName="transform" type="scale" values="1.6;1.6;0.6;0.6" keyTimes="0;0.25;0.7;1" dur="1.6s" repeatCount="indefinite"/>'
          f'<g transform="translate(-100 -50)"><rect x="-6" y="-6" width="212" height="112" rx="8" fill="#fff"/>{game("k", None, 3, False)}</g></g></g>'
          f'<rect width="380" height="34" fill="#2a2a32"/><circle cx="20" cy="17" r="7" fill="{RED}"/><circle cx="42" cy="17" r="7" fill="{SUN}"/>'
          f'<text x="200" y="26" font-size="24" font-weight="700" text-anchor="middle" class="fw">MicroStream</text>')
scene("computer", f"""
{place(170, 780, 0.75, console())}
<path d="M230 640 C 300 640 300 700 370 700" class="nf" stroke="#1b1b20" stroke-width="16" stroke-linecap="round"/>
{place(440, 700, 1, capture_box())}
<path d="M520 700 C 580 700 560 620 600 600" class="nf" stroke="#1b1b20" stroke-width="16" stroke-linecap="round"/>
{place(560, 300, 1, monitor("m", shrink))}
{appear(label(170, 860, "Xbox", 46), 0.2)}
{appear(label(440, 800, "Capture", 46), 0.5)}
{appear(label(750, 680, "Shrinks frames", 46, "fa2"), 1.0)}
""")

# 8. Then it fires them over Wi-Fi into the test.
scene("wifi", f"""
{place(40, 380, 0.62, monitor("w", '<rect width="380" height="240" fill="url(#screen)"/><text x="190" y="135" font-size="40" font-weight="700" text-anchor="middle" class="fa">MicroStream</text>'))}
{wifi(158, 330, 0, "sa", 0.9)}
{frames_flying(300, 430, 690, 520, "f", 4, 1.4, 0.2, 90)}
{bob(place(800, 520, 0.5, tilt(test_stick(game("w2", 12)), -80)), 8, 3)}
{badge(500, 860, "OVER WI-FI", 1.0)}
""")

# 9. The first try? Half a frame per second.
spinner = (f'<g transform="translate(860 230)"><circle r="56" class="nf sw" stroke-width="12" opacity="0.2"/>'
           f'<path d="M0 -56 A56 56 0 0 1 56 0" class="nf sa2" stroke-width="12" stroke-linecap="round">'
           f'<animateTransform attributeName="transform" type="rotate" from="0" to="360" dur="1s" repeatCount="indefinite"/></path></g>')
scene("slow", f"""
{place(500, 470, 1.0, test_stick(game("sl", 0.5, 8, x0=30, x1=210), glow=False))}
{spinner}
{pop(500, 790, f'<rect x="-210" y="-70" width="420" height="140" rx="30" fill="{RED}"/><text y="34" font-size="96" font-weight="700" text-anchor="middle" style="fill:#fff">0.5 FPS</text>', 0.6)}
""")

# 10. Two days later, over twelve, stutters and all.
ticks = "".join(f'<line x1="0" y1="-170" x2="0" y2="-140" stroke="#fff" stroke-width="6" opacity="0.6" transform="rotate({a})"/>' for a in range(-90, 91, 30))
needle = ('<g><animateTransform attributeName="transform" type="rotate" values="-86;-86;55;48;55" keyTimes="0;0.1;0.6;0.8;1" '
          'dur="2.4s" fill="freeze"/><rect x="-7" y="-150" width="14" height="160" rx="7" class="fa"/></g>'
          '<circle r="22" fill="#fff"/>')
gauge = (f'<g transform="translate(500 420)"><path d="M-180 0 A180 180 0 0 1 180 0" class="nf" stroke="#2a2a32" stroke-width="40"/>'
         f'<path d="M-180 0 A180 180 0 0 1 180 0" class="nf sa" stroke-width="40" pathLength="1" stroke-dasharray="1" stroke-dashoffset="1">'
         f'<animate attributeName="stroke-dashoffset" from="1" to="0.18" begin="0.24s" dur="1.2s" fill="freeze"/></path>'
         f'{ticks}{needle}</g>')
scene("fast", f"""
{gauge}
{place(500, 660, 0.72, test_stick(game("fa", 12)))}
{badge(500, 880, "12+ FPS", 1.6)}
{appear(label(500, 130, "2 days later", 56, "fa2"), 0.2)}
""")

# 11. So the test is just a tiny Wi-Fi TV for an Xbox.
stand = ('<rect x="-26" y="0" width="52" height="70" fill="#2a2a32"/><rect x="-90" y="64" width="180" height="16" rx="8" fill="url(#metal)"/>')
scene("tinytv", f"""
{waves(540, 540, "sa", 3, 80, 230, 2.4, 5, 0.5)}
{place(860, 860, 0.72, console())}
<g transform="translate(540 580)">{place(0, 0, 1.4, stand)}{bob(place(0, -40, 0.45, test_stick(game("tv", 12))), 5, 3)}</g>
{place(210, 880, 1.15, person())}
{appear(label(500, 230, "Tiny Wi-Fi TV", 70, "fa"), 0.6)}
""")