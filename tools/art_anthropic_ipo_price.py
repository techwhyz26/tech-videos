"""Illustrations for the 'anthropic-ipo-price' video. Run:  python tools/art_anthropic_ipo_price.py

Objects (trading board, cash stack, banker, price tag, balance scale, server rack, skyscraper) are
drawn once in their own coordinates and placed with place(), so every scene reuses them.
"""
from artlib import appear, badge, bob, draw, fade, label, pop, save, shadow

SLUG = "anthropic-ipo-price"
RED = "#ff4d4d"
BILL = "#3c9a5f"
BILL_DARK = "#24693e"
BILL_LIGHT = "#d9f0c4"

BW, BH = 760, 470            # trading board size in its own coordinates
CH = (50, 180, 710, 430)     # chart area inside the board: x0, y0, x1, y1


def place(x: float, y: float, s: float, inner: str) -> str:
    return f'<g transform="translate({x} {y}) scale({s})">{inner}</g>'


def board(price: str = "", screen: str = "", price_cls: str = "fa", ticker: str = "ANT", exch: str = "NASDAQ") -> str:
    """A Nasdaq trading screen on a stand at (0,0), 760x470; stand reaches y=585."""
    grid = "".join(f'<line x1="{CH[0]}" y1="{y}" x2="{CH[2]}" y2="{y}" stroke="#fff" stroke-opacity="0.08" stroke-width="2"/>'
                   for y in range(CH[1], CH[3] + 1, 50))
    return f"""{shadow(BW / 2, 592, 240, 18)}
<rect x="{BW / 2 - 30}" y="{BH - 10}" width="60" height="100" fill="url(#metal)"/>
<rect x="{BW / 2 - 150}" y="560" width="300" height="26" rx="13" fill="url(#metal)" stroke="#fff" stroke-opacity="0.2" stroke-width="2"/>
<rect x="0" y="0" width="{BW}" height="{BH}" rx="30" fill="url(#metal)" stroke="#fff" stroke-opacity="0.3" stroke-width="4"/>
<rect x="22" y="22" width="{BW - 44}" height="{BH - 44}" rx="16" fill="url(#screen)"/>
<rect x="30" y="28" width="{BW - 60}" height="8" rx="4" fill="#fff" opacity="0.08"/>
<text x="60" y="112" font-size="70" class="display fa">{ticker}</text>
<text x="62" y="150" font-size="28" fill="#fff" opacity="0.55">{exch}</text>
<text x="{BW - 60}" y="118" font-size="78" text-anchor="end" class="display {price_cls}">{price}</text>
{grid}{screen}
<circle cx="{BW - 50}" cy="{BH - 44}" r="7" class="fa"><animate attributeName="opacity" values="1;0.2;1" dur="1s" repeatCount="indefinite"/></circle>"""


def chart_pts(vals: list[float], lo: float, hi: float) -> list[tuple[float, float]]:
    x0, y0, x1, y1 = CH
    n = len(vals) - 1
    return [(x0 + (x1 - x0) * i / n, y1 - (v - lo) / (hi - lo) * (y1 - y0)) for i, v in enumerate(vals)]


def path_of(pts: list[tuple[float, float]]) -> str:
    return "M" + " L".join(f"{x:.0f} {y:.0f}" for x, y in pts)


def bills(n: int, begin: float | None = None, step: float = 0.05, color: str = BILL,
          dark: str = BILL_DARK, w: float = 240, h: float = 20) -> str:
    """A stack of banknotes, bottom centre at (0,0). With `begin`, the stack grows bill by bill."""
    out = [shadow(0, 8, w * 0.62, 14)]
    for i in range(n):
        y = -(i + 1) * h
        b = (f'<rect x="{-w / 2}" y="{y}" width="{w}" height="{h - 2}" rx="4" fill="{color}"/>'
             f'<rect x="{-w / 2}" y="{y + h - 6}" width="{w}" height="4" fill="{dark}"/>'
             f'<rect x="-22" y="{y}" width="44" height="{h - 2}" fill="{BILL_LIGHT}" opacity="0.85"/>')
        out.append(appear(b, begin + i * step, 0.08) if begin is not None else b)
    top = -n * h
    face = (f'<path d="M{-w / 2} {top} l30 -34 h{w - 60} l30 34 z" fill="{color}"/>'
            f'<path d="M{-w / 2 + 22} {top - 6} l22 -24 h{w - 88} l22 24 z" fill="none" stroke="{BILL_LIGHT}" stroke-width="3" opacity="0.7"/>'
            f'<ellipse cx="0" cy="{top - 17}" rx="26" ry="11" fill="{BILL_LIGHT}" opacity="0.8"/>')
    out.append(appear(face, begin + n * step, 0.08) if begin is not None else face)
    return "".join(out)


def banker(tie: str = "fa", arms_up: bool = False) -> str:
    """A stylised person in a suit, feet centre at (0,0), about 480 tall."""
    arms = ('<path d="M-70 -330 q-60 -60 -50 -150" fill="none" stroke="#1d2433" stroke-width="34" stroke-linecap="round"/>'
            '<path d="M70 -330 q60 -60 50 -150" fill="none" stroke="#1d2433" stroke-width="34" stroke-linecap="round"/>'
            '<circle cx="-120" cy="-488" r="20" fill="#e8b48c"/><circle cx="120" cy="-488" r="20" fill="#e8b48c"/>') if arms_up else (
            '<path d="M-74 -330 q-24 80 -18 150" fill="none" stroke="#1d2433" stroke-width="34" stroke-linecap="round"/>'
            '<path d="M74 -330 q24 80 18 150" fill="none" stroke="#1d2433" stroke-width="34" stroke-linecap="round"/>'
            '<circle cx="-92" cy="-172" r="19" fill="#e8b48c"/><circle cx="92" cy="-172" r="19" fill="#e8b48c"/>')
    return f"""{shadow(0, 6, 110, 14)}
<rect x="-50" y="-210" width="42" height="214" rx="18" fill="#1a2030"/>
<rect x="8" y="-210" width="42" height="214" rx="18" fill="#1a2030"/>
<rect x="-58" y="-6" width="54" height="16" rx="8" fill="#0b0b0e"/><rect x="4" y="-6" width="54" height="16" rx="8" fill="#0b0b0e"/>
{arms}
<path d="M-84 -200 q-4 -150 84 -160 q88 10 84 160 z" fill="#243049"/>
<path d="M-26 -358 l26 64 l26 -64 z" fill="#f4f4f8"/>
<path d="M-9 -350 h18 l-4 80 l-5 10 l-5 -10 z" class="{tie}"/>
<path d="M-30 -356 l30 90 l-48 -20 z M30 -356 l-30 90 l48 -20 z" fill="#2e3c5c"/>
<rect x="-15" y="-392" width="30" height="34" rx="10" fill="#e8b48c"/>
<circle cx="0" cy="-436" r="58" fill="#f2c6a0"/>
<path d="M-58 -446 q2 -62 62 -60 q54 2 56 54 q-34 -26 -118 6 z" fill="#2a1d18"/>"""


def certificate(w: float = 150, h: float = 100) -> str:
    """A share certificate centred at (0,0)."""
    return (f'<rect x="{-w / 2}" y="{-h / 2}" width="{w}" height="{h}" rx="8" fill="url(#paper)"/>'
            f'<rect x="{-w / 2 + 8}" y="{-h / 2 + 8}" width="{w - 16}" height="{h - 16}" rx="4" fill="none" class="sa" stroke-width="3"/>'
            f'<text x="0" y="{-h / 2 + 40}" font-size="{h * 0.26:.0f}" font-weight="700" text-anchor="middle" style="fill:#16301f">ANT</text>'
            f'<circle cx="{w / 2 - 30}" cy="{h / 2 - 26}" r="13" class="fa2"/>'
            f'<rect x="{-w / 2 + 20}" y="{h / 2 - 30}" width="{w * 0.4}" height="6" rx="3" fill="#999"/>')


def price_tag(text: str, cls: str = "fa2") -> str:
    """A price tag pointing left; its tip is at (0,0)."""
    return (f'<path d="M0 0 l60 -62 h220 q20 0 20 20 v84 q0 20 -20 20 h-220 z" class="{cls}" stroke="#fff" stroke-width="4"/>'
            f'<circle cx="54" cy="0" r="12" fill="#0a0a0a"/>'
            f'<text x="180" y="30" font-size="84" text-anchor="middle" class="display" style="fill:#0a0a0a">{text}</text>')


def scale_beam(left: str, right: str, tilt: str, dur: float, rep: str = "indefinite", begin: float = 0) -> str:
    """A balance scale: pivot at (500,280), beam ends at x 170/830, pans 240 wide.
    `tilt` is the angle values string (degrees, positive = right side down)."""
    import math
    angles = [float(a) for a in tilt.split(";")]
    dy = ";".join(f"0 {330 * math.sin(math.radians(a)):.0f}" for a in angles)
    ndy = ";".join(f"0 {-330 * math.sin(math.radians(a)):.0f}" for a in angles)
    fill = 'fill="freeze"' if rep != "indefinite" else 'repeatCount="indefinite"'
    anim = lambda vals: (f'<animateTransform attributeName="transform" type="translate" values="{vals}" '
                         f'begin="{begin}s" dur="{dur}s" {fill}/>')
    py = 570
    pan = lambda x, inner: (f'<line x1="{x}" y1="280" x2="{x - 110}" y2="{py}" stroke="#d6d6de" stroke-width="4"/>'
                            f'<line x1="{x}" y1="280" x2="{x + 110}" y2="{py}" stroke="#d6d6de" stroke-width="4"/>'
                            f'<path d="M{x - 130} {py} h260 q-14 42 -130 42 q-116 0 -130 -42 z" fill="url(#steel)"/>'
                            f'<g transform="translate({x} {py})">{inner}</g>')
    return f"""{shadow(500, 812, 200, 18)}
<path d="M430 800 h140 l-30 -40 h-80 z" fill="url(#metal)"/>
<rect x="485" y="290" width="30" height="480" fill="url(#metal)"/>
<g>{anim(ndy)}{pan(170, left)}</g>
<g>{anim(dy)}{pan(830, right)}</g>
<g><animateTransform attributeName="transform" type="rotate" values="{";".join(f"{a} 500 280" for a in angles)}" begin="{begin}s" dur="{dur}s" {fill}/>
<rect x="160" y="268" width="680" height="24" rx="12" fill="url(#steel)"/>
<circle cx="170" cy="280" r="14" fill="#9a9aa6"/><circle cx="830" cy="280" r="14" fill="#9a9aa6"/></g>
<circle cx="500" cy="280" r="30" fill="url(#metal)" stroke="#fff" stroke-opacity="0.4" stroke-width="4"/>
<circle cx="500" cy="280" r="10" class="fa"/>"""


def rack(leds: int = 8, seed: int = 0) -> str:
    """A server rack at (0,0), 170 wide and 520 tall, blinking LEDs."""
    slots = []
    for j in range(leds):
        y = 40 + j * 58
        slots.append(f'<rect x="18" y="{y}" width="134" height="44" rx="6" fill="#15151b" stroke="#fff" stroke-opacity="0.08"/>'
                     f'<rect x="30" y="{y + 18}" width="70" height="6" rx="3" fill="#2a2a33"/>')
        for k in range(2):
            d = 0.4 + ((j * 7 + k * 3 + seed) % 9) / 10
            slots.append(f'<circle cx="{120 + k * 18}" cy="{y + 22}" r="6" class="{"fa" if (j + k + seed) % 3 else "fa2"}">'
                         f'<animate attributeName="opacity" values="1;0.15;1" begin="{(j + k + seed) % 5 * 0.13:.2f}s" dur="{d:.2f}s" repeatCount="indefinite"/></circle>')
    return (f'{shadow(85, 528, 110, 14)}<rect x="0" y="0" width="170" height="520" rx="12" fill="url(#metal)" '
            f'stroke="#fff" stroke-opacity="0.25" stroke-width="3"/>' + "".join(slots))


def tower(w: float, h: float, lit: bool = False, begin: float = 0) -> str:
    """A skyscraper whose base centre is (0,0); it rises out of the ground at `begin`."""
    body = "url(#steel)" if lit else "url(#metal)"
    wins = "".join(f'<rect x="{-w / 2 + 14 + i * 26}" y="{-h + 30 + j * 40}" width="14" height="22" rx="2" '
                   f'class="{"fa" if lit else "fw"}" opacity="{0.9 if lit else (0.35 if (i + j) % 3 else 0.12)}"/>'
                   for i in range(int((w - 20) // 26)) for j in range(int((h - 50) // 40)))
    inner = (f'<rect x="{-w / 2}" y="{-h}" width="{w}" height="{h}" rx="6" fill="{body}"/>'
             f'<rect x="{-w / 2}" y="{-h}" width="{w * 0.18}" height="{h}" fill="#fff" opacity="0.08"/>{wins}'
             f'<rect x="-3" y="{-h - 40}" width="6" height="40" fill="#9a9aa6"/>')
    return (f'<g><animateTransform attributeName="transform" type="translate" from="0 {h + 60}" to="0 0" '
            f'begin="{begin}s" dur="0.6s" fill="freeze"/>{inner}</g>')


def flame() -> str:
    return ('<path d="M-22 0 q22 90 44 0 z" fill="#ffb03b"><animateTransform attributeName="transform" type="scale" '
            'values="1 1;1 1.35;1 0.9;1 1" dur="0.35s" repeatCount="indefinite"/></path>'
            '<path d="M-11 0 q11 50 22 0 z" fill="#fff6c2"/>')


def rocket() -> str:
    """A small rocket standing on (0,0), about 230 tall."""
    return (f'<g transform="translate(0 -40)">{flame()}</g>'
            '<path d="M-34 -40 q0 -120 34 -190 q34 70 34 190 z" fill="url(#steel)"/>'
            '<path d="M-34 -40 l-30 34 v-60 l30 -40 z M34 -40 l30 34 v-60 l-30 -40 z" class="fa2"/>'
            '<circle cx="0" cy="-140" r="16" fill="url(#screen)" stroke="#fff" stroke-width="4"/>'
            '<path d="M-14 -210 q14 -28 28 0 z" class="fa2"/>')


def bubble() -> str:
    """A soap bubble resting on (0,0), radius 105."""
    return ('<g><animateTransform attributeName="transform" type="scale" values="1 1;1.05 0.96;0.97 1.04;1 1" '
            'dur="1.6s" repeatCount="indefinite"/>'
            '<circle cx="0" cy="-105" r="105" fill="#9fe8ff" fill-opacity="0.16" stroke="#cfefff" stroke-width="5"/>'
            '<path d="M-70 -150 a85 85 0 0 1 60 -48" fill="none" stroke="#fff" stroke-width="12" stroke-linecap="round" opacity="0.8"/>'
            '<path d="M40 -30 a80 80 0 0 0 46 -50" fill="none" class="sa2" stroke-width="8" stroke-linecap="round" opacity="0.6"/></g>')


# 1. Eighty-one billion dollars: the biggest IPO on record ----------------------------------------
rise = chart_pts([10, 12, 11, 16, 15, 22, 21, 30, 34, 33, 44, 52], 0, 120)
save(SLUG, "hook", f"""
{place(120, 110, 1.0, board("$83", draw(path_of(rise), 0.3, 1.4, "nf sa", 10, 'filter="url(#glow)"')
     + appear('<text x="380" y="285" font-size="120" text-anchor="middle" class="display fw">$81.3B</text>', 1.0)))}
{place(215, 800, 0.95, bills(11, 0.4, 0.06))}
{place(785, 800, 0.95, bills(14, 0.6, 0.06))}
{badge(500, 900, "BIGGEST IPO ON RECORD", 1.9)}
""")

# 2. In March 2025, Claude's maker was worth $61.5B ------------------------------------------------
cal = ('<rect x="0" y="0" width="300" height="320" rx="22" fill="url(#paper)"/>'
       '<rect x="0" y="0" width="300" height="96" rx="22" class="fa"/><rect x="0" y="60" width="300" height="36" class="fa"/>'
       '<circle cx="80" cy="-6" r="14" fill="#555"/><circle cx="220" cy="-6" r="14" fill="#555"/>'
       '<text x="150" y="72" font-size="58" text-anchor="middle" font-weight="700" style="fill:#0a0a0a">MARCH</text>'
       '<text x="150" y="250" font-size="120" text-anchor="middle" class="display" style="fill:#16301f">2025</text>')
save(SLUG, "seed", f"""
{shadow(250, 660, 180, 20)}
{pop(250, 480, f'<g transform="translate(-150 -160)">{cal}</g>', 0.2)}
{place(690, 700, 1.25, bills(6, 0.6, 0.08))}
{appear('<text x="690" y="420" font-size="130" text-anchor="middle" class="display fa">$61.5B</text>', 1.3)}
{appear(label(500, 900, "What Claude's maker was worth", 46), 1.8)}
""")

# 3. Then $380B, then $965B --------------------------------------------------------------------
save(SLUG, "climb", f"""
{place(180, 820, 0.95, bills(2, 0.1, 0.05))}
{appear('<text x="180" y="715" font-size="72" text-anchor="middle" class="display fw">$61.5B</text>', 0.3)}
{place(500, 820, 0.95, bills(9, 0.6, 0.08))}
{appear('<text x="500" y="580" font-size="80" text-anchor="middle" class="display fa">$380B</text>', 1.3)}
{place(820, 820, 0.95, bills(25, 1.5, 0.06))}
{appear('<text x="820" y="250" font-size="96" text-anchor="middle" class="display fa2">$965B</text>', 3.1)}
{appear(label(500, 920, "Private funding rounds", 46), 3.4)}
""")

# 4. How do you price a company that has never traded? ----------------------------------------
flat = path_of(chart_pts([0, 0], 0, 1))
q = ('<text x="380" y="380" font-size="220" text-anchor="middle" class="display fa2" filter="url(#glow)">?'
     '<animate attributeName="opacity" values="1;0.35;1" dur="1.1s" repeatCount="indefinite"/></text>')
save(SLUG, "blank", f"""
{place(120, 140, 1.0, board("$ --", f'<path d="{flat}" class="nf sw" stroke-width="5" stroke-dasharray="16 14" opacity="0.4"/>' + appear(q, 0.4), "fw"))}
{appear(label(500, 860, "No price. Never traded.", 50, "fa"), 1.0)}
""")

# 5. Banks collected orders: demand about six times the shares -------------------------------
slip = ('<rect x="-50" y="-32" width="100" height="64" rx="6" fill="url(#paper)"/>'
        '<rect x="-36" y="-18" width="56" height="8" rx="4" fill="#888"/><rect x="-36" y="0" width="72" height="8" rx="4" fill="#bbb"/>')
flying = "".join(
    f'<g opacity="0"><animate attributeName="opacity" values="0;1;1;0" keyTimes="0;0.1;0.8;1" begin="{0.3 + i * 0.45}s" dur="1.3s" repeatCount="indefinite"/>'
    f'<animateMotion path="M{0} {0} Q -120 -120 -340 {120 + i * 30}" begin="{0.3 + i * 0.45}s" dur="1.3s" repeatCount="indefinite" rotate="0"/>'
    f'<g transform="translate(900 {140 + i * 40}) rotate({-15 + i * 9})">{slip}</g></g>' for i in range(4))
bundles = "".join(
    appear(f'<rect x="420" y="{700 - (k + 1) * 92}" width="220" height="86" rx="10" fill="url(#paper)"/>'
           f'<rect x="420" y="{700 - (k + 1) * 92 + 74}" width="220" height="12" rx="4" fill="#c9c3b3"/>'
           f'<rect x="512" y="{700 - (k + 1) * 92}" width="36" height="86" class="fa" opacity="0.8"/>', 0.5 + k * 0.35)
    for k in range(6))
crate = ('<rect x="700" y="606" width="210" height="94" rx="10" fill="#c79a66"/>'
         '<rect x="700" y="606" width="210" height="22" fill="#b08552"/>'
         f'<g transform="translate(805 655) scale(0.5)">{certificate()}</g>')
save(SLUG, "orders", f"""
{shadow(530, 708, 150, 16)}{shadow(805, 708, 130, 16)}
<rect x="30" y="700" width="940" height="16" rx="8" fill="#6b4a32"/>
{place(170, 700, 0.95, banker("fa"))}
{bundles}{crate}{flying}
{appear('<text x="805" y="560" font-size="140" text-anchor="middle" class="display fa2">6x</text>', 2.6)}
{appear(label(530, 790, "Orders", 46, "fa"), 0.8)}
{appear(label(805, 790, "Shares", 46), 0.8)}
""")

# 6. The price jumped above the planned range, to $83 ------------------------------------------
yv = lambda v: 780 - (v - 60) * 21
ticks = "".join(f'<line x1="300" y1="{yv(v)}" x2="{340 if v % 10 == 0 else 325}" y2="{yv(v)}" stroke="#fff" stroke-width="5"/>'
                for v in range(60, 91, 2))
nums = "".join(f'<text x="280" y="{yv(v) + 15}" font-size="44" text-anchor="end" fill="#fff" opacity="0.7">${v}</text>' for v in (60, 90))
save(SLUG, "range", f"""
{shadow(370, 820, 120, 16)}
<rect x="300" y="{yv(91)}" width="140" height="{yv(59) - yv(91)}" rx="24" fill="url(#metal)" stroke="#fff" stroke-opacity="0.3" stroke-width="4"/>
<rect x="300" y="{yv(78)}" width="140" height="{yv(70) - yv(78)}" class="fa2" opacity="0.35"/>
{ticks}{nums}
<text x="280" y="{yv(78) + 15}" font-size="44" text-anchor="end" class="fa2">$78</text>
<text x="280" y="{yv(70) + 15}" font-size="44" text-anchor="end" class="fa2">$70</text>
<g transform="translate(450 {yv(74)})">
  <animateTransform attributeName="transform" type="translate" values="450 {yv(74)};450 {yv(74)};450 {yv(83) - 12};450 {yv(83)}" keyTimes="0;0.3;0.85;1" begin="0.3s" dur="1.8s" fill="freeze"/>
  {price_tag("$83", "fa")}
</g>
{appear(f'<path d="M800 {yv(74)} v-140" class="nf sa" stroke-width="12" stroke-linecap="round"/><path d="M770 {yv(74) - 110} l30 -36 l30 36" class="nf sa" stroke-width="12" stroke-linecap="round" stroke-linejoin="round"/>', 1.0)}
{appear(label(500, 900, "Above the planned range", 50, "fa"), 2.0)}
""")

# 7. Roughly half the big funds that ordered got nothing --------------------------------------
fund = []
for i, x in enumerate((110, 266, 422, 578, 734, 890)):
    got = i % 2 == 0
    fund.append(place(x, 790, 0.64, banker("fa" if got else "fa2", arms_up=True)))
    if got:
        fund.append(f'<g opacity="0">{fade(0.2 + i * 0.12, 0.2)}<animateTransform attributeName="transform" type="translate" '
                    f'from="{x} 100" to="{x} 440" begin="{0.2 + i * 0.12}s" dur="0.45s" fill="freeze"/>{certificate(120, 82)}</g>')
    else:
        fund.append(pop(x, 420, f'<circle r="42" fill="{RED}"/><path d="M-18 -18 L18 18 M18 -18 L-18 18" stroke="#fff" stroke-width="10" stroke-linecap="round"/>', 0.8 + i * 0.1))
save(SLUG, "funds", f"""
{''.join(fund)}
{appear(label(500, 900, "About half got no shares", 52, "fa2"), 1.4)}
""")

# 8. Day one: opened at $111.50, closed at $97.17 ---------------------------------------------
day = chart_pts([83, 83, 83, 111.5, 108, 104, 106, 101, 99, 100, 97.17], 75, 118)
ipo_y = day[0][1]
peak, end = day[3], day[-1]
screen8 = (f'<line x1="{CH[0]}" y1="{ipo_y:.0f}" x2="{CH[2]}" y2="{ipo_y:.0f}" stroke="#fff" stroke-width="4" stroke-dasharray="14 12" opacity="0.5"/>'
           f'<text x="{CH[0] + 10}" y="{ipo_y + 40:.0f}" font-size="34" fill="#fff" opacity="0.7">IPO $83</text>'
           + draw(path_of(day), 0.3, 2.2, "nf sa", 10, 'filter="url(#glow)"')
           + pop(peak[0], peak[1], '<circle r="14" class="fa2"/>', 1.0)
           + appear(f'<text x="{peak[0] + 24:.0f}" y="{peak[1] + 10:.0f}" font-size="44" class="fa2">Open $111.50</text>', 1.1)
           + pop(end[0], end[1], '<circle r="14" class="fa"/>', 2.5))
save(SLUG, "dayone", f"""
{place(63, 120, 1.15, board("$97.17", screen8))}
{appear('<text x="500" y="900" font-size="64" text-anchor="middle" class="display fa">+17% ON DAY ONE</text>', 2.7)}
""")

# 9. $1.8 trillion: America's seventh most valuable company -----------------------------------
hs = (560, 530, 500, 470, 440, 410, 380)
towers = "".join(place(110 + i * 130, 800, 1, tower(110, h, i == 6, 0.1 + i * 0.15)) for i, h in enumerate(hs))
save(SLUG, "towers", f"""
{shadow(500, 808, 470, 18)}
<g>{towers}</g>
{pop(890, 320, '<circle r="46" class="fa"/><text y="18" font-size="54" font-weight="700" text-anchor="middle" style="fill:#0a0a0a">7</text>', 1.4)}
{appear('<text x="500" y="170" font-size="120" text-anchor="middle" class="display fa">$1.8 TRILLION</text>', 1.6)}
{appear(label(500, 900, "Seventh most valuable in the US", 48), 2.0)}
""")

# 10. Nine months: $33B of sales, $104B loss ---------------------------------------------------
save(SLUG, "ledger", f"""
{scale_beam(bills(3, 0.2, 0.08, w=200), bills(10, 0.4, 0.06, color="#c94040", dark="#8c2626", w=200), "0;0;14", 2.2, "freeze")}
{appear('<text x="230" y="900" font-size="56" text-anchor="middle" class="display fa">SALES $33B</text>', 0.4)}
{appear('<text x="770" y="900" font-size="56" text-anchor="middle" class="display" style="fill:#ff6b6b">LOSS $104B</text>', 1.6)}
{pop(500, 160, '<rect x="-150" y="-44" width="300" height="88" rx="20" fill="url(#paper)"/><text y="16" font-size="44" font-weight="700" text-anchor="middle" style="fill:#0a0a0a">9 MONTHS</text>', 0.1)}
""")

# 11. Mostly accounting, but about $900B promised for computing power -------------------------
racks = "".join(place(40 + i * 190, 160 + (i % 2) * 20, 1, rack(8, i)) for i in range(5))
contract = ('<rect x="-230" y="-150" width="460" height="300" rx="14" fill="url(#paper)"/>'
            '<text x="0" y="-80" font-size="36" font-weight="700" text-anchor="middle" style="fill:#555">COMPUTE COMMITMENTS</text>'
            '<text x="0" y="30" font-size="130" text-anchor="middle" class="display" style="fill:#16301f">$900B</text>'
            '<line x1="-170" y1="100" x2="170" y2="100" stroke="#999" stroke-width="3"/>'
            + draw("M-150 92 q30 -40 50 -6 q20 30 40 -10 q20 -30 40 8 q20 20 60 -14", 1.4, 0.8, "nf", 5, 'style="stroke:#1a3d8f"'))
save(SLUG, "compute", f"""
<g opacity="0.85">{racks}</g>
<g><animateTransform attributeName="transform" type="translate" from="500 1200" to="500 560" begin="0.4s" dur="0.7s" fill="freeze"/>
{shadow(0, 170, 240, 20)}<g transform="rotate(-4)">{contract}</g></g>
{appear(label(500, 900, "Promised for computing power", 50, "fa"), 1.8)}
""")

# 12. OpenAI has quietly filed to go public next ------------------------------------------------
lines = "".join(f'<rect x="-170" y="{-120 + k * 44}" width="{340 - (k % 3) * 60}" height="14" rx="7" fill="#c9c3b3"/>' for k in range(7))
doc = (f'<rect x="-210" y="-290" width="420" height="560" rx="16" fill="url(#paper)"/>'
       f'<text x="0" y="-220" font-size="54" font-weight="700" text-anchor="middle" style="fill:#0a0a0a">OpenAI</text>'
       f'<text x="0" y="-168" font-size="30" text-anchor="middle" style="fill:#666">IPO filing</text>{lines}')
stamp = (f'<g transform="rotate(-14)"><rect x="-170" y="-60" width="340" height="120" rx="14" fill="none" style="stroke:{RED}" stroke-width="10"/>'
         f'<text x="0" y="24" font-size="48" font-weight="700" text-anchor="middle" style="fill:{RED}">CONFIDENTIAL</text></g>')
save(SLUG, "openai", f"""
{place(560, 140, 0.55, board("NEXT", '<text x="380" y="420" font-size="260" text-anchor="middle" class="display fa2">?<animate attributeName="opacity" values="1;0.3;1" dur="1.2s" repeatCount="indefinite"/></text>', "fa2", ticker="", exch=""))}
{shadow(290, 790, 230, 20)}
{bob(f'<g transform="translate(290 490)">{doc}</g>', 6, 3.4)}
<g transform="translate(300 560)"><g opacity="0">{fade(0.9, 0.1)}
<animateTransform attributeName="transform" type="scale" values="2.2;0.92;1" keyTimes="0;0.7;1" begin="0.9s" dur="0.35s" fill="freeze"/>{stamp}</g></g>
{appear(label(500, 900, "Debut likely in 2027", 50, "fa2"), 1.7)}
""")

# 13. Once-in-a-generation bet, or peak AI hype? ----------------------------------------------
save(SLUG, "question", f"""
{scale_beam(rocket(), bubble(), "-8;8;-8", 3.2)}
{appear('<text x="200" y="900" font-size="64" text-anchor="middle" class="display fa">BET</text>', 0.4)}
{appear('<text x="800" y="900" font-size="64" text-anchor="middle" class="display fa2">HYPE</text>', 0.8)}
{pop(500, 130, '<text y="50" font-size="170" text-anchor="middle" class="display fw" filter="url(#glow)">?</text>', 1.2)}
""")
