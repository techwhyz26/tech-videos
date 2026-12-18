"""Illustrations for the 'smart-tv-screenshots' video. Run:  python tools/art_smart_tv_screenshots.py

Objects (the smart TV, its picture, snapshots, the fingerprint code, router, server rack, film library,
games console, DVD player, sofa viewer, phone ad, gavel, remote and settings menu) are drawn once in their
own coordinates and placed with place(), so every scene can reuse them.
"""
from artlib import appear, badge, bob, fade, label, phone, pop, save, shadow, sine, waves

SLUG = "smart-tv-screenshots"
RED = "#ff4d4d"
GREEN = "#3ddc84"
GOLD = "#f5c451"
ORANGE = "#ff7a59"

EXTRA_DEFS = """<defs>
<linearGradient id="sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#2b1a5e"/><stop offset="0.55" stop-color="#e0604a"/><stop offset="1" stop-color="#ffc05a"/></linearGradient>
<linearGradient id="night" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#0d1430"/><stop offset="1" stop-color="#1e2c5c"/></linearGradient>
<linearGradient id="wood" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#8a5a36"/><stop offset="1" stop-color="#4a2c18"/></linearGradient>
<linearGradient id="fabric" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#5a6b8c"/><stop offset="1" stop-color="#2c3650"/></linearGradient>
<linearGradient id="bezel" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#3a3a44"/><stop offset="1" stop-color="#101014"/></linearGradient>
<radialGradient id="tvglow" cx="0.5" cy="0.5" r="0.5"><stop offset="0" stop-color="#ffb86b" stop-opacity="0.45"/><stop offset="1" stop-color="#ffb86b" stop-opacity="0"/></radialGradient>
<linearGradient id="skin" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#e8b48c"/><stop offset="1" stop-color="#b97d58"/></linearGradient>
</defs>"""


def place(x: float, y: float, s: float, inner: str) -> str:
    return f'<g transform="translate({x} {y}) scale({s})">{inner}</g>'


# ---------------------------------------------------------------------------------------------
# Screen pictures (drawn in a 620x360 screen, (0,0) = top-left)
def show(car: bool = True) -> str:
    """A film scene: sunset over mountains, a car driving along the road."""
    car_svg = ""
    if car:
        car_svg = ('<g><animateTransform attributeName="transform" type="translate" values="-140 0;700 0" dur="4s" repeatCount="indefinite"/>'
                   '<rect x="0" y="282" width="120" height="34" rx="12" fill="#e94b3c"/>'
                   '<path d="M22 284 q16 -30 40 -30 h22 q16 0 26 30 z" fill="#c73a2c"/>'
                   '<path d="M34 282 q10 -20 26 -20 h8 v20 z M76 282 v-20 h6 q12 0 18 20 z" fill="#9fd4ff"/>'
                   '<circle cx="28" cy="318" r="13" fill="#141418"/><circle cx="94" cy="318" r="13" fill="#141418"/>'
                   '<circle cx="28" cy="318" r="5" fill="#888"/><circle cx="94" cy="318" r="5" fill="#888"/>'
                   '<rect x="114" y="290" width="8" height="8" rx="3" fill="#fff4b0"/></g>')
    return f"""<rect width="620" height="360" fill="url(#sky)"/>
<circle cx="430" cy="190" r="58" fill="#fff1b8"><animate attributeName="cy" values="180;200;180" dur="6s" repeatCount="indefinite"/></circle>
<polygon points="0,260 110,150 200,230 300,120 420,250 520,170 620,240 620,360 0,360" fill="#3a2350"/>
<polygon points="0,290 140,210 260,280 380,200 500,270 620,230 620,360 0,360" fill="#24163a"/>
<rect x="0" y="312" width="620" height="48" fill="#141020"/>
<path d="M0 336 H620" stroke="#ffd36b" stroke-width="4" stroke-dasharray="30 26"><animate attributeName="stroke-dashoffset" from="0" to="-56" dur="0.5s" repeatCount="indefinite"/></path>
{car_svg}"""


def game() -> str:
    """A console game: a little hero hopping between platforms and coins."""
    coins = "".join(f'<circle cx="{x}" cy="{y}" r="13" fill="{GOLD}" stroke="#a87a1a" stroke-width="4">'
                    f'<animate attributeName="rx" values="13;3;13" dur="0.8s" repeatCount="indefinite"/></circle>'
                    for x, y in ((150, 150), (330, 110), (500, 170)))
    return f"""<rect width="620" height="360" fill="url(#night)"/>
{''.join(f'<circle cx="{x}" cy="{y}" r="2.5" fill="#fff" opacity="0.7"/>' for x, y in ((40, 40), (120, 80), (260, 30), (400, 60), (560, 40), (590, 120)))}
<rect x="0" y="300" width="620" height="60" fill="#3fae6a"/><rect x="0" y="318" width="620" height="42" fill="#7a4a28"/>
<rect x="90" y="200" width="130" height="26" rx="6" fill="#7a4a28" stroke="#3fae6a" stroke-width="6"/>
<rect x="280" y="160" width="110" height="26" rx="6" fill="#7a4a28" stroke="#3fae6a" stroke-width="6"/>
<rect x="450" y="220" width="120" height="26" rx="6" fill="#7a4a28" stroke="#3fae6a" stroke-width="6"/>
{coins}
<g><animateTransform attributeName="transform" type="translate" values="60 250;140 150;220 150;320 110;400 250;60 250" dur="3s" repeatCount="indefinite"/>
<rect x="-22" y="-44" width="44" height="50" rx="10" fill="{ORANGE}"/><rect x="-22" y="-52" width="44" height="14" rx="6" fill="#c0392b"/>
<circle cx="-8" cy="-24" r="5" fill="#fff"/><circle cx="8" cy="-24" r="5" fill="#fff"/>
<circle cx="-7" cy="-24" r="2.5" fill="#111"/><circle cx="9" cy="-24" r="2.5" fill="#111"/></g>"""


def scanline(dur: float = 0.5) -> str:
    """A bright line sweeping down the screen and a flash: a frame being captured."""
    return (f'<rect x="0" y="0" width="620" height="10" fill="#fff" opacity="0.85" filter="url(#glow)">'
            f'<animate attributeName="y" values="-10;360" dur="{dur}s" repeatCount="indefinite"/></rect>'
            f'<rect width="620" height="360" fill="#fff" opacity="0">'
            f'<animate attributeName="opacity" values="0;0.4;0;0" keyTimes="0;0.08;0.4;1" dur="{dur}s" repeatCount="indefinite"/></rect>')


def tv(content: str, cid: str, stand: bool = True, glow: bool = True) -> str:
    """A flat smart TV; (0,0) = centre of the screen. Screen 620x360, fits x -330..330, y -200..262."""
    halo = '<ellipse cx="0" cy="0" rx="560" ry="380" fill="url(#tvglow)"/>' if glow else ""
    st = ""
    if stand:
        st = (f'{shadow(0, 262, 260, 18)}'
              '<path d="M-200 196 L-240 256 h40 L-170 196 z M200 196 L240 256 h-40 L170 196 z" fill="url(#bezel)"/>')
    return f"""{halo}{st}
<rect x="-330" y="-200" width="660" height="400" rx="18" fill="url(#bezel)" stroke="#fff" stroke-opacity="0.25" stroke-width="4"/>
<clipPath id="{cid}"><rect x="-310" y="-180" width="620" height="360" rx="6"/></clipPath>
<g clip-path="url(#{cid})"><g transform="translate(-310 -180)">{content}</g></g>
<path d="M-300 -170 L-120 -170 L-300 30 z" fill="#fff" opacity="0.06"/>
<circle cx="300" cy="190" r="4" fill="{RED}"><animate attributeName="opacity" values="1;0.3;1" dur="1.4s" repeatCount="indefinite"/></circle>"""


def thumb(kind: str = "show") -> str:
    """A small captured frame (124x72) centred on (0,0) with a white border."""
    if kind == "game":
        pic = ('<rect x="-60" y="-34" width="120" height="68" fill="url(#night)"/>'
               '<rect x="-60" y="18" width="120" height="16" fill="#3fae6a"/>'
               f'<rect x="-20" y="-4" width="14" height="18" rx="3" fill="{ORANGE}"/><circle cx="20" cy="-12" r="5" fill="{GOLD}"/>')
    else:
        pic = ('<rect x="-60" y="-34" width="120" height="68" fill="url(#sky)"/>'
               '<circle cx="24" cy="2" r="12" fill="#fff1b8"/>'
               '<polygon points="-60,14 -30,-12 -6,8 20,-16 60,12 60,34 -60,34" fill="#3a2350"/>')
    return (f'<rect x="-66" y="-40" width="132" height="80" rx="6" fill="#fff"/>{pic}')


def flying_snaps(x0: float, y0: float, x1: float, y1: float, n: int = 4, every: float = 0.5,
                 kind: str = "show", scale: float = 1.0) -> str:
    """Snapshots leaving the screen one every `every` seconds, flying to (x1,y1) and fading."""
    dur = every * n
    out = []
    for i in range(n):
        b = i * every
        out.append(f'<g opacity="0"><animateMotion path="M{x0} {y0} L{x1} {y1}" begin="{b:.2f}s" dur="{dur}s" repeatCount="indefinite"/>'
                   f'<animate attributeName="opacity" values="0;1;1;0" keyTimes="0;0.08;0.75;1" begin="{b:.2f}s" dur="{dur}s" repeatCount="indefinite"/>'
                   f'<g transform="scale({scale}) rotate({(-8, 6, -4, 9)[i % 4]})">{thumb(kind)}</g></g>')
    return "".join(out)


def code_pill(text: str = "7F3A 9C1E", w: float = 330) -> str:
    """The fingerprint: a short code in a pill, centred on (0,0)."""
    return (f'<rect x="{-w / 2}" y="-44" width="{w}" height="88" rx="44" fill="#16140f" stroke="{GOLD}" stroke-width="6"/>'
            f'<text x="0" y="17" font-size="50" font-weight="700" font-family="monospace" text-anchor="middle" class="fa">{text}</text>')


def router() -> str:
    """Home Wi-Fi router; (0,0) = bottom centre, 260 wide, about 190 tall."""
    leds = "".join(f'<circle cx="{-80 + i * 40}" cy="-30" r="7" fill="{GREEN}">'
                   f'<animate attributeName="opacity" values="1;0.2;1" begin="{i * 0.17:.2f}s" dur="0.7s" repeatCount="indefinite"/></circle>'
                   for i in range(5))
    return f"""{shadow(0, 6, 150, 14)}
<rect x="-100" y="-190" width="14" height="140" rx="7" fill="url(#metal)" transform="rotate(-12 -93 -60)"/>
<rect x="86" y="-190" width="14" height="140" rx="7" fill="url(#metal)" transform="rotate(12 93 -60)"/>
<rect x="-130" y="-62" width="260" height="62" rx="16" fill="url(#steel)"/>
<rect x="-130" y="-62" width="260" height="14" rx="7" fill="#fff" opacity="0.5"/>
{leds}"""


def rack() -> str:
    """A server rack; (0,0) = bottom centre, 240 wide, 480 tall."""
    units = []
    for k in range(7):
        y = -460 + k * 64
        units.append(f'<rect x="-104" y="{y}" width="208" height="52" rx="6" fill="#1a1a20" stroke="#55555f" stroke-width="2"/>'
                     + "".join(f'<rect x="{-90 + j * 18}" y="{y + 18}" width="10" height="16" rx="2" fill="#2e2e36"/>' for j in range(6))
                     + "".join(f'<circle cx="{50 + j * 20}" cy="{y + 26}" r="6" fill="{(GREEN, GOLD, GREEN)[j]}">'
                               f'<animate attributeName="opacity" values="1;0.15;1" begin="{(k * 3 + j) % 7 * 0.11:.2f}s" dur="{0.5 + (k + j) % 3 * 0.2:.1f}s" repeatCount="indefinite"/></circle>'
                               for j in range(3)))
    return f"""{shadow(0, 8, 170, 18)}
<rect x="-120" y="-480" width="240" height="480" rx="14" fill="url(#metal)" stroke="#fff" stroke-opacity="0.25" stroke-width="4"/>
{''.join(units)}"""


def library_tile(kind: str) -> str:
    """One title in the library, 150x110 centred on (0,0)."""
    base = '<rect x="-75" y="-55" width="150" height="110" rx="12" fill="#22201a" stroke="#fff" stroke-opacity="0.25" stroke-width="3"/>'
    if kind == "film":
        holes = "".join(f'<rect x="{-62 + i * 26}" y="-48" width="14" height="10" rx="2" fill="#22201a"/>'
                        f'<rect x="{-62 + i * 26}" y="38" width="14" height="10" rx="2" fill="#22201a"/>' for i in range(5))
        inner = f'<rect x="-66" y="-52" width="132" height="104" rx="6" fill="#d8d2c2"/>{holes}<rect x="-50" y="-28" width="100" height="56" rx="4" fill="#3a2350"/><circle cx="16" cy="-6" r="12" fill="#ffc05a"/>'
    elif kind == "game":
        inner = ('<path d="M-46 -14 q-16 0 -20 26 q-4 28 14 28 q12 0 22 -16 h60 q10 16 22 16 q18 0 14 -28 q-4 -26 -20 -26 z" fill="#3a3a44"/>'
                 f'<rect x="-40" y="0" width="22" height="7" rx="3" fill="#ddd"/><rect x="-33" y="-7" width="7" height="22" rx="3" fill="#ddd"/>'
                 f'<circle cx="30" cy="-1" r="6" fill="{ORANGE}"/><circle cx="42" cy="10" r="6" fill="{GOLD}"/>')
    else:
        inner = ('<rect x="-56" y="-40" width="112" height="70" rx="6" fill="url(#sky)"/>'
                 '<polygon points="-56,14 -20,-14 10,6 56,-10 56,30 -56,30" fill="#3a2350"/>'
                 '<rect x="-14" y="34" width="28" height="10" rx="3" fill="#55555f"/>')
    return base + inner


def console() -> str:
    """A games console lying flat with a gamepad; (0,0) = bottom centre, about 300 wide."""
    return f"""{shadow(0, 6, 170, 14)}
<rect x="-150" y="-70" width="300" height="70" rx="16" fill="url(#steel)"/>
<rect x="-150" y="-36" width="300" height="10" fill="#1a1a20"/>
<rect x="-120" y="-34" width="120" height="6" rx="3" fill="#5fb8ff"><animate attributeName="opacity" values="1;0.4;1" dur="1.6s" repeatCount="indefinite"/></rect>
<circle cx="118" cy="-50" r="9" fill="#2a2a32"/>"""


def gamepad() -> str:
    """A gamepad centred on (0,0), about 220 wide."""
    return (f'<path d="M-70 -40 q-36 0 -44 46 q-8 50 26 50 q20 0 36 -28 h104 q16 28 36 28 q34 0 26 -50 q-8 -46 -44 -46 z" fill="url(#metal)" stroke="#fff" stroke-opacity="0.3" stroke-width="3"/>'
            '<rect x="-80" y="-6" width="40" height="12" rx="4" fill="#ddd"/><rect x="-66" y="-20" width="12" height="40" rx="4" fill="#ddd"/>'
            f'<circle cx="56" cy="-12" r="9" fill="{ORANGE}"/><circle cx="76" cy="6" r="9" fill="{GOLD}"/><circle cx="36" cy="6" r="9" fill="{GREEN}"/><circle cx="56" cy="24" r="9" fill="#5fb8ff"/>')


def dvd_player() -> str:
    """A slim DVD player with its disc tray out; (0,0) = bottom centre, 300 wide."""
    return f"""{shadow(0, 6, 170, 12)}
<rect x="-150" y="-50" width="300" height="50" rx="10" fill="url(#metal)" stroke="#fff" stroke-opacity="0.25" stroke-width="3"/>
<rect x="-110" y="-30" width="130" height="10" rx="5" fill="#0a0a0d"/>
<rect x="60" y="-34" width="70" height="20" rx="4" fill="#0a1a10"/>
<text x="95" y="-19" font-size="16" font-family="monospace" text-anchor="middle" fill="{GREEN}">PLAY</text>
<g transform="translate(-45 -70)"><ellipse rx="70" ry="18" fill="#cfd6e6"/><ellipse rx="70" ry="18" fill="none" stroke="#9fb4ff" stroke-width="3" opacity="0.6"/>
<ellipse rx="14" ry="4" fill="#55555f"/></g>"""


def cable(d: str, begin: float = 0) -> str:
    """An HDMI cable along path d with a signal running along it."""
    return (f'<path d="{d}" fill="none" stroke="#1a1a20" stroke-width="16" stroke-linecap="round"/>'
            f'<path d="{d}" fill="none" stroke="#3a3a44" stroke-width="8" stroke-linecap="round"/>'
            f'<path d="{d}" fill="none" class="sa" stroke-width="6" stroke-dasharray="14 40" stroke-linecap="round">'
            f'<animate attributeName="stroke-dashoffset" from="0" to="-54" begin="{begin}s" dur="0.5s" repeatCount="indefinite"/></path>')


def viewer() -> str:
    """A person on a sofa, seen from behind; (0,0) = floor centre under the sofa, about 520 wide."""
    return f"""{shadow(0, 4, 300, 22)}
<rect x="-250" y="-260" width="500" height="170" rx="60" fill="url(#fabric)"/>
<g><animateTransform attributeName="transform" type="rotate" values="0 -20 -230;-3 -20 -230;0 -20 -230" dur="4s" repeatCount="indefinite"/>
<path d="M-110 -190 q0 -90 90 -90 q90 0 90 90 z" fill="#2a3a5a"/>
<circle cx="-20" cy="-320" r="62" fill="#3a2a20"/>
<path d="M-82 -318 q0 -66 62 -66 q62 0 62 66 q-20 -30 -62 -34 q-42 4 -62 34 z" fill="#241811"/>
<ellipse cx="-84" cy="-318" rx="10" ry="18" fill="url(#skin)"/><ellipse cx="44" cy="-318" rx="10" ry="18" fill="url(#skin)"/></g>
<rect x="-280" y="-130" width="560" height="110" rx="40" fill="url(#fabric)"/>
<rect x="-300" y="-190" width="80" height="170" rx="36" fill="#3d4a68"/><rect x="220" y="-190" width="80" height="170" rx="36" fill="#3d4a68"/>
<rect x="-250" y="-20" width="20" height="20" fill="#2a2030"/><rect x="230" y="-20" width="20" height="20" fill="#2a2030"/>"""


def ad_screen(w: float = 196, h: float = 396) -> str:
    """A phone screen showing an ad that matches what was watched (a car), drawn in screen coordinates."""
    return f"""<rect x="16" y="70" width="{w - 32}" height="40" rx="8" fill="#2a2a32"/>
<rect x="16" y="130" width="{w - 32}" height="170" rx="14" fill="#fff"/>
<rect x="24" y="138" width="{w - 48}" height="100" rx="8" fill="url(#sky)"/>
<g transform="translate({w / 2 - 50} 170) scale(0.85)"><rect x="0" y="20" width="120" height="34" rx="12" fill="#e94b3c"/>
<path d="M22 22 q16 -30 40 -30 h22 q16 0 26 30 z" fill="#c73a2c"/><circle cx="28" cy="56" r="13" fill="#141418"/><circle cx="94" cy="56" r="13" fill="#141418"/></g>
<rect x="24" y="146" width="40" height="22" rx="5" fill="{GOLD}"/><text x="44" y="163" font-size="16" font-weight="700" text-anchor="middle" style="fill:#0a0a0a">AD</text>
<rect x="36" y="252" width="{w - 72}" height="34" rx="17" class="fa2"/><text x="{w / 2}" y="275" font-size="20" font-weight="700" text-anchor="middle" style="fill:#0a0a0a">BUY NOW</text>
<rect x="16" y="320" width="{w - 70}" height="14" rx="7" fill="#2a2a32"/><rect x="16" y="344" width="{w - 100}" height="14" rx="7" fill="#2a2a32"/>"""


def gavel(begin: float = 0.4) -> str:
    """A judge's gavel striking its block; (0,0) = block centre."""
    return f"""{shadow(0, 34, 140, 14)}
<rect x="-110" y="-10" width="220" height="44" rx="10" fill="url(#wood)"/>
<rect x="-110" y="-10" width="220" height="10" rx="5" fill="#a87048"/>
<g><animateTransform attributeName="transform" type="rotate" values="-38 150 -40;0 150 -40;-38 150 -40" keyTimes="0;0.25;1" begin="{begin}s" dur="1.4s" repeatCount="indefinite"/>
<rect x="-40" y="-60" width="210" height="22" rx="10" fill="url(#wood)" transform="rotate(0)"/>
<rect x="-100" y="-104" width="80" height="110" rx="14" fill="url(#wood)"/>
<rect x="-104" y="-90" width="88" height="14" rx="5" fill="#d8a050"/><rect x="-104" y="-28" width="88" height="14" rx="5" fill="#d8a050"/></g>"""


def courthouse() -> str:
    """A courthouse front; (0,0) = bottom centre, 460 wide, 400 tall."""
    cols = "".join(f'<rect x="{-170 + i * 70}" y="-260" width="40" height="220" fill="url(#steel)"/>'
                   f'<rect x="{-176 + i * 70}" y="-270" width="52" height="16" fill="#d9d9e2"/>' for i in range(6))
    return f"""{shadow(0, 6, 260, 18)}
<polygon points="-230,-280 0,-400 230,-280" fill="url(#steel)" stroke="#9c9cab" stroke-width="4"/>
<rect x="-230" y="-290" width="460" height="24" fill="#d9d9e2"/>
{cols}
<rect x="-230" y="-40" width="460" height="20" fill="#d9d9e2"/><rect x="-250" y="-20" width="500" height="20" fill="#bdbdc8"/>
<circle cx="0" cy="-330" r="22" fill="{GOLD}"/>"""


def remote(press: float = 0.6) -> str:
    """A TV remote; (0,0) = centre, 150 wide, 460 tall. A button flashes when pressed."""
    btns = "".join(f'<circle cx="{-36 + (i % 3) * 36}" cy="{80 + (i // 3) * 40}" r="13" fill="#2e2e36"/>' for i in range(9))
    return f"""<rect x="-75" y="-230" width="150" height="460" rx="60" fill="url(#metal)" stroke="#fff" stroke-opacity="0.3" stroke-width="4"/>
<circle cx="-40" cy="-190" r="14" fill="{RED}"/>
<circle cx="0" cy="-90" r="52" fill="#2e2e36"/><circle cx="0" cy="-90" r="24" fill="#4a4a56">
<animate attributeName="fill" values="#4a4a56;{GOLD};#4a4a56" begin="{press}s" dur="0.5s" fill="freeze"/></circle>
<path d="M0 -132 l-9 12 h18 z M0 -48 l-9 -12 h18 z M-42 -90 l12 -9 v18 z M42 -90 l-12 -9 v18 z" fill="#ddd"/>
<rect x="-50" y="0" width="40" height="40" rx="10" fill="#2e2e36"/>
<path d="M-38 12 a10 10 0 1 0 16 0" fill="none" stroke="#ddd" stroke-width="4"/><line x1="-30" y1="6" x2="-30" y2="20" stroke="#ddd" stroke-width="4"/>
<rect x="10" y="0" width="40" height="40" rx="10" fill="#2e2e36"/>
{btns}"""


def toggle_row(y: float, text: str, off_at: float | None, w: float = 560, brand: str = "") -> str:
    """A settings row with a switch; it slides from ON to OFF at `off_at` seconds."""
    knob = '<circle cx="0" cy="0" r="22" fill="#fff"/>'
    if off_at is None:
        sw = (f'<rect x="{w - 120}" y="{y - 30}" width="100" height="60" rx="30" fill="#55555f"/>'
              f'<g transform="translate({w - 90} {y})">{knob}</g>')
    else:
        sw = (f'<rect x="{w - 120}" y="{y - 30}" width="100" height="60" rx="30" fill="{GREEN}">'
              f'<animate attributeName="fill" from="{GREEN}" to="#55555f" begin="{off_at}s" dur="0.3s" fill="freeze"/></rect>'
              f'<g transform="translate({w - 50} {y})"><animateTransform attributeName="transform" type="translate" '
              f'from="{w - 50} {y}" to="{w - 90} {y}" begin="{off_at}s" dur="0.3s" fill="freeze"/>{knob}</g>')
    if brand:
        words = (f'<text x="28" y="{y - 12}" font-size="28" font-weight="700" class="fa2">{brand}</text>'
                 f'<text x="28" y="{y + 30}" font-size="34" class="fw">{text}</text>')
    else:
        words = f'<text x="28" y="{y + 14}" font-size="36" class="fw">{text}</text>'
    return (f'<rect x="0" y="{y - 46}" width="{w}" height="92" rx="16" fill="#fff" fill-opacity="0.06"/>{words}{sw}')


def scene(name: str, body: str) -> None:
    save(SLUG, name, EXTRA_DEFS + body)


CHECK = f'<circle r="40" fill="{GREEN}"/><path d="M-18 0 l12 14 l24 -28" fill="none" stroke="#fff" stroke-width="10" stroke-linecap="round" stroke-linejoin="round"/>'
CAMERA = (f'<rect x="-46" y="-30" width="92" height="64" rx="12" fill="#fff"/><rect x="-20" y="-42" width="40" height="16" rx="5" fill="#fff"/>'
          f'<circle cx="0" cy="2" r="22" fill="#16140f"/><circle cx="0" cy="2" r="12" class="fa"/>')
FLOOR = '<rect x="0" y="780" width="1000" height="220" fill="#000" opacity="0.25"/>'


def cabinet(x: float, y: float, w: float = 640) -> str:
    """A low wooden TV cabinet whose top is at (x, y), centred on x."""
    return (f'{shadow(x, y + 120, w * 0.55, 20)}'
            f'<rect x="{x - w / 2}" y="{y}" width="{w}" height="110" rx="12" fill="url(#wood)"/>'
            f'<rect x="{x - w / 2}" y="{y}" width="{w}" height="12" rx="6" fill="#a87048"/>'
            f'<line x1="{x}" y1="{y + 22}" x2="{x}" y2="{y + 100}" stroke="#3a2212" stroke-width="4"/>'
            f'<circle cx="{x - 24}" cy="{y + 60}" r="6" fill="#d8a050"/><circle cx="{x + 24}" cy="{y + 60}" r="6" fill="#d8a050"/>')


# 1. Hook: your smart TV can take a screenshot twice every second ------------------------------------
HOOK = f"""{FLOOR}
{cabinet(500, 760, 720)}
{place(500, 440, 1.2, tv(show() + scanline(0.5), "tvhook", stand=True))}
{flying_snaps(620, 440, 870, 250, 4, 0.5, "show", 1.1)}
{pop(150, 230, CAMERA, 0.2)}
<text x="500" y="140" font-size="120" text-anchor="middle" class="display fa">SMART TV</text>
{badge(500, 910, "EVERY 0.5 SECONDS", 0.6)}
"""
scene("hook", HOOK)

# 2. Samsung: every half second. LG: a new code every ten milliseconds -------------------------------
scene("rates", f"""{FLOOR}
{place(270, 400, 0.66, tv(show() + scanline(0.5), "tvsam"))}
{place(730, 400, 0.66, tv(show() + scanline(0.12), "tvlg"))}
{flying_snaps(270, 380, 270, 120, 3, 0.5, "show", 0.8)}
{flying_snaps(730, 380, 730, 120, 6, 0.15, "show", 0.8)}
<text x="270" y="660" font-size="64" text-anchor="middle" class="display fw">SAMSUNG</text>
<text x="730" y="660" font-size="64" text-anchor="middle" class="display fw">LG</text>
{pop(270, 780, '<rect x="-150" y="-56" width="300" height="112" rx="24" class="fa"/><text y="22" font-size="64" font-weight="700" text-anchor="middle" style="fill:#0a0a0a">500 ms</text>', 0.5)}
{pop(730, 780, '<rect x="-150" y="-56" width="300" height="112" rx="24" class="fa2"/><text y="22" font-size="64" font-weight="700" text-anchor="middle" style="fill:#0a0a0a">10 ms</text>', 1.4)}
""")

# 3. So who's looking at your screen? ---------------------------------------------------------------
scene("question", f"""
<ellipse cx="500" cy="300" rx="480" ry="300" fill="url(#tvglow)"/>
{place(500, 290, 0.8, tv(show(), "tvq", glow=False))}
{place(500, 930, 0.95, viewer())}
{pop(840, 150, '<circle r="90" class="fa"/><text y="56" font-size="170" font-weight="700" text-anchor="middle" style="fill:#0a0a0a">?</text>', 1.0)}
""")

# 4. Nobody. It's automatic content recognition, ACR ------------------------------------------------
chip_svg = (f'<rect x="-120" y="-120" width="240" height="240" rx="26" fill="#16140f" stroke="{GOLD}" stroke-width="8"/>'
            + "".join(f'<rect x="{-100 + i * 40}" y="-150" width="14" height="30" rx="4" class="fa"/>'
                      f'<rect x="{-100 + i * 40}" y="120" width="14" height="30" rx="4" class="fa"/>'
                      f'<rect x="-150" y="{-100 + i * 40}" width="30" height="14" rx="4" class="fa"/>'
                      f'<rect x="120" y="{-100 + i * 40}" width="30" height="14" rx="4" class="fa"/>' for i in range(6))
            + '<text y="30" font-size="96" text-anchor="middle" class="display fa">ACR</text>')
scene("acr", f"""
{place(330, 330, 0.85, tv(show() + scanline(0.5), "tvacr"))}
<path d="M560 470 C 640 560, 660 600, 700 640" class="nf sa" stroke-width="8" stroke-dasharray="12 14">
<animate attributeName="stroke-dashoffset" from="0" to="-52" dur="0.6s" repeatCount="indefinite"/></path>
{pop(750, 680, chip_svg, 0.5)}
{waves(750, 680, "sa", 3, 160, 210, 2.0, 5, 0.5)}
{appear(label(500, 940, "No person watching", 52, "fw"), 0.9)}
""")

# 5. It turns each frame and a slice of sound into a tiny code: a fingerprint ------------------------
scene("fingerprint", f"""<g transform="translate(0 110)">
<g transform="translate(70 150)">
  <rect x="-8" y="-8" width="356" height="216" rx="10" fill="#fff"/>
  <g transform="scale(0.55)">{show(car=False)}</g>
  {''.join(f'<circle cx="{30 + (i % 7) * 46}" cy="{24 + (i // 7) * 46}" r="7" class="fa2" opacity="0">'
            f'<animate attributeName="opacity" values="0;1" begin="{0.3 + i * 0.03:.2f}s" dur="0.2s" fill="freeze"/></circle>' for i in range(28))}
</g>
<g transform="translate(70 470)">
  <rect x="-8" y="-8" width="356" height="136" rx="16" fill="#16140f" stroke="#fff" stroke-opacity="0.3" stroke-width="3"/>
  <path d="{sine(10, 330, 60, 40, 46)}" class="nf sa2" stroke-width="7"><animateTransform attributeName="transform" type="translate" values="0 0;-46 0" dur="0.5s" repeatCount="indefinite"/></path>
</g>
<path d="M440 250 L560 400 M440 530 L560 420" class="nf sw" stroke-width="10" stroke-linecap="round" opacity="0.6"/>
<polygon points="560,370 620,410 560,450" class="fw" opacity="0.8"/>
{pop(800, 410, code_pill("7F3A 9C1E", 340), 1.2)}
{appear(label(800, 520, "Fingerprint", 56, "fa"), 1.4)}
{appear(label(250, 720, "Picture + sound", 44, "fw"), 0.4)}
</g>""")

# 6. LG sends the codes out every fifteen seconds, Samsung once a minute -----------------------------
def code_packets(x0, y0, x1, y1, n=4, dur=1.6, begin=0.0, cls="fa"):
    out = []
    for i in range(n):
        b = begin + i * dur / n
        out.append(f'<g opacity="0"><animateMotion path="M{x0} {y0} L{x1} {y1}" begin="{b:.2f}s" dur="{dur}s" repeatCount="indefinite"/>'
                   f'<animate attributeName="opacity" values="0;1;1;0" keyTimes="0;0.1;0.85;1" begin="{b:.2f}s" dur="{dur}s" repeatCount="indefinite"/>'
                   f'<rect x="-46" y="-20" width="92" height="40" rx="20" fill="#16140f" class="{"s" + cls[1:]}" stroke-width="4"/>'
                   f'<text y="10" font-size="24" font-family="monospace" font-weight="700" text-anchor="middle" class="{cls}">7F3A</text></g>')
    return "".join(out)


scene("upload", f"""{FLOOR}
{place(220, 470, 0.55, tv(show(), "tvup"))}
{place(500, 790, 0.9, router())}
{place(830, 820, 0.8, rack())}
{waves(500, 660, "sa", 3, 30, 160, 1.8, 5)}
{code_packets(300, 560, 470, 700, 3, 1.4)}
{code_packets(540, 640, 790, 460, 3, 1.4, 0.7, "fa2")}
{badge(500, 140, "EVERY 15 SEC TO 1 MIN", 0.5)}
""")

# 7. Servers match them against a library of films, shows and games ---------------------------------
tiles = []
kinds = ["show", "film", "game", "film", "show", "game", "game", "show", "film"]
for i, k in enumerate(kinds):
    x, y = 470 + (i % 3) * 170, 240 + (i // 3) * 130
    hit = (i == 4)
    ring = ""
    if hit:
        ring = (f'<rect x="-82" y="-62" width="164" height="124" rx="16" fill="none" stroke="{GREEN}" stroke-width="8" opacity="0">'
                f'{fade(1.6, 0.2)}</rect>')
    tiles.append(f'<g transform="translate({x} {y})">{library_tile(k)}{ring}</g>')
scene("match", f"""
{place(200, 760, 0.95, rack())}
<rect x="380" y="160" width="600" height="420" rx="24" fill="#fff" fill-opacity="0.05" stroke="#fff" stroke-opacity="0.2" stroke-width="3"/>
{''.join(tiles)}
<g opacity="0">{fade(0.3, 0.2)}<g><animateMotion path="M200 260 C 400 120, 560 380, 640 370" begin="0.3s" dur="1.3s" fill="freeze"/>
{place(0, 0, 0.6, code_pill("7F3A 9C1E", 330))}</g></g>
{pop(780, 330, CHECK, 1.8)}
{appear(label(680, 660, "Films, shows, games", 50, "fw"), 0.6)}
""")

# 8. Re-hook: not just apps. It fingerprints HDMI too: console games, even DVDs ---------------------
scene("hdmi", f"""{FLOOR}
{place(500, 330, 0.95, tv(game() + scanline(0.5), "tvhdmi"))}
{cabinet(500, 700, 860)}
{place(300, 700, 0.85, console())}
{place(720, 700, 0.8, dvd_player())}
{cable("M300 640 C 300 560, 380 560, 420 520", 0.0)}
{cable("M700 650 C 700 580, 620 570, 580 520", 0.25)}
{bob(place(250, 880, 0.75, gamepad()), 6, 2.4)}
{flying_snaps(560, 330, 860, 150, 4, 0.5, "game", 0.9)}
{badge(640, 900, "HDMI TOO", 0.5)}
""")

# 9. The payoff is ads, or selling what you watched to advertisers ---------------------------------
coins = "".join(pop(x, y, f'<circle r="44" class="fa"/><circle r="34" fill="none" stroke="#a87a1a" stroke-width="4"/>'
                          f'<text y="20" font-size="56" font-weight="700" text-anchor="middle" style="fill:#5a3d08">$</text>', b)
                for x, y, b in ((820, 220, 1.2), (900, 330, 1.45), (790, 400, 1.7)))
scene("ads", f"""
{place(260, 330, 0.62, tv(show(), "tvads"))}
<path d="M450 400 C 520 460, 520 540, 560 560" class="nf sa" stroke-width="8" stroke-dasharray="12 14">
<animate attributeName="stroke-dashoffset" from="0" to="-52" dur="0.6s" repeatCount="indefinite"/></path>
{bob(phone(560, 380, 220, 420, ad_screen()), 8, 3)}
{coins}
{appear(label(260, 610, "You watched", 46, "fw"), 0.2)}
{appear(label(670, 860, "You get the ad", 46, "fa"), 0.9)}
""")

# 10. In 2017, Vizio paid $2.2 million for tracking 11 million TVs ----------------------------------
mini = []
for r in range(4):
    for c in range(6):
        b = 0.1 + (r * 6 + c) * 0.05
        mini.append(f'<g opacity="0" transform="translate({125 + c * 150} {230 + r * 120})">{fade(b, 0.15)}'
                    f'<rect x="-62" y="-40" width="124" height="76" rx="6" fill="url(#bezel)" stroke="#fff" stroke-opacity="0.25" stroke-width="2"/>'
                    f'<rect x="-56" y="-34" width="112" height="64" rx="3" fill="url(#sky)"/>'
                    f'<polygon points="-56,14 -24,-8 0,10 30,-12 56,8 56,30 -56,30" fill="#3a2350"/>'
                    f'<rect x="-14" y="38" width="28" height="8" rx="3" fill="#2a2a32"/>'
                    f'<circle cx="48" cy="-26" r="5" fill="{RED}"><animate attributeName="opacity" values="1;0.2;1" begin="{(r + c) % 4 * 0.2:.1f}s" dur="0.8s" repeatCount="indefinite"/></circle></g>')
scene("vizio", f"""
{''.join(mini)}
<text x="500" y="130" font-size="80" text-anchor="middle" class="display fw">VIZIO, 2017</text>
{appear(label(500, 760, "11 million TVs tracked", 52, "fw"), 1.0)}
{badge(500, 880, "$2.2 MILLION", 1.6, "fa2")}
""")

# 11. Last December, Texas sued Samsung, Sony, LG, Hisense and TCL ----------------------------------
row = "".join(f'<g opacity="0" transform="translate({120 + i * 190} 700)">{fade(1.0 + i * 0.25, 0.2)}'
              f'<rect x="-80" y="-50" width="160" height="96" rx="8" fill="url(#bezel)" stroke="#fff" stroke-opacity="0.25" stroke-width="3"/>'
              f'<rect x="-72" y="-42" width="144" height="80" rx="4" fill="url(#sky)"/>'
              f'<rect x="-18" y="46" width="36" height="12" rx="3" fill="#2a2a32"/>'
              f'<text y="96" font-size="34" text-anchor="middle" class="fw">{name}</text></g>'
              for i, name in enumerate(["Samsung", "Sony", "LG", "Hisense", "TCL"]))
scene("texas", f"""
{place(330, 500, 0.75, courthouse())}
{place(760, 430, 1.05, gavel(0.4))}
<text x="500" y="130" font-size="80" text-anchor="middle" class="display fa">TEXAS SUES</text>
{row}
""")

# 12. Samsung and LG have since agreed to ask Texans first -----------------------------------------
consent = f"""<rect width="620" height="360" fill="url(#night)"/>
<rect x="60" y="50" width="500" height="260" rx="22" fill="#f4f4f8"/>
<text x="310" y="130" font-size="40" font-weight="700" text-anchor="middle" style="fill:#16161c">Share viewing data?</text>
<rect x="110" y="200" width="170" height="74" rx="16" fill="#cfcfda"/><text x="195" y="250" font-size="36" font-weight="700" text-anchor="middle" style="fill:#16161c">Yes</text>
<rect x="340" y="200" width="170" height="74" rx="16" fill="#cfcfda"><animate attributeName="fill" from="#cfcfda" to="{GOLD}" begin="1.6s" dur="0.2s" fill="freeze"/></rect>
<text x="425" y="250" font-size="36" font-weight="700" text-anchor="middle" style="fill:#16161c">No</text>"""
scene("consent", f"""{FLOOR}
{place(500, 400, 1.15, tv(consent, "tvconsent"))}
{bob(place(860, 800, 0.55, remote(1.4)), 8, 2.6)}
{appear(label(400, 820, "Asked first", 60, "fa"), 0.8)}
""")

# 13. So the off switch is in your settings: Viewing Information Services / Live Plus ---------------
menu = f"""<rect x="-20" y="-20" width="600" height="470" rx="28" fill="#16140f" stroke="#fff" stroke-opacity="0.25" stroke-width="4"/>
<text x="20" y="40" font-size="40" font-weight="700" class="fa">Settings &gt; Privacy</text>
{toggle_row(140, "Viewing Info Services", 1.0, brand="SAMSUNG")}
{toggle_row(260, "Live Plus", 2.6, brand="LG")}
{toggle_row(380, "Interest-based ads", None)}"""
scene("switch", f"""
{place(110, 250, 1.0, menu)}
{bob(place(840, 810, 0.55, remote(0.9)), 8, 2.6)}
<text x="500" y="150" font-size="84" text-anchor="middle" class="display fw">THE OFF SWITCH</text>
""")

print("done")
