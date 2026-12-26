"""Illustrations for the 'monarch-butterfly-solar-tag' video. Run:  python tools/art_monarch_butterfly_solar_tag.py

The monarch (seen from above, (0,0) = thorax, wings about 680 wide), its solar radio tag and the phone are
drawn once and reused at different sizes with place().
"""
import random

from artlib import appear, badge, bob, draw, fade, label, phone, pop, save, shadow, waves

SLUG = "monarch-butterfly-solar-tag"
INK = "#15100e"
GREEN = "#3ddc84"
RED = "#ff4d4d"

EXTRA_DEFS = """<defs>
<radialGradient id="wing" gradientUnits="userSpaceOnUse" cx="20" cy="-10" r="360"><stop offset="0" stop-color="#ffb340"/><stop offset="0.55" stop-color="#ff8a1c"/><stop offset="1" stop-color="#e2590c"/></radialGradient>
<linearGradient id="cell" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#4f8dff"/><stop offset="0.5" stop-color="#1d3fa8"/><stop offset="1" stop-color="#0c1d5c"/></linearGradient>
<linearGradient id="gold" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#ffe9a8"/><stop offset="1" stop-color="#c08a2a"/></linearGradient>
<linearGradient id="rice" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fffdf4"/><stop offset="1" stop-color="#d3c8a6"/></linearGradient>
<linearGradient id="land" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#2f7d5d"/><stop offset="1" stop-color="#1c5644"/></linearGradient>
<linearGradient id="tube" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#ff9dbd"/><stop offset="0.35" stop-color="#ffd9e5"/><stop offset="1" stop-color="#d14f80"/></linearGradient>
<radialGradient id="sun"><stop offset="0" stop-color="#fff6c9"/><stop offset="0.6" stop-color="#ffd23f"/><stop offset="1" stop-color="#ff9f1c"/></radialGradient>
<radialGradient id="halo"><stop offset="0" stop-color="#ffd23f" stop-opacity="0.45"/><stop offset="1" stop-color="#ffd23f" stop-opacity="0"/></radialGradient>
</defs>"""


def place(x: float, y: float, s: float, inner: str, rot: float = 0) -> str:
    r = f" rotate({rot})" if rot else ""
    return f'<g transform="translate({x} {y}) scale({s}){r}">{inner}</g>'


def scene(name: str, body: str) -> None:
    save(SLUG, name, EXTRA_DEFS + body)


def bez(p0, p1, p2, p3, t):
    u = 1 - t
    return tuple(u ** 3 * a + 3 * u * u * t * b + 3 * u * t * t * c + t ** 3 * d for a, b, c, d in zip(p0, p1, p2, p3))


# --- the monarch ------------------------------------------------------------------------------
FORE = "M14 -44 C80 -190 220 -296 322 -272 C368 -256 336 -186 310 -130 C286 -76 262 -30 196 0 C130 14 60 10 14 -4 Z"
HIND = "M14 -10 C90 0 180 -8 236 26 C290 70 282 150 230 210 C190 252 130 246 94 196 C60 140 24 70 14 24 Z"
F_EDGE = [((322, -272), (368, -256), (336, -186), (310, -130)), ((310, -130), (286, -76), (262, -30), (196, 0))]
H_EDGE = [((236, 26), (290, 70), (282, 150), (230, 210)), ((230, 210), (190, 252), (130, 246), (94, 196))]


def _dots(edge, centre, inset, r) -> str:
    out = []
    for seg in edge:
        for k in range(6):
            x, y = bez(*seg, (k + 0.5) / 6)
            for d, rr in ((inset, r), (inset + 17, r * 0.75)):
                n = ((centre[0] - x) ** 2 + (centre[1] - y) ** 2) ** 0.5
                out.append(f'<circle cx="{x + (centre[0] - x) / n * d:.0f}" cy="{y + (centre[1] - y) / n * d:.0f}" r="{rr:.1f}" fill="#fff"/>')
    return "".join(out)


def _wing() -> str:
    fv = "".join(f'<path d="M20 -26 Q{x * 0.5 - 12:.0f} {y * 0.62 - 14:.0f} {x} {y}"/>'
                 for x, y in ((250, -262), (318, -214), (308, -140), (280, -82), (236, -28)))
    hv = "".join(f'<path d="M18 8 Q{x * 0.55:.0f} {y * 0.4:.0f} {x} {y}"/>'
                 for x, y in ((262, 70), (264, 134), (228, 198), (170, 232), (110, 206)))
    return f"""
<clipPath id="hw"><path d="{HIND}"/></clipPath><clipPath id="fw"><path d="{FORE}"/></clipPath>
<path d="{HIND}" fill="url(#wing)"/>
<g clip-path="url(#hw)"><g fill="none" stroke="{INK}" stroke-width="7">{hv}</g>
<path d="{HIND}" fill="none" stroke="{INK}" stroke-width="68"/><path d="M14 0 C90 10 180 -8 236 26 L150 20 L100 60 L14 30 Z" fill="url(#wing)" opacity="0.9"/>
<g fill="none" stroke="{INK}" stroke-width="7">{hv}</g>{_dots(H_EDGE, (150, 100), 11, 5.5)}</g>
<path d="{HIND}" fill="none" stroke="{INK}" stroke-width="6"/>
<path d="{FORE}" fill="url(#wing)"/>
<g clip-path="url(#fw)"><g fill="none" stroke="{INK}" stroke-width="8">{fv}</g>
<path d="{FORE}" fill="none" stroke="{INK}" stroke-width="46"/>
<path d="M196 -262 Q236 -196 316 -130 L400 -160 L380 -310 Z" fill="{INK}"/>
<g fill="#ffb14a"><ellipse cx="262" cy="-228" rx="17" ry="8" transform="rotate(28 262 -228)"/><ellipse cx="296" cy="-196" rx="16" ry="8" transform="rotate(50 296 -196)"/></g>
{_dots(F_EDGE, (170, -120), 11, 5.5)}</g>
<path d="{FORE}" fill="none" stroke="{INK}" stroke-width="6"/>"""


WING = _wing()


def tag(wave: bool = False) -> str:
    """The solar tag worn on the thorax, about 70 x 96, with its long antenna trailing down."""
    grid = "".join(f'<line x1="{-24 + k * 16}" y1="-48" x2="{-24 + k * 16}" y2="22" stroke="#cfe0ff" stroke-opacity="0.75" stroke-width="2"/>' for k in range(4))
    rows = "".join(f'<line x1="-32" y1="{-30 + k * 18}" x2="32" y2="{-30 + k * 18}" stroke="#cfe0ff" stroke-opacity="0.75" stroke-width="2"/>' for k in range(3))
    return f"""<path d="M0 44 C10 130 -14 210 8 316" fill="none" stroke="#f1f1f6" stroke-width="5" stroke-linecap="round"/>
<circle cx="8" cy="316" r="6" fill="#f1f1f6"/>
<rect x="-38" y="-56" width="76" height="106" rx="10" fill="#0f2a1f" stroke="url(#gold)" stroke-width="5"/>
<rect x="-32" y="-50" width="64" height="74" rx="4" fill="url(#cell)"/>{grid}{rows}
<path d="M-32 -20 L4 -50 H20 L-32 -4 Z" fill="#fff" opacity="0.4"><animate attributeName="opacity" values="0.15;0.7;0.15" dur="1.4s" repeatCount="indefinite"/></path>
<rect x="-14" y="29" width="28" height="15" rx="3" fill="#22252b" stroke="#8c8c9a" stroke-width="2"/>"""


def monarch(tagged: bool = True, flap: float = 1.1, depth: float = 0.8, begin: float = 0) -> str:
    beat = (f'<animateTransform attributeName="transform" type="scale" values="1 1;{depth} 1;1 1" calcMode="spline" '
            f'keySplines="0.4 0 0.6 1;0.4 0 0.6 1" keyTimes="0;0.5;1" begin="{begin}s" dur="{flap}s" repeatCount="indefinite"/>')
    segs = "".join(f'<path d="M{-14 + k * 1.2:.0f} {56 + k * 20} q{14 - k * 1.2:.0f} 9 {28 - k * 2.4:.0f} 0" fill="none" stroke="#5a4a3e" stroke-width="3"/>' for k in range(5))
    return f"""<g>{beat}{WING}</g><g transform="scale(-1 1)"><g>{beat}{WING}</g></g>
<path d="M-7 -78 C-20 -130 -52 -160 -78 -176 M7 -78 C20 -130 52 -160 78 -176" fill="none" stroke="{INK}" stroke-width="8" stroke-linecap="round"/>
<circle cx="-78" cy="-176" r="9" fill="{INK}"/><circle cx="78" cy="-176" r="9" fill="{INK}"/>
<ellipse cx="0" cy="90" rx="19" ry="86" fill="{INK}"/>{segs}
<ellipse cx="0" cy="-16" rx="30" ry="46" fill="#241b17"/>
<circle cx="0" cy="-70" r="21" fill="{INK}"/><circle cx="-15" cy="-76" r="7" fill="#4a3a30"/><circle cx="15" cy="-76" r="7" fill="#4a3a30"/>
<circle cx="-7" cy="-58" r="3" fill="#fff"/><circle cx="7" cy="-58" r="3" fill="#fff"/>
{tag() if tagged else ""}"""


def fixed_badge(cx: float, cy: float, text: str, size: int = 62, cls: str = "fa2") -> str:
    """Badge that is there from frame one."""
    w = len(text) * size * 0.56 + 70
    return (f'<rect x="{cx - w / 2:.0f}" y="{cy - size * 0.8:.0f}" width="{w:.0f}" height="{size * 1.6:.0f}" rx="22" class="{cls}"/>'
            f'<text x="{cx}" y="{cy + size * 0.36:.0f}" font-size="{size}" text-anchor="middle" class="display" style="fill:#0a0a0a">{text}</text>')


def sun(r: float = 100) -> str:
    rays = "".join(f'<rect x="-7" y="{-r * 1.62:.0f}" width="14" height="{r * 0.38:.0f}" rx="7" fill="#ffd23f" transform="rotate({k * 30})"/>' for k in range(12))
    return (f'<circle r="{r * 3}" fill="url(#halo)"/><g><animateTransform attributeName="transform" type="rotate" from="0" to="30" dur="2.4s" '
            f'repeatCount="indefinite"/>{rays}</g><circle r="{r}" fill="url(#sun)"/>')


def bluetooth(r: float = 60) -> str:
    k = r / 60
    return (f'<rect x="{-42 * k}" y="{-60 * k}" width="{84 * k}" height="{120 * k}" rx="{42 * k}" fill="#1769ff"/>'
            f'<path d="M{-20 * k} {-18 * k} L{20 * k} {18 * k} L0 {38 * k} V{-38 * k} L{20 * k} {-18 * k} L{-20 * k} {18 * k}" '
            f'fill="none" stroke="#fff" stroke-width="{8 * k}" stroke-linejoin="round" stroke-linecap="round"/>')


def trail_screen(w: float, h: float) -> str:
    """Tracking map on a phone: roads, a dotted path that grows, a butterfly pin."""
    pts = [(0.74, 0.2), (0.62, 0.32), (0.66, 0.44), (0.5, 0.55), (0.42, 0.68), (0.28, 0.8)]
    dots = "".join(f'<circle cx="{x * w:.0f}" cy="{y * h:.0f}" r="{w * 0.035:.0f}" class="fa2" opacity="0">{fade(0.3 + k * 0.22, 0.15)}</circle>'
                   for k, (x, y) in enumerate(pts))
    return (f'<rect x="6" y="{h * 0.11:.0f}" width="{w - 12}" height="{h * 0.83:.0f}" rx="{w * 0.05:.0f}" fill="#123a35"/>'
            f'<path d="M6 {h * 0.4:.0f} L{w - 6} {h * 0.3:.0f} M{w * 0.3:.0f} {h * 0.11:.0f} L{w * 0.45:.0f} {h * 0.94:.0f} M6 {h * 0.75:.0f} L{w - 6} {h * 0.6:.0f}" '
            f'stroke="#2f6b61" stroke-width="{w * 0.035:.0f}"/>{dots}')


# 1 + last. The monarch with a solar panel on its back ------------------------------------------------
def hero(with_phone: bool) -> str:
    ph = ""
    if with_phone:
        ph = (f'<g transform="translate(0 700)"><animateTransform attributeName="transform" type="translate" values="0 700;0 0" calcMode="spline" '
              f'keySplines="0.2 0.8 0.2 1" keyTimes="0;1" begin="2.2s" dur="0.5s" fill="freeze"/>'
              f'<g transform="translate(745 420) rotate(8)">{phone(0, 0, 235, 430, trail_screen(211, 406))}</g></g>')
    # The words vanish at 15 s (long after the scene is over) so the cover can show the drawing without them.
    hide = '<set attributeName="visibility" to="hidden" begin="15s"/>'
    return f"""<circle cx="500" cy="520" r="470" fill="url(#halo)" opacity="0.6"/>
{waves(500, 520, "sa", 3, 120, 480, 2.4, 6, 0.6)}
{place(500, 540, 1.36, monarch())}
<g>{hide}<text x="500" y="70" font-size="108" text-anchor="middle" class="display fw">MONARCH BUTTERFLY</text>
{fixed_badge(500, 975, "WEARS A SOLAR PANEL")}</g>{ph}"""


scene("hook", hero(True))
scene("loop", hero(False))

# 2. An AirTag weighs eleven grams, the butterfly about half a gram -----------------------------------
AIRTAG = """<ellipse cx="0" cy="8" rx="120" ry="120" fill="#7f7f8c"/><circle r="118" fill="url(#paper)"/>
<circle r="88" fill="url(#steel)" stroke="#a6a6b4" stroke-width="3"/><path d="M-60 -38 A72 72 0 0 1 6 -70" fill="none" stroke="#fff" stroke-width="12" stroke-linecap="round" opacity="0.9"/>
<text y="16" font-size="44" text-anchor="middle" style="fill:#55555f">AirTag</text>"""
TILT = ('<animateTransform attributeName="transform" type="rotate" values="0;-15;-11;-13" keyTimes="0;0.6;0.8;1" begin="0.35s" dur="0.7s" fill="freeze"/>')
LEVEL = TILT.replace("0;-15;-11;-13", "0;15;11;13")


def pan(x: float, inner: str) -> str:
    return f"""<g transform="translate({x} 0)"><g>{LEVEL}<path d="M0 0 L-125 270 M0 0 L125 270" stroke="#c9c9d6" stroke-width="6"/>
<path d="M-150 270 H150 Q130 330 0 334 Q-130 330 -150 270 Z" fill="url(#steel)"/>{inner}</g></g>"""


scene("weight", f"""{shadow(500, 905, 260, 26)}
<rect x="484" y="270" width="32" height="600" rx="12" fill="url(#steel)"/><path d="M340 900 Q360 850 500 846 Q640 850 660 900 Z" fill="url(#metal)" stroke="#fff" stroke-opacity="0.3" stroke-width="4"/>
<g transform="translate(500 270)"><g>{TILT}<rect x="-310" y="-13" width="620" height="26" rx="13" fill="url(#steel)"/>
{pan(-290, f'<g transform="translate(0 152)">{AIRTAG}</g>')}{pan(290, place(0, 175, 0.5, monarch(False)))}</g><circle r="30" fill="url(#gold)"/></g>
{appear(label(225, 110, "11 grams", 74, "display fa2"), 0.5)}{appear(label(760, 860, "½ gram", 74, "display fa"), 1.5)}
""")


# 3. So you throw away the battery ---------------------------------------------------------------------
def big_tag() -> str:
    """The tag large, without antenna: circuit board 300 x 420 around (0,0)."""
    grid = "".join(f'<line x1="{-125 + k * 50}" y1="-190" x2="{-125 + k * 50}" y2="70" stroke="#cfe0ff" stroke-opacity="0.6" stroke-width="3"/>' for k in range(1, 5))
    rows = "".join(f'<line x1="-125" y1="{-190 + k * 65}" x2="125" y2="{-190 + k * 65}" stroke="#cfe0ff" stroke-opacity="0.6" stroke-width="3"/>' for k in range(1, 4))
    pins = "".join(f'<rect x="{-44 + k * 18}" y="94" width="8" height="92" fill="#d9b45a"/>' for k in range(6))
    return f"""<rect x="-150" y="-214" width="300" height="428" rx="26" fill="#12382a" stroke="url(#gold)" stroke-width="8"/>
<path d="M-120 100 H-70 M-120 140 H-90 V180 M120 110 H70 M120 160 H70" stroke="#d9b45a" stroke-width="6" fill="none"/>
<rect x="-125" y="-190" width="250" height="260" rx="8" fill="url(#cell)"/>{grid}{rows}
<path d="M-125 -60 L20 -190 H80 L-125 0 Z" fill="#fff" opacity="0.3"><animate attributeName="opacity" values="0.1;0.5;0.1" dur="1.6s" repeatCount="indefinite"/></path>
{pins}<rect x="-56" y="102" width="112" height="76" rx="8" fill="#22252b" stroke="#8c8c9a" stroke-width="3"/><text y="152" font-size="32" text-anchor="middle">radio</text>"""


BATTERY = """<circle cx="6" cy="10" r="140" fill="#6e6e7c"/><circle r="140" fill="url(#steel)"/><circle r="112" fill="none" stroke="#8e8e9e" stroke-width="5"/>
<path d="M-90 -58 A106 106 0 0 1 -10 -106" fill="none" stroke="#fff" stroke-width="12" stroke-linecap="round"/>
<text y="-22" font-size="80" font-weight="700" text-anchor="middle" style="fill:#33333d">+</text><text y="46" font-size="48" font-weight="700" text-anchor="middle" style="fill:#33333d">BATTERY</text>"""
scene("battery", f"""{shadow(300, 800, 200, 26)}{shadow(760, 925, 180, 26)}
{place(300, 520, 1.15, big_tag())}
<path d="M600 610 H920 L888 900 Q886 916 868 916 H652 Q634 916 632 900 Z" fill="#0b0b10"/>
<g transform="translate(300 600)"><animateTransform attributeName="transform" type="translate" values="300 600;520 190;740 330;760 760" keyTimes="0;0.4;0.65;1" begin="1.3s" dur="0.8s" fill="freeze"/>
<g><animateTransform attributeName="transform" type="rotate" from="0" to="340" begin="1.3s" dur="0.8s" fill="freeze"/>{BATTERY}</g></g>
<path d="M600 610 H920 L888 900 Q886 916 868 916 H652 Q634 916 632 900 Z" fill="url(#metal)" stroke="#fff" stroke-opacity="0.35" stroke-width="4"/>
<path d="M680 660 L692 870 M760 660 V870 M840 660 L828 870" stroke="#77778a" stroke-width="10" stroke-linecap="round"/><rect x="580" y="590" width="360" height="36" rx="16" fill="url(#steel)"/>
{appear(label(500, 90, "NO BATTERY", 100, "display fa2"), 1.5)}
""")

# 4. What is left: solar cell, radio, antenna, lighter than a grain of rice -----------------------------
scene("rice", f"""{shadow(330, 880, 260, 24)}{shadow(780, 800, 130, 22)}
<path d="M330 560 C350 690 270 760 330 900" fill="none" stroke="#e9e9f0" stroke-width="11" stroke-linecap="round" pathLength="1" stroke-dasharray="1" stroke-dashoffset="1"><animate attributeName="stroke-dashoffset" from="1" to="0" begin="1.1s" dur="0.6s" fill="freeze"/></path>
{bob(place(330, 360, 1.0, big_tag()), 8, 3)}
{bob(place(780, 560, 1, '<ellipse rx="92" ry="225" fill="url(#rice)" transform="rotate(12)"/><path d="M-20 -165 Q-62 -40 -48 90" fill="none" stroke="#fff" stroke-width="16" stroke-linecap="round" opacity="0.9"/><path d="M52 -180 q26 14 22 44" fill="none" stroke="#b8a878" stroke-width="7"/>'), 8, 3.4, 0.6)}
{appear(label(330, 90, "Solar cell", 58, "fa"), 0.2)}{appear(label(480, 800, "Antenna", 58, "fa"), 1.2)}
{appear(label(780, 260, "Rice grain", 58, "fa2"), 2.0)}
""")

# 5. Stuck on with eyelash glue: close-up of the thorax ------------------------------------------------
scene("glue", f"""
<defs><clipPath id="lens"><circle cx="440" cy="560" r="400"/></clipPath></defs>
<circle cx="440" cy="560" r="400" fill="#0c2a3d"/>
<g clip-path="url(#lens)">{place(440, 600, 2.5, monarch(False, 2.6, 0.95))}
<g transform="translate(440 560)"><ellipse rx="0" ry="0" fill="#fff" opacity="0.92"><animate attributeName="rx" from="0" to="62" begin="0.15s" dur="0.35s" fill="freeze"/><animate attributeName="ry" from="0" to="50" begin="0.15s" dur="0.35s" fill="freeze"/></ellipse></g>
<g transform="translate(0 -900)"><animateTransform attributeName="transform" type="translate" values="0 -900;0 14;0 0" keyTimes="0;0.8;1" begin="0.65s" dur="0.4s" fill="freeze"/>{place(440, 560, 2.3, tag())}</g></g>
<circle cx="440" cy="560" r="400" fill="none" stroke="url(#steel)" stroke-width="18"/>
<g><animateTransform attributeName="transform" type="translate" values="0 0;130 -40" begin="0.55s" dur="0.3s" fill="freeze"/>
<g transform="translate(470 520) rotate(38)"><path d="M-10 -10 L-20 -90 H20 L10 -10 Z" fill="#fff"/><rect x="-34" y="-130" width="68" height="44" rx="8" fill="#b83a68"/>
<path d="M-52 -130 H52 L72 -420 H-72 Z" fill="url(#tube)"/><rect x="-80" y="-452" width="160" height="38" rx="8" fill="#b83a68"/>
<text transform="translate(-4 -275) rotate(90)" font-size="50" font-weight="700" text-anchor="middle" style="fill:#7d1b42">LASH GLUE</text></g></g>
""")


# 6. In sunlight it calls once a second, in the dark it goes silent --------------------------------------
STARS = "".join(f'<circle cx="{x}" cy="{y}" r="4" fill="#fff"><animate attributeName="opacity" values="0.2;1;0.2" begin="{(x % 7) * 0.2:.1f}s" dur="1.8s" repeatCount="indefinite"/></circle>'
                for x, y in ((560, 90), (640, 220), (900, 80), (960, 260), (590, 330), (930, 400), (700, 60)))
scene("daynight", f"""<defs><clipPath id="dl"><rect x="0" y="0" width="490" height="940" rx="36"/></clipPath><clipPath id="dr"><rect x="510" y="0" width="490" height="940" rx="36"/></clipPath>
<linearGradient id="day" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#2f9fe8"/><stop offset="1" stop-color="#a5dcff"/></linearGradient><linearGradient id="night" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#050a1c"/><stop offset="1" stop-color="#15234d"/></linearGradient></defs>
<g clip-path="url(#dl)"><rect width="490" height="940" fill="url(#day)"/>{place(110, 130, 0.8, sun(90))}
<path d="M160 200 L215 460 M200 180 L262 455" stroke="#fff3b0" stroke-width="16" stroke-linecap="round" stroke-dasharray="26 34" opacity="0.85"><animate attributeName="stroke-dashoffset" from="60" to="0" dur="0.5s" repeatCount="indefinite"/></path>
{waves(245, 520, "sw", 2, 40, 260, 2.0, 9)}{place(245, 530, 0.62, monarch())}</g>
<g clip-path="url(#dr)"><rect x="510" width="490" height="940" fill="url(#night)"/>{STARS}<path d="M850 90 A80 80 0 1 0 920 220 A66 66 0 1 1 850 90 Z" fill="#f3ecd0"/>
{place(755, 530, 0.62, monarch(True, 4, 0.93))}<ellipse cx="755" cy="530" rx="245" ry="240" fill="#081030" opacity="0.5"/></g>
{label(245, 860, "BEEP", 92, "display fw").replace('</text>', '<animate attributeName="opacity" values="1;1;0.15;1" keyTimes="0;0.4;0.7;1" dur="1s" repeatCount="indefinite"/></text>')}
{appear(label(755, 860, "SILENT", 92, "display fw"), 1.9)}
""")

# 7. It speaks on the frequency your Bluetooth uses -----------------------------------------------------
wave_path = "M" + " L".join(f"{300 + k * 5} {470 + 58 * __import__('math').sin(k / 14 * 6.2832):.1f}" for k in range(-28, 110))
scene("bluetooth", f"""<defs><clipPath id="wv"><rect x="330" y="360" width="350" height="230"/></clipPath></defs>
{waves(205, 470, "sa", 3, 60, 330, 1.8, 6, 0.6)}
<g clip-path="url(#wv)"><path d="{wave_path}" class="nf sa2" stroke-width="13" stroke-linecap="round"><animateTransform attributeName="transform" type="translate" from="0 0" to="70 0" dur="0.45s" repeatCount="indefinite"/></path></g>
{place(205, 490, 0.62, monarch(), 0)}
{shadow(815, 865, 170, 22)}
{phone(655, 170, 325, 680, f'<g transform="translate(150 300)">{waves(0, 0, "sa", 3, 80, 145, 1.5, 5)}{bluetooth(100)}</g>' + label(150, 560, "Your phone", 44))}
{appear(label(330, 110, "2.4 GHz", 110, "display fa2"), 0.8)}
""")


# 8. Any phone with a free app, within about a hundred yards ---------------------------------------------
def person(cloth: str, skin: str, hair: str, t: float) -> str:
    """Stylised person seen from the side, holding up a phone; (0,0) = feet, 430 tall, facing left."""
    return f"""{shadow(0, 4, 90, 14)}<path d="M-26 -170 L-34 0 H-4 L2 -120 L14 0 H44 L30 -170 Z" fill="#26344d"/>
<path d="M-44 -310 Q0 -340 44 -310 L38 -160 H-36 Z" fill="{cloth}"/><rect x="-13" y="-350" width="26" height="36" fill="{skin}"/>
<circle cx="0" cy="-378" r="42" fill="{skin}"/><path d="M-36 -396 Q-20 -432 12 -424 Q50 -414 42 -360 Q26 -372 22 -396 Z" fill="{hair}"/>
<path d="M22 -296 L-34 -236 L-88 -292" fill="none" stroke="{cloth}" stroke-width="30" stroke-linecap="round" stroke-linejoin="round"/><circle cx="-92" cy="-298" r="17" fill="{skin}"/>
<g transform="translate(-104 -340) rotate(-12)"><rect x="-22" y="-42" width="44" height="84" rx="9" fill="#101016" stroke="#fff" stroke-width="4"/>
<rect x="-15" y="-34" width="30" height="68" rx="4" fill="#23506b"/><rect x="-15" y="-34" width="30" height="68" rx="4" fill="{GREEN}" opacity="0">{fade(t, 0.15)}</rect></g>
{place(-104, -430, 1, pop(0, 0, f'<circle r="30" fill="{GREEN}"/><path d="M-13 0 l9 10 l17 -20" fill="none" stroke="#fff" stroke-width="8" stroke-linecap="round" stroke-linejoin="round"/>', t))}"""


scene("phones", f"""<path d="M-60 850 Q250 800 500 830 T1060 815 V1500 H-60 Z" fill="url(#land)"/>
{place(290, 880, 1.0, person("#ff6b9a", "#e8b48c", "#3a2418", 0.9))}{place(590, 900, 1.05, person("#38c6ff", "#8a5a3a", "#15100e", 1.6))}{place(890, 880, 1.0, person("#ffd23f", "#f2c9a5", "#8a4a1c", 2.3))}
<g><animateMotion path="M130 270 Q300 170 480 260 T860 220" begin="0s" dur="3.6s" fill="freeze"/>{waves(0, 0, "sa", 3, 50, 260, 1.5, 6, 0.8)}{place(0, 0, 0.42, monarch(True, 0.5, 0.45), 60)}</g>
<path d="M60 50 v-36 M60 32 H940 M940 50 v-36" class="nf sw" stroke-width="6" stroke-linecap="round" opacity="0"/>
{appear(label(500, 60, "100 YARDS", 100, "display fa2"), 1.2)}
""")

# 9. 1,750 monarchs wore one this fall --------------------------------------------------------------------
random.seed(4)
flock = []
spots = [(130, 330, .34), (380, 270, .3), (640, 320, .38), (880, 260, .3), (250, 520, .42), (520, 500, .46), (800, 520, .4),
         (120, 730, .36), (390, 740, .4), (660, 740, .36), (890, 760, .34), (240, 910, .28), (540, 920, .3), (780, 930, .28)]
for i, (x, y, s) in enumerate(spots):
    flock.append(f'<g opacity="0">{fade(i * 0.07, 0.2)}<g><animateTransform attributeName="transform" type="translate" values="0 0;{random.randint(-24, 24)} {random.randint(-30, -14)};0 0" '
                 f'dur="{random.uniform(1.6, 2.6):.1f}s" repeatCount="indefinite"/>{place(x, y, s, monarch(True, round(random.uniform(0.5, 0.9), 2), 0.5), random.randint(-35, 35) + 180)}</g></g>')
scene("flock", f"""{"".join(flock)}
<text x="500" y="120" font-size="170" text-anchor="middle" class="display fa2">1,750</text>
""")

# 10. Some skip Mexico and winter in Florida ----------------------------------------------------------------
COAST = [(-124.7, 48.4), (-124, 46), (-124.4, 42.5), (-122.5, 37.8), (-120.6, 34.5), (-117.1, 32.5), (-115.8, 30), (-114, 27.5), (-112, 25), (-110, 23),
         (-109.5, 23.3), (-111.3, 26), (-113, 29), (-114.8, 31.7), (-113, 31), (-110, 27.5), (-107, 24.5), (-105.5, 21.5), (-105.3, 20), (-102, 18), (-98, 16.3),
         (-95, 16), (-92.2, 14.5), (-90.5, 16), (-88.4, 18.4), (-87.4, 21.3), (-90.3, 21), (-91.5, 18.6), (-94.5, 18.2), (-96.2, 19.3), (-97.7, 22.3), (-97.2, 26),
         (-97, 28), (-94.7, 29.4), (-91, 29.3), (-89.3, 29.2), (-88, 30.3), (-85.5, 29.8), (-84, 30), (-82.7, 28.5), (-81.8, 26), (-80.6, 25.2), (-80.1, 27),
         (-81.4, 30.5), (-79, 33.3), (-75.6, 35.3), (-76, 37), (-74, 40.5), (-70, 41.7), (-70.7, 43), (-67, 44.7), (-64, 45.6), (-65, 48.5), (-68, 49.5), (-72, 52), (-124, 52)]


def ll(lon: float, lat: float) -> tuple[float, float]:
    return 20 + (lon + 125) * 15.7, 130 + (52 - lat) * 20


coast = "M" + " L".join("{:.0f} {:.0f}".format(*ll(*p)) for p in COAST) + " Z"
lakes = "".join('<ellipse cx="{:.0f}" cy="{:.0f}" rx="{}" ry="{}" fill="#0a2338" transform="rotate({} {:.0f} {:.0f})"/>'.format(*ll(*p), rx, ry, rot, *ll(*p))
                for p, rx, ry, rot in (((-87.5, 47.6), 44, 14, 0), ((-87, 43.7), 13, 38, 6), ((-82.4, 44.8), 19, 30, -24), ((-81.2, 42.2), 28, 9, -20), ((-77.8, 43.6), 24, 9, 0)))
sx, sy = ll(-79, 45.5)
mx, my = ll(-100.3, 19.6)
fx, fy = ll(-81.6, 28)
to_mex = f"M{sx:.0f} {sy:.0f} Q{ll(-88, 34)[0]:.0f} {ll(-88, 34)[1]:.0f} {ll(-98, 29)[0]:.0f} {ll(-98, 29)[1]:.0f} T{mx:.0f} {my:.0f}"
to_fla = f"M{sx:.0f} {sy:.0f} Q{ll(-76, 37)[0]:.0f} {ll(-76, 37)[1]:.0f} {fx:.0f} {fy:.0f}"
pin = '<path d="M0 0 C-34 -44 -40 -58 -40 -76 A40 40 0 0 1 40 -76 C40 -58 34 -44 0 0 Z" class="{}"/><circle cy="-76" r="15" fill="#0a0a0a"/>'
scene("map", f"""<path d="{coast}" fill="#0b2a22" transform="translate(8 16)"/><path d="{coast}" fill="url(#land)" stroke="#7fe0b8" stroke-width="5" stroke-linejoin="round"/>{lakes}
<path d="{to_mex}" class="nf sw" stroke-width="9" stroke-dasharray="4 22" stroke-linecap="round" opacity="0.8"/>
{draw(to_fla, 1.0, 1.2, "nf sa2", 13)}
{place(mx, my, 1, pin.format("fw"))}
{label(mx - 175, my + 30, "Mexico", 58)}{appear(label(840, fy + 205, "Florida", 84, "fa2"), 2.0)}
<g><animateMotion path="{to_fla}" begin="1.0s" dur="1.2s" fill="freeze"/>{place(0, 0, 0.36, monarch(True, 0.5, 0.5), 190)}</g>
""")
