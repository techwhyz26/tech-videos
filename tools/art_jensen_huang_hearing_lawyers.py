"""Illustrations for the 'jensen-huang-hearing-lawyers' video. Run:  python tools/art_jensen_huang_hearing_lawyers.py

Stylised people (no portraits): a suited adviser bust, a standing lawyer with a briefcase, the CEO in a
black leather jacket at the witness table. Buildings (Capitol, courthouse, government offices), the
senators' dais, a crate of AI chips and a referral letter are each drawn once and placed with place().
"""
from artlib import appear, badge, bob, draw, fade, label, pop, save, shadow, waves

SLUG = "jensen-huang-hearing-lawyers"
WOOD = "#7a4f2e"
WOOD_D = "#563620"
GOLD = "#e8c25a"
SKINS = ["#f2c6a0", "#d9a07a", "#a8714f", "#e8b48c", "#c78c64", "#f0d0b0", "#8d5a3b", "#e1ad85"]
HAIRS = ["#2a1d18", "#6b4a32", "#1a1a1a", "#b8b8c0", "#3a2a20", "#d9b46a", "#111", "#7a7a84"]
SUITS = ["#23283a", "#2f2f38", "#1d2b44", "#3a3340", "#263040", "#2b2b30", "#1f3340", "#332a2a"]


def place(x: float, y: float, s: float, inner: str) -> str:
    return f'<g transform="translate({x} {y}) scale({s})">{inner}</g>'


# --- people --------------------------------------------------------------------------------------
def bust(i: int = 0, tie: str = "fa", jacket: bool = False) -> str:
    """Head and shoulders of a seated person; (0,0) = bottom centre of the shoulders, ~250 tall."""
    skin, hair, suit = SKINS[i % 8], HAIRS[i % 8], SUITS[i % 8]
    if jacket:  # black leather jacket over a black tee
        body = ('<path d="M-110 0 q0 -120 110 -128 q110 8 110 128 z" fill="#141416"/>'
                '<path d="M-24 -126 l24 60 l24 -60 z" fill="#2a2a2e"/>'
                '<path d="M-60 -116 l40 70 l-14 66 M60 -116 l-40 70 l14 66" fill="none" stroke="#3c3c44" stroke-width="7"/>'
                '<path d="M-90 -80 q20 -30 50 -40" fill="none" stroke="#fff" stroke-opacity="0.22" stroke-width="8" stroke-linecap="round"/>')
        hair_d = '<path d="M-52 -200 q2 -62 54 -60 q52 2 54 58 q-30 -24 -108 2 z" fill="#c9c9d0"/>'
    else:
        body = (f'<path d="M-110 0 q0 -120 110 -128 q110 8 110 128 z" fill="{suit}"/>'
                '<path d="M-30 -126 l30 70 l30 -70 z" fill="#f4f4f8"/>'
                f'<path d="M-9 -116 h18 l7 70 l-16 22 l-16 -22 z" class="{tie}"/>'
                f'<path d="M-30 -126 l30 70 l-22 40 l-30 -100 z M30 -126 l-30 70 l22 40 l30 -100 z" fill="{suit}" stroke="#000" stroke-opacity="0.35" stroke-width="3"/>'
                '<path d="M-92 -78 q18 -28 46 -38" fill="none" stroke="#fff" stroke-opacity="0.14" stroke-width="8" stroke-linecap="round"/>')
        hair_d = f'<path d="M-52 -196 q2 -66 54 -64 q52 2 54 60 q-34 -26 -108 4 z" fill="{hair}"/>'
    return (f'{body}<rect x="-16" y="-150" width="32" height="30" rx="8" fill="{skin}"/>'
            f'<ellipse cx="0" cy="-192" rx="52" ry="58" fill="{skin}"/>{hair_d}'
            f'<ellipse cx="-20" cy="-210" rx="14" ry="8" fill="#fff" opacity="0.2"/>')


def standing(i: int = 0, tie: str = "fa", case: bool = True) -> str:
    """A standing person in a suit; (0,0) = between the feet, ~560 tall."""
    suit = SUITS[i % 8]
    bc = ('<g transform="translate(70 -230)"><rect x="0" y="0" width="96" height="74" rx="10" fill="#4a2f1c"/>'
          '<rect x="0" y="0" width="96" height="18" rx="8" fill="#5e3c24"/>'
          '<path d="M30 0 v-16 h36 v16" fill="none" stroke="#2e1c10" stroke-width="8"/>'
          f'<rect x="42" y="12" width="12" height="12" rx="3" fill="{GOLD}"/></g>') if case else ""
    return (f'{shadow(0, 6, 110, 16)}'
            f'<rect x="-48" y="-260" width="42" height="262" rx="18" fill="{suit}"/>'
            f'<rect x="6" y="-260" width="42" height="262" rx="18" fill="{suit}"/>'
            '<ellipse cx="-27" cy="0" rx="30" ry="12" fill="#111"/><ellipse cx="27" cy="0" rx="30" ry="12" fill="#111"/>'
            f'<path d="M-62 -250 q-14 60 -4 120" fill="none" stroke="{suit}" stroke-width="34" stroke-linecap="round"/>'
            f'<path d="M62 -250 q14 40 14 30" fill="none" stroke="{suit}" stroke-width="34" stroke-linecap="round"/>'
            f'{bc}{place(0, -230, 0.78, bust(i, tie))}')


def huang() -> str:
    return bust(3, jacket=True)


# --- furniture and places ------------------------------------------------------------------------
def witness_table(name: str = "MR. HUANG", w: float = 560) -> str:
    """Front of the witness table; (0,0) = top centre. A microphone stands on it."""
    return (f'{shadow(0, 210, w * 0.55, 24)}'
            f'<rect x="{-w / 2}" y="0" width="{w}" height="200" rx="10" fill="{WOOD}"/>'
            f'<rect x="{-w / 2}" y="0" width="{w}" height="22" rx="8" fill="#9a6a42"/>'
            f'<rect x="{-w / 2 + 20}" y="40" width="{w - 40}" height="140" rx="8" fill="{WOOD_D}" opacity="0.6"/>'
            f'<rect x="-120" y="-56" width="240" height="56" rx="6" fill="url(#paper)"/>'
            f'<text x="0" y="-16" font-size="32" font-weight="700" text-anchor="middle" style="fill:#111">{name}</text>'
            f'<path d="M150 0 v-20 h40 v20 z" fill="#222"/><path d="M170 -20 q0 -60 -60 -100" fill="none" stroke="#333" stroke-width="9"/>'
            f'<rect x="92" y="-140" width="34" height="46" rx="16" fill="#2c2c32" transform="rotate(-40 109 -117)"/>'
            f'<circle cx="190" cy="-6" r="6" fill="#ff4d4d"><animate attributeName="opacity" values="1;0.3;1" dur="1s" repeatCount="indefinite"/></circle>')


def dais(n: int = 7) -> str:
    """The senators' raised wooden bench with figures behind it; (0,0) = top-left, 900 wide."""
    figs = "".join(place(70 + k * 127, 150, 0.5, bust(k + 1, "fa2")) for k in range(n))
    plates = "".join(f'<rect x="{38 + k * 127}" y="168" width="64" height="20" rx="4" fill="url(#paper)"/>' for k in range(n))
    return (f'{figs}<path d="M0 150 h900 v150 h-900 z" fill="{WOOD}"/>'
            f'<rect x="0" y="150" width="900" height="24" fill="#9a6a42"/>'
            + "".join(f'<rect x="{20 + k * 180}" y="196" width="140" height="86" rx="6" fill="{WOOD_D}" opacity="0.55"/>' for k in range(5))
            + plates)


def columns_building(w: float = 420, h: float = 320, n: int = 6, roof: str = "pediment", text: str = "") -> str:
    """Classical government building; (0,0) = bottom centre."""
    x0 = -w / 2
    cols = "".join(
        f'<rect x="{x0 + 40 + k * (w - 80) / (n - 1) - 14:.0f}" y="{-h + 70}" width="28" height="{h - 110}" fill="url(#steel)"/>'
        for k in range(n))
    top = (f'<path d="M{x0 - 10} {-h + 70} L0 {-h - 30} L{-x0 + 10} {-h + 70} z" fill="url(#steel)"/>'
           f'<path d="M{x0 + 40} {-h + 56} L0 {-h - 10} L{-x0 - 40} {-h + 56} z" fill="#000" opacity="0.12"/>'
           if roof == "pediment" else
           f'<rect x="{x0 - 10}" y="{-h + 30}" width="{w + 20}" height="40" fill="url(#steel)"/>')
    frieze = (f'<text x="0" y="{-h + 64}" font-size="22" font-weight="700" text-anchor="middle" style="fill:#555">{text}</text>'
              if text else "")
    return (f'{shadow(0, 10, w * 0.6, 22)}'
            f'<rect x="{x0}" y="{-h + 60}" width="{w}" height="{h - 60}" fill="#c9c9d2"/>'
            f'<rect x="{x0 + 20}" y="{-h + 70}" width="{w - 40}" height="{h - 110}" fill="#8c8c99"/>'
            f'{cols}{top}{frieze}'
            f'<rect x="{x0 - 20}" y="-40" width="{w + 40}" height="18" fill="#e4e4ea"/>'
            f'<rect x="{x0 - 34}" y="-22" width="{w + 68}" height="22" fill="#d2d2da"/>')


def capitol() -> str:
    """The Capitol: wide wings and a dome; (0,0) = bottom centre, ~560 tall, 760 wide."""
    ribs = "".join(f'<line x1="{-110 + k * 44}" y1="-250" x2="{-110 + k * 44}" y2="-330" stroke="#a9a9b4" stroke-width="10"/>' for k in range(6))
    return (f'{place(-230, 0, 0.7, columns_building(420, 260, 6))}{place(230, 0, 0.7, columns_building(420, 260, 6))}'
            f'{columns_building(300, 260, 5)}'
            f'<rect x="-140" y="-340" width="280" height="90" fill="url(#steel)"/>{ribs}'
            f'<path d="M-130 -340 q0 -150 130 -160 q130 10 130 160 z" fill="url(#steel)"/>'
            f'<path d="M-90 -400 q30 -70 80 -90" fill="none" stroke="#fff" stroke-width="12" opacity="0.6" stroke-linecap="round"/>'
            f'<rect x="-22" y="-540" width="44" height="50" fill="url(#steel)"/><circle cx="0" cy="-552" r="16" fill="#e4e4ea"/>')


def chip(s: float = 1) -> str:
    """An AI accelerator chip on its board; centred on (0,0), 260 wide at s=1."""
    pins = "".join(f'<rect x="{-104 + k * 18}" y="118" width="10" height="16" fill="{GOLD}"/>' for k in range(12))
    return place(0, 0, s, (
        f'<rect x="-130" y="-130" width="260" height="260" rx="18" fill="#1f5c3a"/>'
        f'<rect x="-130" y="-130" width="260" height="260" rx="18" fill="none" stroke="#fff" stroke-opacity="0.2" stroke-width="4"/>'
        f'{pins}<rect x="-80" y="-80" width="160" height="160" rx="10" fill="url(#metal)"/>'
        f'<rect x="-56" y="-56" width="112" height="112" rx="6" fill="#0c0c10"/>'
        f'<rect x="-56" y="-56" width="112" height="112" rx="6" class="fa" opacity="0.25"><animate attributeName="opacity" values="0.1;0.45;0.1" dur="1.4s" repeatCount="indefinite"/></rect>'
        f'<path d="M-50 -48 l40 0" stroke="#fff" stroke-opacity="0.3" stroke-width="6"/>'
        + "".join(f'<rect x="{-118 + (k % 2) * 210}" y="{-100 + (k // 2) * 60}" width="26" height="34" rx="4" fill="#9a9aa6"/>' for k in range(8))))


def crate(open_: bool = True) -> str:
    """A wooden shipping crate with chips inside; (0,0) = bottom centre, 380 wide, 260 tall."""
    inside = "".join(place(-110 + k * 110, -250, 0.32, chip()) for k in range(3)) if open_ else ""
    return (f'{shadow(0, 8, 230, 20)}{inside}'
            f'<rect x="-190" y="-220" width="380" height="220" rx="8" fill="#b88a58"/>'
            + "".join(f'<rect x="-190" y="{-220 + k * 56}" width="380" height="6" fill="#8a6238"/>' for k in range(1, 4))
            + '<rect x="-190" y="-220" width="34" height="220" fill="#9c7040"/><rect x="156" y="-220" width="34" height="220" fill="#9c7040"/>'
            '<path d="M-156 -220 L156 0" stroke="#9c7040" stroke-width="22"/>'
            '<rect x="-100" y="-140" width="200" height="60" rx="6" fill="url(#paper)" transform="rotate(-4)"/>'
            '<text x="0" y="-98" font-size="30" font-weight="700" text-anchor="middle" style="fill:#333" transform="rotate(-4)">SERVERS</text>')


def letter(title: str = "CRIMINAL REFERRAL") -> str:
    """A formal letter; (0,0) = top-left, 360x460."""
    lines = "".join(f'<rect x="40" y="{150 + k * 34}" width="{280 - (k % 3) * 50}" height="12" rx="6" fill="#c9c5ba"/>' for k in range(7))
    return (f'{shadow(180, 470, 200, 18)}<rect x="0" y="0" width="360" height="460" rx="14" fill="url(#paper)"/>'
            f'<circle cx="180" cy="54" r="26" fill="none" stroke="#999" stroke-width="5"/>'
            f'<text x="180" y="122" font-size="30" font-weight="700" text-anchor="middle" style="fill:#222">{title}</text>{lines}')


# 1. Hook: the CEO at the witness table, eight people seated right behind him --------------------
row = "".join(
    pop(110 + k * 112, 470, place(0, 0, 0.5, bust(k, "fa2" if k < 3 else "fa")), 0.5 + k * 0.18)
    for k in range(8))
glow_row = ('<rect x="40" y="250" width="920" height="240" rx="40" class="fa" opacity="0" filter="url(#soft)">'
            '<animate attributeName="opacity" values="0;0.35;0.15;0.35" begin="2s" dur="2s" fill="freeze"/></rect>')
save(SLUG, "hook", f"""
{glow_row}
<rect x="30" y="470" width="940" height="26" rx="10" fill="{WOOD}"/>
{row}
{place(500, 760, 0.85, huang())}
{place(500, 760, 0.85, witness_table())}
{''.join(pop(110 + k * 112, 240, f'<circle r="26" class="fa"/><text y="11" font-size="32" font-weight="700" text-anchor="middle" style="fill:#0a0a0a">{k + 1}</text>', 1.2 + k * 0.08) for k in range(8))}
""")

# 2. The Senate Banking Committee, gavel coming down --------------------------------------------
gavel = ('<g><animateTransform attributeName="transform" type="rotate" values="0 0 0;-35 0 0;0 0 0" keyTimes="0;0.6;1" begin="0.6s" dur="0.7s" repeatCount="3"/>'
         f'<rect x="-14" y="-10" width="160" height="22" rx="10" fill="{WOOD}"/>'
         f'<rect x="120" y="-46" width="60" height="96" rx="14" fill="{WOOD_D}"/><rect x="126" y="-46" width="12" height="96" fill="{GOLD}"/></g>')
save(SLUG, "dais", f"""
{place(50, 120, 1.0, dais())}
<rect x="40" y="420" width="920" height="10" fill="#000" opacity="0.3"/>
{place(780, 286, 0.8, gavel)}
{waves(820, 300, "sa", 3, 20, 140, 1.4, 6, 0.7, 0.9)}
{place(320, 760, 0.6, huang())}
{place(320, 760, 0.6, witness_table())}
{appear(label(500, 510, "SENATE BANKING COMMITTEE", 50, "display fa"), 0.3)}
{appear('<text x="760" y="740" font-size="120" text-anchor="middle" class="display fw">DEC 3</text>', 1.0)}
""")

# 3. Were AI chips slipping into China through Singapore? ---------------------------------------
route = "M190 640 C 350 330, 650 330, 810 560"
save(SLUG, "route", f"""
<path d="M80 690 q80 -50 160 -30 q70 20 110 70 l-20 50 q-120 30 -240 -10 q-30 -40 -10 -80 z" fill="#2e4a3a"/>
<path d="M600 520 q120 -120 300 -110 q80 30 70 140 q-30 140 -170 170 q-150 -10 -200 -200 z" fill="#2e4a3a"/>
{draw(route, 0.4, 1.4, "nf sa2", 10)}
<path d="{route}" class="nf sa2" stroke-width="10" stroke-dasharray="26 20" opacity="0">{fade(1.8, 0.2)}
  <animate attributeName="stroke-dashoffset" from="0" to="-46" dur="0.5s" repeatCount="indefinite"/></path>
<g><animateMotion path="{route}" begin="0.4s" dur="3.2s" repeatCount="indefinite" rotate="0"/>{place(0, 30, 0.55, crate())}</g>
{appear(label(190, 830, "SINGAPORE", 48, "display fw"), 0.3)}
{appear(label(800, 830, "CHINA", 48, "display fa2"), 1.4)}
{pop(500, 210, '<circle r="80" class="fa2"/><text y="50" font-size="150" font-weight="700" text-anchor="middle" style="fill:#0a0a0a">?</text>', 2.2)}
""")

# 4. Three Nvidia staff, who came from the White House, Commerce and Treasury --------------------
whitehouse = (columns_building(420, 240, 4, "flat")
              + '<path d="M-90 -200 q90 -70 180 0 z" fill="url(#steel)"/>'
              + '<rect x="-4" y="-330" width="8" height="70" fill="#ccc"/><rect x="4" y="-330" width="44" height="28" class="fa2"/>')
staff = [(190, whitehouse), (500, columns_building(400, 280, 6, "pediment")), (810, columns_building(400, 260, 8, "flat"))]
save(SLUG, "staff", f"""
{''.join(appear(place(x, 370, 0.6, b), 0.2 + k * 0.4) for k, (x, b) in enumerate(staff))}
{''.join(pop(x, 820, place(0, 0, 0.78, standing(k + 4, "fa2", case=False)), 1.2 + k * 0.3) for k, (x, _) in enumerate(staff))}
{appear(label(500, 900, "White House · Commerce · Treasury", 46, "fa2"), 1.9)}
""")

# 5. The other five are outside lawyers from two firms ------------------------------------------
walk = "".join(
    f'<g transform="translate(-300 0)"><animateTransform attributeName="transform" type="translate" from="-320 0" to="0 0" begin="{0.15 * k}s" dur="1.1s" fill="freeze"/>'
    f'{place(110 + k * 180, 800, 0.82, standing(k, "fa"))}</g>' for k in range(5))
save(SLUG, "lawyers", f"""
<rect x="0" y="805" width="1000" height="10" fill="#fff" opacity="0.08"/>
{walk}
{badge(500, 120, "5 OUTSIDE LAWYERS", 1.4)}
{appear(label(500, 900, "Two law firms", 48), 1.8)}
""")

# 6. One was counsel to Senator Schumer: an expert in congressional probes ----------------------
folders = "".join(
    f'<g opacity="0">{fade(1.0 + k * 0.25, 0.2)}<rect x="{650 + k * 16}" y="{230 - k * 30}" width="260" height="190" rx="12" fill="#d9b46a" stroke="#a88638" stroke-width="3"/>'
    f'<rect x="{650 + k * 16}" y="{210 - k * 30}" width="100" height="30" rx="8" fill="#d9b46a"/></g>' for k in range(3))
save(SLUG, "capitol", f"""
{place(340, 760, 0.72, capitol())}
{folders}
<text x="812" y="270" font-size="28" font-weight="700" text-anchor="middle" style="fill:#3a2a10" opacity="0">{fade(1.8)}INVESTIGATION</text>
{place(780, 800, 0.65, standing(0, "fa"))}
{appear(label(500, 900, "Ex-counsel to Senator Schumer", 46, "fa"), 0.6)}
""")

# 7. Twist: the other four are former federal prosecutors ---------------------------------------
stars = "".join(
    pop(170 + k * 220, 600, f'<circle r="30" fill="{GOLD}"/><path d="M0 -18 l5 12 l13 1 l-10 8 l3 13 l-11 -7 l-11 7 l3 -13 l-10 -8 l13 -1 z" fill="#7a5a10"/>', 1.4 + k * 0.2)
    for k in range(4))
save(SLUG, "prosecutors", f"""
{appear(place(500, 420, 1.0, columns_building(760, 330, 8, "pediment", "UNITED STATES ATTORNEY")), 0.1)}
{''.join(pop(170 + k * 220, 800, place(0, 0, 0.68, standing(k + 1, "fa")), 0.5 + k * 0.18) for k in range(4))}
{stars}
{badge(500, 905, "4 EX-PROSECUTORS", 2.2)}
""")

# 8. One ran the criminal division in the Southern District of New York --------------------------
skyline = "".join(
    f'<rect x="{x}" y="{y}" width="{w}" height="{560 - y}" fill="#2a2f3c"/>'
    + "".join(f'<rect x="{x + 10 + c * 22}" y="{y + 16 + r * 34}" width="12" height="18" fill="{GOLD}" opacity="{0.2 + 0.6 * ((r + c + x) % 3 == 0)}"/>'
              for c in range((w - 14) // 22) for r in range(min(6, (560 - y - 20) // 34)))
    for x, y, w in ((30, 260, 110), (150, 180, 90), (790, 220, 100), (900, 300, 80)))
save(SLUG, "sdny", f"""
{skyline}
{place(470, 720, 0.95, columns_building(560, 420, 7, "pediment", "SOUTHERN DISTRICT OF NEW YORK"))}
{place(840, 790, 0.6, standing(1, "fa"))}
{pop(840, 380, f'<rect x="-110" y="-40" width="220" height="80" rx="16" class="fa2"/><text y="15" font-size="40" font-weight="700" text-anchor="middle" style="fill:#0a0a0a">CHIEF</text>', 1.2)}
{appear(label(500, 900, "Criminal division chief", 48, "fa"), 0.8)}
""")

# 9. Another spent five years as the top federal prosecutor for Northern California --------------
pages = "".join(
    f'<g><rect x="0" y="0" width="230" height="230" rx="16" fill="url(#paper)"/><rect x="0" y="0" width="230" height="60" rx="16" fill="#e24a4a"/>'
    f'<text x="115" y="170" font-size="110" font-weight="700" text-anchor="middle" style="fill:#222">{y}</text>'
    f'<animate attributeName="opacity" values="1;1;0" keyTimes="0;0.8;1" begin="{0.4 + k * 0.45}s" dur="0.45s" fill="freeze"/></g>'
    for k, y in enumerate(("1", "2", "3", "4")))
save(SLUG, "california", f"""
<path d="M120 140 l170 0 l0 260 l230 330 q20 40 -10 70 l-60 20 q-60 -60 -140 -120 q-60 -60 -110 -170 q-50 -110 -80 -390 z" fill="#2e4a3a" stroke="#fff" stroke-opacity="0.2" stroke-width="4"/>
<circle cx="190" cy="420" r="16" class="fa"/>{waves(190, 420, "sa", 3, 10, 110, 1.6, 5, 0.8)}
{place(390, 760, 0.85, columns_building(300, 300, 5, "pediment"))}
<g transform="translate(700 200)"><rect x="0" y="0" width="230" height="230" rx="16" fill="url(#paper)"/><rect x="0" y="0" width="230" height="60" rx="16" fill="#e24a4a"/>
<text x="115" y="170" font-size="110" font-weight="700" text-anchor="middle" style="fill:#222">5</text>{pages}</g>
{appear('<text x="815" y="530" font-size="64" text-anchor="middle" class="display fa">YEARS</text>', 2.2)}
{place(590, 790, 0.6, standing(5, "fa"))}
{appear(label(500, 900, "Top federal prosecutor", 48, "fa"), 0.8)}
""")

# 10. A team that knows how criminal cases get built ---------------------------------------------
pins = [(200, 230), (500, 180), (800, 250), (300, 560), (690, 560)]
strings = "".join(draw(f"M{a[0]} {a[1]} L{b[0]} {b[1]}", 0.6 + k * 0.25, 0.4, "nf", 6, 'stroke="#e24a4a"')
                  for k, (a, b) in enumerate(((pins[0], pins[1]), (pins[1], pins[2]), (pins[0], pins[3]), (pins[1], pins[4]), (pins[3], pins[4]), (pins[2], pins[4]))))
cards = "".join(
    pop(x, y, f'<g transform="rotate({(-1) ** k * 4})"><rect x="-95" y="-70" width="190" height="140" rx="8" fill="url(#paper)"/>'
              + (place(0, 0, 0.38, chip()) if k == 1 else place(-50, 10, 0.25, crate(False)) if k == 3 else
                 "".join(f'<rect x="-70" y="{-44 + j * 26}" width="{140 - j * 20}" height="10" rx="5" fill="#b9b5aa"/>' for j in range(4)))
              + f'<circle cx="0" cy="-62" r="12" fill="#e24a4a"/></g>', 0.2 + k * 0.15)
    for k, (x, y) in enumerate(pins))
save(SLUG, "casefile", f"""
<rect x="60" y="90" width="880" height="620" rx="20" fill="#8a6238"/>
<rect x="80" y="110" width="840" height="580" rx="12" fill="#b88a58"/>
{strings}
{cards}
{appear(label(500, 860, "How criminal cases get built", 52, "fa"), 1.8)}
""")

# 11. Senator Warren will seek a criminal referral to the Justice Department ---------------------
save(SLUG, "referral", f"""
{place(740, 700, 0.85, columns_building(420, 360, 6, "pediment", "DEPARTMENT OF JUSTICE"))}
<g><animateTransform attributeName="transform" type="translate" values="0 0;0 0;40 -10" keyTimes="0;0.6;1" dur="3s" fill="freeze"/>
{place(80, 170, 1.0, letter())}
{draw("M130 580 q20 -40 40 0 q20 40 40 -10 q20 -40 50 0 q15 20 40 -6", 0.8, 0.8, "nf", 6, 'stroke="#1a3a8a"')}
</g>
{draw("M460 420 C 520 330, 560 320, 600 360", 1.6, 0.6, "nf sa", 10)}
{pop(610, 370, '<path d="M-26 -26 L10 0 L-26 26" fill="none" class="sa" stroke-width="10" stroke-linecap="round" stroke-linejoin="round"/>', 2.1)}
{appear(label(500, 880, "Senator Warren's next step", 48, "fa"), 0.5)}
""")

# 12. Huang said he believes computers with Nvidia chips are being smuggled ----------------------
save(SLUG, "smuggled", f"""
<g><animateTransform attributeName="transform" type="translate" values="-60 0;60 0;-60 0" dur="4s" repeatCount="indefinite"/>
{place(500, 470, 1.0, crate())}
</g>
<rect x="160" y="480" width="680" height="34" rx="10" fill="#3c3c44"/>
{''.join(f'<g><animateTransform attributeName="transform" type="rotate" from="0 {x} 530" to="360 {x} 530" dur="1s" repeatCount="indefinite"/><circle cx="{x}" cy="530" r="24" fill="#6a6a76"/><line x1="{x - 16}" y1="530" x2="{x + 16}" y2="530" stroke="#111" stroke-width="6"/></g>' for x in range(200, 840, 110))}
{place(230, 790, 0.6, huang())}
{place(230, 790, 0.6, witness_table())}
{pop(640, 690, '<rect x="-320" y="-80" width="640" height="160" rx="30" fill="#fff"/><path d="M-320 10 l-40 30 l40 10 z" fill="#fff"/>'
     '<text y="-12" font-size="34" font-weight="700" text-anchor="middle" style="fill:#111">“computers are being smuggled</text>'
     '<text y="40" font-size="34" font-weight="700" text-anchor="middle" style="fill:#111">with our chips in it”</text>', 1.0)}
""")

# 13. Smart preparation, or a sign of real trouble? ----------------------------------------------
tilt = '<animateTransform attributeName="transform" type="rotate" values="-10 500 300;10 500 300;-10 500 300" dur="3s" repeatCount="indefinite"/>'
save(SLUG, "scales", f"""
<rect x="488" y="300" width="24" height="420" fill="url(#steel)"/>
<path d="M400 740 h200 l-30 -30 h-140 z" fill="url(#steel)"/>
{shadow(500, 760, 160, 18)}
<g>{tilt}
<rect x="190" y="290" width="620" height="18" rx="9" fill="url(#steel)"/>
<line x1="210" y1="300" x2="150" y2="470" stroke="#ccc" stroke-width="4"/><line x1="210" y1="300" x2="270" y2="470" stroke="#ccc" stroke-width="4"/>
<line x1="790" y1="300" x2="730" y2="470" stroke="#ccc" stroke-width="4"/><line x1="790" y1="300" x2="850" y2="470" stroke="#ccc" stroke-width="4"/>
<path d="M120 470 h180 q-10 60 -90 60 q-80 0 -90 -60 z" fill="{GOLD}"/>
<path d="M700 470 h180 q-10 60 -90 60 q-80 0 -90 -60 z" fill="{GOLD}"/>
{place(200, 470, 0.45, standing(2, "fa", case=True))}
{place(700, 240, 0.5, letter("REFERRAL"))}
</g>
<circle cx="500" cy="290" r="22" fill="{GOLD}"/>
{appear(label(210, 860, "PREPARED", 58, "display fw"), 0.5)}
{appear(label(790, 860, "TROUBLE", 58, "display fa2"), 1.0)}
""")
