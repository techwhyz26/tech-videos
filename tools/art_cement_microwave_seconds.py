"""Illustrations for the 'cement-microwave-seconds' video. Run:  python tools/art_cement_microwave_seconds.py

Objects (lab microwave, crucible, kiln, rocks, carbon fibers, sparks, CO2 clouds, cement bag) are drawn
once in their own coordinates and placed with translate+scale, so every scene reuses them.
"""
import random

from artlib import appear, badge, bob, draw, fade, label, pop, save, shadow, waves

SLUG = "cement-microwave-seconds"
HOT = "#ff6a1a"
WHITE_HOT = "#fff3c4"
POWDER = "#d8cdb8"
CLINKER = "#5d5a57"

MW_W, MW_H = 540, 350
WIN = (30, 40, 330, 260)  # window x, y, w, h inside the microwave


def place(x: float, y: float, s: float, inner: str) -> str:
    return f'<g transform="translate({x} {y}) scale({s})">{inner}</g>'


def flicker(dur: float = 0.5, begin: float = 0) -> str:
    return (f'<animate attributeName="opacity" values="0;1;0.35;1;0.7;0" keyTimes="0;0.1;0.3;0.5;0.8;1" '
            f'begin="{begin}s" dur="{dur}s" repeatCount="indefinite"/>')


# --- objects ------------------------------------------------------------------------------------

def crucible(state: str = "powder", glow_begin: float = 0) -> str:
    """A ceramic crucible at (0,0) = bottom centre, about 200 wide and 150 tall.
    state: 'powder', 'rock', 'melt', 'clinker'."""
    if state == "powder":
        fill = (f'<path d="M-82 -118 q82 -40 164 0 z" fill="{POWDER}"/>'
                + "".join(f'<line x1="{x}" y1="{-118 - h}" x2="{x + 16}" y2="{-122 - h}" stroke="#1a1a1a" stroke-width="3" stroke-linecap="round"/>'
                          for x, h in ((-50, 6), (-20, 16), (10, 12), (34, 4), (-4, 2))))
    elif state == "rock":
        fill = rock(0, -150, 0.7, "#cfc8ba")
    elif state == "melt":
        fill = (f'<ellipse cx="0" cy="-122" rx="84" ry="16" fill="{HOT}"/>'
                f'<ellipse cx="0" cy="-124" rx="54" ry="9" fill="{WHITE_HOT}">'
                f'<animate attributeName="rx" values="40;60;40" dur="0.6s" repeatCount="indefinite"/></ellipse>'
                f'<circle cx="0" cy="-130" r="110" fill="{HOT}" opacity="0.4" filter="url(#soft)">'
                f'<animate attributeName="opacity" values="0.25;0.6;0.25" begin="{glow_begin}s" dur="0.8s" repeatCount="indefinite"/></circle>')
    else:  # clinker
        fill = (f'<path d="M-82 -118 q82 -34 164 0 z" fill="{CLINKER}"/>'
                + "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#7d7873"/>' for x, y, r in ((-40, -126, 12), (8, -132, 14), (46, -124, 10))))
    return (f'{shadow(0, 8, 120, 14)}'
            f'<path d="M-100 -120 L-74 0 H74 L100 -120 Z" fill="url(#paper)" stroke="#bdb6a8" stroke-width="4"/>'
            f'<path d="M-80 -110 L-62 -8" stroke="#fff" stroke-width="10" stroke-linecap="round" opacity="0.6"/>'
            f'<ellipse cx="0" cy="-120" rx="100" ry="20" fill="#bcb4a5"/>'
            f'<ellipse cx="0" cy="-120" rx="86" ry="14" fill="#6d665c"/>{fill}')


def microwave(uid: str, inside: str = "", timer: str = "0:20", on: bool = True) -> str:
    """A steel lab microwave at (0,0), size 540x350. `inside` is drawn in the window (window coords)."""
    wx, wy, ww, wh = WIN
    dots = "".join(f'<circle cx="{wx + 10 + i * 15}" cy="{wy + 10 + j * 15}" r="2.6" fill="#000" opacity="0.5"/>'
                   for i in range(ww // 15) for j in range(wh // 15))
    glow = ""
    if on:
        glow = (f'<rect x="{wx}" y="{wy}" width="{ww}" height="{wh}" fill="{HOT}" opacity="0.25">'
                f'<animate attributeName="opacity" values="0.15;0.4;0.15" dur="1.2s" repeatCount="indefinite"/></rect>')
    px = 400
    keys = "".join(f'<rect x="{px + i * 36}" y="{140 + j * 38}" width="28" height="26" rx="6" fill="#4a4a55"/>'
                   for i in range(3) for j in range(3))
    return f"""
{shadow(MW_W / 2, MW_H + 16, MW_W * 0.55, 22)}
<rect x="44" y="{MW_H - 6}" width="60" height="22" rx="6" fill="#141418"/>
<rect x="{MW_W - 104}" y="{MW_H - 6}" width="60" height="22" rx="6" fill="#141418"/>
<rect x="0" y="0" width="{MW_W}" height="{MW_H}" rx="26" fill="url(#steel)" stroke="#fff" stroke-width="4"/>
<rect x="12" y="10" width="{MW_W - 24}" height="12" rx="6" fill="#fff" opacity="0.7"/>
<rect x="0" y="{MW_H - 40}" width="{MW_W}" height="40" rx="20" fill="#000" opacity="0.08"/>
<clipPath id="{uid}w"><rect x="{wx}" y="{wy}" width="{ww}" height="{wh}" rx="14"/></clipPath>
<rect x="{wx}" y="{wy}" width="{ww}" height="{wh}" rx="14" fill="#0b0b10"/>
<g clip-path="url(#{uid}w)">{glow}<g transform="translate({wx} {wy})">{inside}</g>{dots}</g>
<rect x="{wx}" y="{wy}" width="{ww}" height="{wh}" rx="14" fill="none" stroke="#3a3a44" stroke-width="8"/>
<rect x="{wx + ww + 10}" y="80" width="14" height="180" rx="7" fill="#8d8d99"/>
<rect x="{px - 6}" y="44" width="112" height="66" rx="10" fill="#08080a"/>
<text x="{px + 50}" y="92" font-size="42" text-anchor="middle" class="fa">{timer}</text>
{keys}
<rect x="{px}" y="262" width="100" height="40" rx="12" class="fa"/>
<circle cx="{px + 108}" cy="26" r="8" fill="#3ddc84"><animate attributeName="opacity" values="1;0.2;1" dur="0.8s" repeatCount="indefinite"/></circle>"""


def window_crucible(state: str, extra: str = "") -> str:
    """Crucible standing on the turntable, in window coordinates."""
    cx, by = WIN[2] / 2, WIN[3] - 22
    return (f'<ellipse cx="{cx}" cy="{by + 4}" rx="140" ry="14" fill="#8a8a96"/>'
            f'{place(cx, by, 0.85, crucible(state))}{extra}')


def rock(cx: float, cy: float, s: float = 1, color: str = "#d9d3c4") -> str:
    """A limestone (or clay) chunk centred at (cx, cy), about 240x170 at s=1."""
    return (f'<g transform="translate({cx} {cy}) scale({s})">'
            f'<path d="M-120 40 L-96 -46 L-30 -84 L52 -76 L112 -30 L120 46 L60 84 L-70 82 Z" fill="{color}"/>'
            f'<path d="M-96 -46 L-30 -84 L52 -76 L20 -30 L-60 -20 Z" fill="#fff" opacity="0.35"/>'
            f'<path d="M112 -30 L120 46 L60 84 L40 20 Z" fill="#000" opacity="0.18"/>'
            f'<circle cx="-40" cy="20" r="8" fill="#000" opacity="0.15"/><circle cx="30" cy="40" r="6" fill="#000" opacity="0.15"/>'
            f'<circle cx="70" cy="-10" r="5" fill="#000" opacity="0.15"/></g>')


def fiber(x1: float, y1: float, x2: float, y2: float, w: float = 8) -> str:
    return (f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="#16161a" stroke-width="{w}" stroke-linecap="round"/>'
            f'<line x1="{x1}" y1="{y1 - w * 0.25}" x2="{x2}" y2="{y2 - w * 0.25}" stroke="#6a6a78" stroke-width="{w * 0.25}" stroke-linecap="round"/>')


def spark(x1: float, y1: float, x2: float, y2: float, begin: float = 0, dur: float = 0.5, w: float = 7) -> str:
    """A lightning bolt jumping between two points, flickering."""
    rnd = random.Random(int(x1 * 7 + y1 * 13 + x2))
    pts = [(x1, y1)]
    for k in range(1, 5):
        t = k / 5
        pts.append((x1 + (x2 - x1) * t + rnd.uniform(-18, 18), y1 + (y2 - y1) * t + rnd.uniform(-18, 18)))
    pts.append((x2, y2))
    d = "M" + " L".join(f"{a:.0f} {b:.0f}" for a, b in pts)
    return (f'<g opacity="0">{flicker(dur, begin)}'
            f'<path d="{d}" fill="none" stroke="{HOT}" stroke-width="{w * 3}" stroke-linejoin="round" opacity="0.6" filter="url(#glow)"/>'
            f'<path d="{d}" fill="none" stroke="{WHITE_HOT}" stroke-width="{w}" stroke-linejoin="round" stroke-linecap="round"/></g>')


def co2(cx: float, cy: float, s: float = 1, begin: float = 0, rise: float = 160, dur: float = 3.0) -> str:
    """A grey CO2 cloud that keeps drifting up and fading."""
    return (f'<g opacity="0"><animate attributeName="opacity" values="0;0.95;0" begin="{begin}s" dur="{dur}s" repeatCount="indefinite"/>'
            f'<animateTransform attributeName="transform" type="translate" values="0 0;0 {-rise}" begin="{begin}s" dur="{dur}s" repeatCount="indefinite"/>'
            f'<g transform="translate({cx} {cy}) scale({s})">'
            f'<circle cx="-50" cy="10" r="50" fill="#6f6f78"/><circle cx="10" cy="-20" r="64" fill="#7d7d86"/>'
            f'<circle cx="64" cy="14" r="46" fill="#6f6f78"/><rect x="-90" y="10" width="190" height="50" rx="25" fill="#6f6f78"/>'
            f'<text x="8" y="34" font-size="50" font-weight="700" text-anchor="middle" fill="#fff">CO₂</text></g></g>')


def flame(cx: float, cy: float, s: float = 1) -> str:
    return (f'<g transform="translate({cx} {cy}) scale({s})"><g>'
            f'<animateTransform attributeName="transform" type="scale" values="1 1;1.08 0.9;0.95 1.1;1 1" dur="0.5s" repeatCount="indefinite"/>'
            f'<path d="M0 0 C-60 -20 -50 -90 -10 -150 C0 -100 40 -100 30 -150 C70 -90 70 -20 0 0 Z" fill="{HOT}"/>'
            f'<path d="M0 -6 C-30 -20 -26 -60 0 -96 C10 -60 30 -50 22 -80 C40 -50 34 -16 0 -6 Z" fill="{WHITE_HOT}"/></g></g>')


def kiln(uid: str) -> str:
    """A cement plant kiln at (0,0): preheater tower on the left (x 0-130, up to y -330), a long
    rotating tube sloping down to a burner on the right (to x 830), ground at y 150."""
    stripes = "".join(f'<rect x="{x}" y="-80" width="26" height="160" fill="#000" opacity="0.18"/>' for x in range(-60, 760, 70))
    return f"""
{shadow(420, 160, 430, 24)}
<rect x="10" y="-330" width="120" height="480" rx="8" fill="url(#metal)" stroke="#fff" stroke-opacity="0.2" stroke-width="3"/>
{''.join(f'<path d="M30 {y} h80 l-22 50 h-36 z" fill="#5c5c68"/>' for y in (-300, -200, -100))}
<rect x="80" y="-420" width="34" height="100" fill="#3a3a44"/>
<g transform="rotate(6 130 -10)">
  <clipPath id="{uid}t"><rect x="120" y="-70" width="640" height="140" rx="20"/></clipPath>
  <rect x="120" y="-70" width="640" height="140" rx="20" fill="#9a6a48"/>
  <g clip-path="url(#{uid}t)">
    <rect x="120" y="-70" width="640" height="50" fill="#fff" opacity="0.18"/>
    <g transform="skewX(-25)">{stripes}<animateTransform attributeName="transform" type="translate" from="0 0" to="70 0" dur="0.9s" repeatCount="indefinite" additive="sum"/></g>
  </g>
  <rect x="250" y="-80" width="40" height="160" rx="8" fill="#55555f"/>
  <rect x="580" y="-80" width="40" height="160" rx="8" fill="#55555f"/>
  <rect x="245" y="80" width="50" height="{80}" fill="#3a3a44"/>
  <rect x="575" y="80" width="50" height="{60}" fill="#3a3a44"/>
  <circle cx="270" cy="92" r="16" fill="#777"/><circle cx="600" cy="92" r="16" fill="#777"/>
  <ellipse cx="760" cy="0" rx="22" ry="70" fill="{HOT}" filter="url(#glow)">
    <animate attributeName="opacity" values="0.7;1;0.7" dur="0.5s" repeatCount="indefinite"/></ellipse>
</g>
<rect x="770" y="-30" width="70" height="200" rx="10" fill="url(#metal)"/>
<rect x="760" y="10" width="20" height="70" rx="6" fill="#2a2a32"/>"""


def cement_bag(text: str = "CEMENT") -> str:
    """A paper cement sack at (0,0) = bottom centre, 260 wide, 340 tall."""
    return (f'{shadow(0, 10, 160, 18)}'
            f'<path d="M-130 0 L-120 -320 Q0 -345 120 -320 L130 0 Q0 18 -130 0 Z" fill="#c9b48a"/>'
            f'<path d="M-120 -320 Q0 -345 120 -320 L118 -290 Q0 -312 -118 -290 Z" fill="#b39c70"/>'
            f'<path d="M-110 -280 L-104 -40" stroke="#fff" stroke-width="12" opacity="0.25" stroke-linecap="round"/>'
            f'<rect x="-96" y="-210" width="192" height="90" rx="10" class="fa"/>'
            f'<text x="0" y="-150" font-size="46" font-weight="700" text-anchor="middle" style="fill:#1a1a1a">{text}</text>')


def thermometer(x: float, y: float, value: str, begin: float = 0.5) -> str:
    """Thermometer standing at (x, y) = bulb centre; the column rises from `begin`."""
    return (f'<rect x="{x - 26}" y="{y - 460}" width="52" height="470" rx="26" fill="url(#steel)"/>'
            f'<circle cx="{x}" cy="{y}" r="50" fill="url(#steel)"/><circle cx="{x}" cy="{y}" r="36" fill="{HOT}"/>'
            f'<rect x="{x - 12}" y="{y - 40}" width="24" height="10" fill="{HOT}">'
            f'<animate attributeName="y" from="{y - 40}" to="{y - 430}" begin="{begin}s" dur="1.2s" fill="freeze"/>'
            f'<animate attributeName="height" from="10" to="400" begin="{begin}s" dur="1.2s" fill="freeze"/></rect>'
            + "".join(f'<line x1="{x + 26}" y1="{y - 60 - k * 70}" x2="{x + 44}" y2="{y - 60 - k * 70}" stroke="#fff" stroke-width="5"/>' for k in range(6))
            + appear(f'<text x="{x}" y="{y - 490}" font-size="96" text-anchor="middle" class="display fa">{value}</text>', begin + 1.1))


def house() -> str:
    """A house on a concrete slab with a sidewalk, at (0,0) = slab bottom centre, ~700 wide."""
    return (f'{shadow(0, 14, 380, 20)}'
            f'<rect x="-360" y="-50" width="720" height="60" rx="8" fill="#a7a49e"/>'
            + "".join(f'<line x1="{x}" y1="-50" x2="{x}" y2="10" stroke="#7c7a75" stroke-width="4"/>' for x in (-240, -120, 0, 120, 240))
            + f'<rect x="-240" y="-300" width="420" height="250" fill="#e9dcc4"/>'
            f'<path d="M-280 -290 L-30 -470 L220 -290 Z" fill="#8f3b2a"/>'
            f'<rect x="-190" y="-240" width="110" height="90" rx="6" fill="#2b3550" stroke="#fff" stroke-width="8"/>'
            f'<rect x="20" y="-200" width="90" height="150" rx="6" fill="#6b4a32"/>'
            f'<circle cx="95" cy="-124" r="6" fill="#ffd27a"/>')


def stopwatch(cx: float, cy: float, r: float, begin: float, dur: float) -> str:
    return (f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="url(#steel)"/><circle cx="{cx}" cy="{cy}" r="{r - 16}" fill="#fff"/>'
            f'<rect x="{cx - 16}" y="{cy - r - 30}" width="32" height="34" rx="6" fill="#8d8d99"/>'
            + "".join(f'<line x1="{cx}" y1="{cy - r + 22}" x2="{cx}" y2="{cy - r + 40}" stroke="#333" stroke-width="5" transform="rotate({k * 30} {cx} {cy})"/>' for k in range(12))
            + f'<path d="M{cx} {cy} L{cx} {cy - r + 30} A{r - 30} {r - 30} 0 0 1 {cx} {cy - r + 30} Z" class="fa" opacity="0.5"/>'
            f'<line x1="{cx}" y1="{cy}" x2="{cx}" y2="{cy - r + 34}" stroke="{HOT}" stroke-width="8" stroke-linecap="round">'
            f'<animateTransform attributeName="transform" type="rotate" from="0 {cx} {cy}" to="120 {cx} {cy}" begin="{begin}s" dur="{dur}s" fill="freeze"/></line>'
            f'<circle cx="{cx}" cy="{cy}" r="10" fill="#333"/>')


# --- scenes -------------------------------------------------------------------------------------

# 1. Scientists made cement in about twenty seconds, inside a microwave -----------------------------
melt_in = window_crucible("melt", spark(130, 150, 200, 160, 0.4, 0.45) + spark(150, 140, 180, 175, 0.7, 0.55))
save(SLUG, "hook", f"""
{waves(195, 330, "sa", 3, 40, 260, 1.6, 7)}
{place(30, 160, 1.15, microwave("h", melt_in))}
{pop(810, 640, cement_bag(), 1.0)}
{badge(500, 900, "CEMENT IN 20 SECONDS", 1.6)}
""")

# 2. So how do you cook rock in a microwave? -------------------------------------------------------
save(SLUG, "question", f"""
{place(40, 240, 1.15, microwave("q", window_crucible("rock"), timer="?:??", on=False))}
{pop(820, 230, '<circle r="90" class="fa2"/><text y="56" font-size="170" font-weight="700" text-anchor="middle" style="fill:#0a0a0a">?</text>', 0.8)}
{appear(label(260, 820, "Limestone", 48, "fa2"), 0.4)}
""")

# 3. Tiny carbon fibers turn the microwaves into lightning -------------------------------------------
fibers = [(110, 560, 360, 450), (430, 420, 640, 500), (700, 560, 900, 450), (250, 680, 480, 600), (560, 700, 800, 640)]
tips = [(360, 450, 430, 420), (640, 500, 700, 560), (480, 600, 560, 700), (900, 450, 920, 340), (110, 560, 70, 460)]
glows = "".join(f'<circle cx="{(a + c) / 2}" cy="{(b + d) / 2}" r="90" fill="{HOT}" opacity="0" filter="url(#soft)">{flicker(0.5 + i * 0.07, 0.9 + i * 0.13)}</circle>'
                for i, (a, b, c, d) in enumerate(tips))
save(SLUG, "lightning", f"""
{shadow(500, 800, 470, 22)}
<path d="M40 790 Q500 330 960 790 Z" fill="{POWDER}"/>
<path d="M120 700 Q500 400 880 700" fill="none" stroke="#fff" stroke-width="8" opacity="0.3"/>
{''.join(f'<circle cx="{x}" cy="{y}" r="5" fill="#b9ad96"/>' for x, y in ((300, 720), (520, 740), (700, 730), (400, 650), (620, 590), (820, 720)))}
<g opacity="0.5">{waves(500, 250, "sa", 3, 30, 420, 1.8, 8, start=0.3)}</g>
{''.join(appear(fiber(*f, w=22), 0.1 + i * 0.12) for i, f in enumerate(fibers))}
{glows}
{''.join(spark(*t, begin=0.9 + i * 0.13, dur=0.5 + i * 0.07, w=11) for i, t in enumerate(tips))}
{appear(label(500, 900, "Carbon fibers in the powder", 48), 1.4)}
""")

# 4. Normally cement bakes for an hour in a giant kiln at 1,450 degrees --------------------------------
save(SLUG, "kiln", f"""
{place(70, 470, 1.0, kiln("k"))}
{place(840, 480, 0.8, flame(0, 40))}
{appear('<text x="500" y="820" font-size="130" text-anchor="middle" class="display fa">1,450°C</text>', 0.6)}
{appear(label(500, 900, "for about an hour", 48), 1.2)}
""")

# 5. Cement makes about 7.5% of the world's carbon dioxide ---------------------------------------------
save(SLUG, "emissions", f"""
{place(40, 680, 0.8, kiln("e"))}
{co2(118, 290, 0.9, 0.0, 180)}{co2(118, 290, 1.1, 1.0, 180)}{co2(118, 290, 0.8, 2.0, 180)}
<g transform="translate(830 540) scale(0.9)"><circle r="120" fill="#2f6fd6"/>
<path d="M-90 -40 q30 -50 80 -40 q10 40 -30 60 q-40 10 -50 -20z M20 40 q40 -20 70 10 q-10 50 -50 50 q-30 -20 -20 -60z M10 -110 q40 0 60 30 q-30 10 -60 -30z" fill="#3ddc84"/>
<circle r="120" fill="none" stroke="#fff" stroke-opacity="0.3" stroke-width="6"/></g>
{appear('<text x="700" y="250" font-size="170" text-anchor="middle" class="display fa">7.5%</text>', 0.6)}
{appear(label(700, 330, "of the world's CO₂", 50), 1.0)}
""")

# 6. Limestone and clay ground to powder, mixed with fibers a tenth as thick as a hair -------------------
falling = "".join(
    f'<g opacity="0"><animate attributeName="opacity" values="0;1;1;0" keyTimes="0;0.1;0.8;1" begin="{0.8 + i * 0.25}s" dur="1.4s" repeatCount="indefinite"/>'
    f'<animateTransform attributeName="transform" type="translate" values="0 0;0 260" begin="{0.8 + i * 0.25}s" dur="1.4s" repeatCount="indefinite"/>'
    f'{fiber(x, 300, x + 40, 290 + d, 9)}</g>'
    for i, (x, d) in enumerate(((180, -20), (260, 14), (330, -12), (210, 8))))
mag = (f'<circle r="190" fill="#1a1410"/><clipPath id="s6mag"><circle r="182"/></clipPath>'
       f'<g clip-path="url(#s6mag)"><rect x="-120" y="-200" width="150" height="400" fill="#6b4a32"/>'
       f'<rect x="-110" y="-200" width="30" height="400" fill="#8a6446"/>'
       f'<rect x="80" y="-200" width="15" height="400" fill="#000"/><rect x="83" y="-200" width="4" height="400" fill="#777"/></g>'
       f'<circle r="190" fill="none" stroke="url(#steel)" stroke-width="22"/>'
       f'<line x1="134" y1="134" x2="230" y2="230" stroke="#8d8d99" stroke-width="30" stroke-linecap="round"/>'
       f'<text x="-45" y="250" font-size="40" text-anchor="middle">Hair</text><text x="88" y="250" font-size="40" text-anchor="middle" class="fa">Fiber</text>')
save(SLUG, "powder", f"""
{pop(140, 210, rock(0, 0, 0.85), 0.1)}
{pop(380, 230, rock(0, 0, 0.7, "#b86b45"), 0.3)}
{place(250, 790, 1.4, crucible("powder"))}
{falling}
{pop(700, 380, mag, 1.0)}
{appear(label(700, 870, "A tenth as thick as a hair", 46), 1.5)}
""")

# 7. In the microwave, charge rushes to the fiber tips, and they spark ----------------------------------
charges = "".join(
    f'<circle r="11" class="fa2"><animate attributeName="cx" from="{x1}" to="{x2}" begin="{b}s" dur="0.7s" repeatCount="indefinite"/>'
    f'<animate attributeName="cy" from="{y1}" to="{y2}" begin="{b}s" dur="0.7s" repeatCount="indefinite"/></circle>'
    for (x1, y1, x2, y2), b in (((140, 560, 440, 470), 0), ((290, 515, 440, 470), 0.35),
                                ((860, 560, 560, 470), 0.15), ((710, 515, 560, 470), 0.5)))
save(SLUG, "charge", f"""
<rect x="40" y="120" width="920" height="680" rx="40" fill="#0b0b10" stroke="url(#steel)" stroke-width="24"/>
<rect x="40" y="120" width="920" height="680" rx="40" fill="{HOT}" opacity="0.12"/>
<g opacity="0.55">{waves(500, 460, "sa", 3, 40, 520, 1.6, 8)}</g>
{fiber(140, 560, 440, 470, 22)}{fiber(860, 560, 560, 470, 22)}
{charges}
{spark(440, 470, 560, 470, 1.0, 0.45, 12)}
<circle cx="500" cy="470" r="70" fill="{WHITE_HOT}" opacity="0" filter="url(#soft)">{flicker(0.45, 1.0)}</circle>
<path d="M60 760 Q500 650 940 760 L940 780 L60 780 Z" fill="{POWDER}"/>
{appear(label(500, 890, "Charge piles up at the tips", 48), 0.4)}
""")

# 8. Sparks merge into a plasma at 2,400 degrees, melting the powder in seconds ------------------------
plasma = (f'<circle cx="0" cy="-160" r="150" fill="{HOT}" opacity="0.5" filter="url(#soft)">'
          f'<animate attributeName="r" values="120;170;120" dur="0.7s" repeatCount="indefinite"/></circle>'
          f'<circle cx="0" cy="-160" r="70" fill="{WHITE_HOT}" filter="url(#glow)">'
          f'<animate attributeName="r" values="55;80;55" dur="0.5s" repeatCount="indefinite"/></circle>'
          + spark(-110, -170, 0, -160, 0.1, 0.4, 9) + spark(110, -200, 0, -160, 0.25, 0.5, 9) + spark(-60, -260, 0, -160, 0.4, 0.45, 9))
save(SLUG, "plasma", f"""
<g opacity="0">{fade(0.3, 0.6)}{place(380, 760, 2.0, crucible("melt"))}</g>
<g opacity="1"><animate attributeName="opacity" from="1" to="0" begin="0.3s" dur="0.6s" fill="freeze"/>{place(380, 760, 2.0, crucible("powder"))}</g>
<g transform="translate(380 760) scale(2)">{plasma}</g>
{thermometer(850, 740, "2,400°C", 0.5)}
{appear(label(380, 890, "Plasma melts the powder", 48), 1.4)}
""")

# 9. As it cools, cement crystals form in about twenty seconds ------------------------------------------
crystals = []
rnd = random.Random(3)
for k in range(14):
    x, y = 120 + rnd.random() * 420, 520 + rnd.random() * 190
    s = 26 + rnd.random() * 30
    hexa = " ".join(f"{s * c:.0f},{s * d:.0f}" for c, d in ((1, 0), (0.5, 0.87), (-0.5, 0.87), (-1, 0), (-0.5, -0.87), (0.5, -0.87)))
    crystals.append(pop(x, y, f'<polygon points="{hexa}" fill="#8b8f96" stroke="#d7dbe2" stroke-width="4"/>'
                              f'<polygon points="{hexa}" fill="#fff" opacity="0.18" transform="scale(0.5) translate({-s * .4:.0f} {-s * .4:.0f})"/>', 0.5 + k * 0.1))
save(SLUG, "crystals", f"""
{shadow(330, 790, 300, 22)}
<path d="M40 770 Q60 470 330 440 Q600 470 620 770 Z" fill="{HOT}">
  <animate attributeName="fill" values="{HOT};#a8451d;#4a4542" begin="0.2s" dur="1.8s" fill="freeze"/></path>
<path d="M90 740 Q120 520 330 490" fill="none" stroke="#fff" stroke-width="10" opacity="0.2" stroke-linecap="round"/>
{''.join(crystals)}
{stopwatch(800, 400, 150, 0.3, 2.0)}
{appear('<text x="800" y="680" font-size="120" text-anchor="middle" class="display fa">20 s</text>', 1.6)}
{appear(label(330, 880, "Cement crystals", 48), 1.6)}
""")

# 10. The fibers are sieved out to reuse, and the cement is as strong as the regular kind ------------
mesh = "".join(f'<line x1="{x}" y1="-30" x2="{x}" y2="30" stroke="#888" stroke-width="2"/>' for x in range(-190, 200, 16))
grains = "".join(
    f'<circle cx="{x}" cy="0" r="7" fill="{CLINKER}" opacity="0"><animate attributeName="opacity" values="0;1;0" begin="{b}s" dur="0.9s" repeatCount="indefinite"/>'
    f'<animate attributeName="cy" from="430" to="640" begin="{b}s" dur="0.9s" repeatCount="indefinite"/></circle>'
    for x, b in ((170, 0), (230, 0.2), (290, 0.45), (350, 0.1), (200, 0.6), (320, 0.7), (260, 0.3)))
sieve = (f'<ellipse cx="0" cy="0" rx="200" ry="44" fill="#55555f"/>{mesh}'
         f'<ellipse cx="0" cy="0" rx="200" ry="44" fill="none" stroke="url(#steel)" stroke-width="22"/>'
         + fiber(-120, -10, -20, -24, 10) + fiber(10, -6, 120, -20, 10) + fiber(-60, 12, 40, 4, 10))
cube = lambda: ('<rect x="-80" y="-160" width="160" height="160" fill="#8b8f96"/>'
                '<path d="M-80 -160 L-40 -200 H120 L80 -160 Z" fill="#b5b9c0"/><path d="M80 -160 L120 -200 V-40 L80 0 Z" fill="#5f636a"/>')
save(SLUG, "strong", f"""
<g transform="translate(260 400)"><g><animateTransform attributeName="transform" type="translate" values="-14 0;14 0;-14 0" dur="0.35s" repeatCount="indefinite"/>{sieve}</g></g>
{grains}
<path d="M140 700 Q260 590 380 700 Z" fill="{CLINKER}"/>{shadow(260, 708, 150, 14)}
{appear(label(260, 300, "Fibers reused", 44, "fa2"), 0.5)}
{shadow(760, 720, 220, 18)}
<g transform="translate(660 710)">{cube()}</g><g transform="translate(860 710)">{cube()}</g>
<rect x="580" y="300" width="400" height="34" rx="8" fill="url(#metal)">
  <animate attributeName="y" values="300;470;470;300" keyTimes="0;0.4;0.7;1" begin="1.0s" dur="2s" repeatCount="indefinite"/></rect>
{label(660, 790, "New", 40, "fa")}{label(880, 790, "Regular", 40)}
{badge(500, 900, "JUST AS STRONG", 1.6)}
""")

# 11. Most of cement's carbon isn't from the fire. It's the limestone breaking down ---------------------
crack = draw("M-40 -84 L-10 -30 L-30 10 L10 84", 0.6, 0.4, "nf", 8, 'stroke="#2a2a2a"')
save(SLUG, "limestone", f"""
{place(200, 640, 0.9, flame(0, 0))}
{co2(200, 400, 0.6, 0.2, 120, 3.2)}
<rect x="80" y="640" width="240" height="30" rx="8" fill="#55555f"/>
{place(640, 640, 1.6, rock(0, 0) + crack)}
{co2(560, 330, 1.0, 0.8, 160, 2.6)}{co2(720, 330, 1.1, 1.6, 160, 2.6)}{co2(640, 300, 1.3, 2.3, 160, 2.6)}
{appear(label(200, 760, "Fuel", 48), 0.3)}
{appear(label(640, 840, "Limestone breaking down", 48, "fa"), 1.0)}
""")

# 12. They also fed it ground-up old concrete; with clean power, emissions could drop about 90% -------
slab = ('<path d="M-150 -40 L-110 -110 L120 -100 L160 -30 L120 50 L-130 40 Z" fill="#9c9a94"/>'
        '<path d="M-150 -40 L-110 -110 L120 -100 L80 -60 L-100 -50 Z" fill="#fff" opacity="0.25"/>'
        + "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#6e6a62"/>' for x, y, r in ((-80, -10, 16), (-20, 10, 12), (40, -30, 18), (90, 10, 14), (-50, -60, 10))))
save(SLUG, "recycle", f"""
{pop(170, 300, slab, 0.2)}
{appear(label(170, 430, "Old concrete", 44, "fa2"), 0.4)}
{draw("M330 300 C420 300 420 420 470 440", 0.8, 0.5, "nf sa", 12)}
{place(420, 210, 0.95, microwave("r", window_crucible("melt")))}
<g transform="translate(160 680)"><rect x="-80" y="-60" width="160" height="110" rx="12" fill="url(#metal)"/>
<path d="M-50 -60 L-30 -110 L30 -110 L50 -60" fill="none" stroke="#3ddc84" stroke-width="10" stroke-linejoin="round"/>
<path d="M-50 -10 L-10 -10 L-30 30 L30 -20 L-5 -20 L10 -50" fill="none" stroke="#3ddc84" stroke-width="10" stroke-linejoin="round"/></g>
{appear(label(160, 790, "Clean power", 44), 0.6)}
{badge(640, 760, "ABOUT 90% LESS CO₂", 1.4)}
""")

# 13. The catch: just a few grams at a time, and it costs more today -------------------------------------
scale_obj = (f'{shadow(0, 10, 260, 18)}<rect x="-240" y="-110" width="480" height="120" rx="20" fill="url(#steel)"/>'
             f'<rect x="-150" y="-80" width="300" height="60" rx="10" fill="#08080a"/>'
             f'<text x="0" y="-34" font-size="44" text-anchor="middle" class="fa">FEW g<animate attributeName="opacity" values="1;0.3;1" dur="1s" repeatCount="indefinite"/></text>'
             f'<rect x="-30" y="-140" width="60" height="30" fill="#8d8d99"/><ellipse cx="0" cy="-146" rx="200" ry="26" fill="url(#steel)" stroke="#9a9aa6" stroke-width="3"/>'
             f'<path d="M-24 -152 Q0 -172 24 -152 Z" fill="{CLINKER}"/>')
tag = (f'<g transform="rotate(12)"><path d="M-110 -70 H90 L140 0 L90 70 H-110 Z" class="fa2"/>'
       f'<circle cx="92" cy="0" r="14" class="fb"/><text x="-14" y="26" font-size="78" font-weight="700" text-anchor="middle" style="fill:#1a1a1a">$$$</text></g>')
save(SLUG, "catch", f"""
{place(400, 720, 1.45, scale_obj)}
<circle cx="400" cy="490" r="80" class="nf sa" stroke-width="9" opacity="0">{fade(0.6)}<animate attributeName="r" values="80;96;80" begin="0.6s" dur="1s" repeatCount="indefinite"/></circle>
{pop(780, 250, tag, 1.2)}
{appear(label(400, 870, "A few grams at a time", 50), 0.5)}
""")

# 14. So one day the concrete under your feet could come out of a microwave --------------------------
pour = (f'<path d="M0 0 C0 120 -120 140 -170 230" fill="none" stroke="{CLINKER}" stroke-width="26" stroke-linecap="round" '
        f'stroke-dasharray="40 20"><animate attributeName="stroke-dashoffset" from="0" to="-60" dur="0.5s" repeatCount="indefinite"/></path>')
save(SLUG, "future", f"""
{place(360, 770, 0.8, house())}
{bob(place(640, 230, 0.62, microwave("f", window_crucible("melt"))), 8, 3)}
<g transform="translate(800 470)">{pop(0, 0, pour, 0.6)}</g>
<rect x="470" y="732" width="170" height="18" rx="6" class="fa" opacity="0">
  <animate attributeName="opacity" values="0;1;0.4;1" begin="1.1s" dur="1.2s" fill="freeze"/></rect>
{appear(label(500, 900, "Concrete, from a microwave", 48), 1.4)}
""")
