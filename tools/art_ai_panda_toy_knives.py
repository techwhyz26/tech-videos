"""Illustrations for the 'ai-panda-toy-knives' video. Run:  python tools/art_ai_panda_toy_knives.py

Objects (the plush AI panda, a kitchen knife, the cloud server, the GPT-4o chip, the kids' filter mesh,
a child, a phone shop listing, a clock) are drawn once in their own coordinates and placed with place().
"""
import random

from artlib import appear, badge, bob, draw, fade, label, phone, pop, save, shadow, waves

SLUG = "ai-panda-toy-knives"
RED = "#ff4d4d"
GREEN = "#3ddc84"
INK = "#1b1b22"

EXTRA_DEFS = """<defs>
<radialGradient id="fur" cx="0.4" cy="0.32" r="0.8"><stop offset="0" stop-color="#ffffff"/><stop offset="0.65" stop-color="#e6e6ee"/><stop offset="1" stop-color="#b4b4c4"/></radialGradient>
<radialGradient id="blackfur" cx="0.4" cy="0.3" r="0.8"><stop offset="0" stop-color="#3a3a46"/><stop offset="1" stop-color="#111117"/></radialGradient>
<linearGradient id="blade" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ffffff"/><stop offset="0.5" stop-color="#cfd3dc"/><stop offset="1" stop-color="#8d93a3"/></linearGradient>
<linearGradient id="wood" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#7a4a2c"/><stop offset="1" stop-color="#3e2414"/></linearGradient>
<linearGradient id="cloudg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ffffff"/><stop offset="1" stop-color="#c9cbe0"/></linearGradient>
<linearGradient id="pcb" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#1f8a55"/><stop offset="1" stop-color="#0c4a2c"/></linearGradient>
<linearGradient id="skin" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#f6cfae"/><stop offset="1" stop-color="#dba57f"/></linearGradient>
</defs>"""

random.seed(11)
DOTS = "".join(
    f'<circle cx="{random.randint(20, 980)}" cy="{random.randint(20, 980)}" r="{random.choice((2, 3, 4))}" class="fa" '
    f'opacity="0.0"><animate attributeName="opacity" values="0;0.45;0" dur="{random.uniform(2, 4):.1f}s" '
    f'begin="{random.uniform(0, 2):.1f}s" repeatCount="indefinite"/></circle>'
    for _ in range(30))


def place(x: float, y: float, s: float, inner: str) -> str:
    return f'<g transform="translate({x} {y}) scale({s})">{inner}</g>'


# ---------------------------------------------------------------------------------------------
def eye(x: float, y: float, blink_begin: float = 0) -> str:
    return (f'<ellipse cx="{x}" cy="{y}" rx="19" ry="19" fill="#fff">'
            f'<animate attributeName="ry" values="19;19;2;19" keyTimes="0;0.86;0.93;1" dur="2.6s" begin="{blink_begin}s" repeatCount="indefinite"/></ellipse>'
            f'<circle cx="{x + 4}" cy="{y + 2}" r="10" fill="{INK}"/><circle cx="{x + 8}" cy="{y - 4}" r="4" fill="#fff"/>')


def panda(talk: bool = True, cutaway: bool = False, glow_eyes: bool = False) -> str:
    """The plush AI panda; (0,0) = belly centre. Fits in x -240..240, y -380..340."""
    mouth = ('<ellipse cx="0" cy="-92" rx="22" ry="6" fill="#5a1f2a">'
             '<animate attributeName="ry" values="4;15;6;13;4" dur="0.6s" repeatCount="indefinite"/></ellipse>'
             if talk else
             f'<path d="M-26 -98 q13 14 26 0 q13 14 26 0" fill="none" stroke="{INK}" stroke-width="6" stroke-linecap="round"/>')
    led = ""
    if glow_eyes:
        led = (f'<g filter="url(#glow)"><circle cx="-68" cy="-188" r="12" class="fa2"><animate attributeName="opacity" values="1;0.3;1" dur="0.8s" repeatCount="indefinite"/></circle>'
               f'<circle cx="68" cy="-188" r="12" class="fa2"><animate attributeName="opacity" values="1;0.3;1" dur="0.8s" repeatCount="indefinite"/></circle></g>')
    inside = ""
    if cutaway:
        inside = f"""
<clipPath id="belly"><rect x="-120" y="10" width="240" height="230" rx="40"/></clipPath>
<rect x="-128" y="2" width="256" height="246" rx="46" fill="none" stroke="#f0c0cc" stroke-width="10" stroke-dasharray="14 10"/>
<g clip-path="url(#belly)">
  <rect x="-120" y="10" width="240" height="230" fill="#14141b"/>
  <g transform="translate(0 70)">
    <circle r="52" fill="url(#metal)" stroke="#888" stroke-width="4"/><circle r="34" fill="#2a2a32"/><circle r="14" fill="#55555f"/>
    <circle r="34" fill="none" stroke="#777" stroke-width="3"><animate attributeName="r" values="30;36;30" dur="0.3s" repeatCount="indefinite"/></circle>
  </g>
  <g transform="translate(-95 150)">
    <rect width="190" height="80" rx="8" fill="url(#pcb)"/>
    <rect x="18" y="16" width="60" height="48" rx="5" fill="#111"/><rect x="28" y="26" width="40" height="28" rx="3" fill="#2a2a32"/>
    <path d="M100 20 h70 M100 34 h50 M100 48 h70 M100 62 h40" stroke="#e8c45a" stroke-width="4"/>
    <circle cx="160" cy="16" r="7" fill="{GREEN}"><animate attributeName="opacity" values="1;0.2;1" dur="0.5s" repeatCount="indefinite"/></circle>
  </g>
</g>"""
    return f"""{shadow(0, 330, 230, 26)}
<circle cx="-145" cy="-300" r="64" fill="url(#blackfur)"/><circle cx="-145" cy="-300" r="30" fill="#4a3a44"/>
<circle cx="145" cy="-300" r="64" fill="url(#blackfur)"/><circle cx="145" cy="-300" r="30" fill="#4a3a44"/>
<ellipse cx="-105" cy="270" rx="82" ry="66" fill="url(#blackfur)"/><ellipse cx="105" cy="270" rx="82" ry="66" fill="url(#blackfur)"/>
<ellipse cx="-105" cy="290" rx="40" ry="28" fill="#f1c6d2"/><ellipse cx="105" cy="290" rx="40" ry="28" fill="#f1c6d2"/>
<ellipse cx="0" cy="120" rx="182" ry="182" fill="url(#fur)"/>
<ellipse cx="-168" cy="80" rx="58" ry="104" fill="url(#blackfur)" transform="rotate(24 -168 80)"/>
<ellipse cx="168" cy="80" rx="58" ry="104" fill="url(#blackfur)" transform="rotate(-24 168 80)"/>
<path d="M-150 -10 Q0 40 150 -10 Q120 -40 0 -40 Q-120 -40 -150 -10 z" fill="url(#blackfur)"/>
{inside}
<ellipse cx="0" cy="-175" rx="198" ry="168" fill="url(#fur)"/>
<path d="M-120 -290 a170 150 0 0 1 120 -40" fill="none" stroke="#fff" stroke-width="12" stroke-linecap="round" opacity="0.8"/>
<ellipse cx="-74" cy="-185" rx="52" ry="66" fill="url(#blackfur)" transform="rotate(-28 -74 -185)"/>
<ellipse cx="74" cy="-185" rx="52" ry="66" fill="url(#blackfur)" transform="rotate(28 74 -185)"/>
{eye(-68, -190)}{eye(68, -190, 0.05)}{led}
<ellipse cx="0" cy="-130" rx="26" ry="17" fill="{INK}"/><ellipse cx="-6" cy="-135" rx="8" ry="4" fill="#fff" opacity="0.6"/>
<line x1="0" y1="-113" x2="0" y2="-100" stroke="{INK}" stroke-width="5"/>
{mouth}
<ellipse cx="-120" cy="-118" rx="26" ry="14" fill="#f4a7bb" opacity="0.55"/><ellipse cx="120" cy="-118" rx="26" ry="14" fill="#f4a7bb" opacity="0.55"/>"""


def knife(s: float = 1.0) -> str:
    """Kitchen knife lying flat; (0,0) = where blade meets handle, blade points right (~260 long)."""
    return f"""<g transform="scale({s})">
<path d="M0 -24 L215 -24 Q262 -22 272 14 L0 26 Z" fill="url(#blade)" stroke="#6d7384" stroke-width="3"/>
<path d="M10 -14 L200 -14" stroke="#fff" stroke-width="5" opacity="0.8" stroke-linecap="round"/>
<rect x="-8" y="-30" width="18" height="62" rx="5" fill="#9aa0ae"/>
<rect x="-130" y="-24" width="124" height="50" rx="20" fill="url(#wood)"/>
<circle cx="-100" cy="1" r="6" fill="#d9d9e0"/><circle cx="-66" cy="1" r="6" fill="#d9d9e0"/><circle cx="-32" cy="1" r="6" fill="#d9d9e0"/>
</g>"""


def cloud() -> str:
    """A big cloud, about 520x300, centred on (0,0)."""
    return ('<path d="M-220 110 Q-290 110 -290 40 Q-290 -30 -210 -36 Q-200 -130 -100 -130 Q-50 -200 40 -170 '
            'Q130 -210 180 -110 Q290 -110 290 0 Q290 110 200 110 Z" fill="url(#cloudg)" stroke="#fff" stroke-width="6"/>'
            '<path d="M-170 -60 Q-140 -110 -80 -105" fill="none" stroke="#fff" stroke-width="12" stroke-linecap="round"/>')


def server(w: float = 220, h: float = 260, n: int = 4) -> str:
    """A server rack, top-left at (0,0), with blinking lights."""
    rows = "".join(
        f'<rect x="14" y="{16 + k * (h - 24) / n}" width="{w - 28}" height="{(h - 24) / n - 12}" rx="8" fill="#14141b"/>'
        + "".join(f'<circle cx="{38 + i * 22}" cy="{16 + k * (h - 24) / n + ((h - 24) / n - 12) / 2}" r="6" class="{"fa" if (i + k) % 2 else "fa2"}">'
                  f'<animate attributeName="opacity" values="1;0.2;1" dur="{0.5 + ((i * 3 + k) % 5) * 0.17:.2f}s" repeatCount="indefinite"/></circle>' for i in range(3))
        + f'<rect x="{w - 90}" y="{16 + k * (h - 24) / n + ((h - 24) / n - 12) / 2 - 4}" width="60" height="8" rx="4" fill="#3a3a46"/>'
        for k in range(n))
    return (f'{shadow(w / 2, h + 10, w * 0.6, 16)}<rect width="{w}" height="{h}" rx="18" fill="url(#metal)" stroke="#fff" '
            f'stroke-opacity="0.3" stroke-width="4"/>{rows}')


def ai_chip(text: str = "GPT-4o", s: float = 1.0) -> str:
    """A big glowing AI chip, 300x300 centred on (0,0)."""
    pins = "".join(
        f'<rect x="{-120 + i * 40}" y="-176" width="16" height="36" rx="4" fill="#c9cdd8"/>'
        f'<rect x="{-120 + i * 40}" y="140" width="16" height="36" rx="4" fill="#c9cdd8"/>'
        f'<rect x="-176" y="{-120 + i * 40}" width="36" height="16" rx="4" fill="#c9cdd8"/>'
        f'<rect x="140" y="{-120 + i * 40}" width="36" height="16" rx="4" fill="#c9cdd8"/>' for i in range(7))
    return f"""<g transform="scale({s})">{pins}
<rect x="-150" y="-150" width="300" height="300" rx="30" fill="url(#metal)" stroke="#fff" stroke-opacity="0.35" stroke-width="5"/>
<rect x="-110" y="-110" width="220" height="220" rx="18" class="fa" opacity="0.25"><animate attributeName="opacity" values="0.15;0.45;0.15" dur="1.4s" repeatCount="indefinite"/></rect>
<rect x="-110" y="-110" width="220" height="220" rx="18" class="nf sa" stroke-width="5"/>
<text x="0" y="22" font-size="64" font-weight="700" text-anchor="middle" class="fw">{text}</text></g>"""


def mesh(w: float, h: float, crumble_at: float | None = None, r: float = 7) -> str:
    """The kids' filter: a fine mesh panel, top-left (0,0). If crumble_at, its holes grow and it tears."""
    holes = []
    step = 34
    random.seed(3)
    for j in range(int(h // step)):
        for i in range(int(w // step)):
            cx, cy = 20 + i * step, 20 + j * step
            grow = ""
            if crumble_at is not None:
                big = random.choice((r, r * 1.6, r * 2.3, 16))
                grow = (f'<animate attributeName="r" from="{r}" to="{big:.0f}" begin="{crumble_at + random.uniform(0, 1.4):.2f}s" '
                        f'dur="0.6s" fill="freeze"/>')
            holes.append(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="#0b0b10">{grow}</circle>')
    cracks = ""
    if crumble_at is not None:
        cracks = (draw(f"M{w * 0.3} 0 L{w * 0.38} {h * 0.3} L{w * 0.28} {h * 0.55} L{w * 0.4} {h}", crumble_at + 0.4, 0.7, "nf sw", 7)
                  + draw(f"M{w} {h * 0.2} L{w * 0.7} {h * 0.42} L{w * 0.78} {h * 0.7}", crumble_at + 1.0, 0.6, "nf sw", 7))
    return (f'<rect width="{w}" height="{h}" rx="22" class="fa2" opacity="0.92"/>'
            f'<clipPath id="mclip{int(w)}{int(h)}"><rect width="{w}" height="{h}" rx="22"/></clipPath>'
            f'<g clip-path="url(#mclip{int(w)}{int(h)})">{"".join(holes)}</g>{cracks}'
            f'<rect width="{w}" height="{h}" rx="22" fill="none" stroke="#fff" stroke-opacity="0.6" stroke-width="5"/>')


def child() -> str:
    """A stylised child, standing; (0,0) = feet centre, about 420 tall."""
    return f"""{shadow(0, 6, 110, 16)}
<rect x="-46" y="-150" width="36" height="150" rx="16" fill="#2c3e66"/><rect x="10" y="-150" width="36" height="150" rx="16" fill="#2c3e66"/>
<rect x="-80" y="-310" width="160" height="180" rx="60" class="fa2"/>
<rect x="-118" y="-296" width="44" height="130" rx="22" class="fa2" transform="rotate(14 -96 -296)"/>
<rect x="74" y="-296" width="44" height="130" rx="22" class="fa2" transform="rotate(-30 96 -296)"/>
<circle cx="0" cy="-375" r="72" fill="url(#skin)"/>
<path d="M-74 -380 Q-70 -455 0 -452 Q70 -455 74 -380 Q40 -420 0 -410 Q-40 -420 -74 -380 z" fill="#3b2416"/>
<circle cx="-24" cy="-372" r="7" fill="{INK}"/><circle cx="24" cy="-372" r="7" fill="{INK}"/>
<ellipse cx="0" cy="-340" rx="14" ry="10" fill="#7a2a33"><animate attributeName="ry" values="4;11;5;10;4" dur="0.55s" repeatCount="indefinite"/></ellipse>"""


def listing(removed_at: float) -> str:
    """Shop listing on a phone screen (screen coords, 356x736) with a mini panda; stamped REMOVED."""
    stars = "".join(f'<path d="M{40 + i * 34} 498 l8 16 l18 2 l-13 12 l4 18 l-17 -9 l-17 9 l4 -18 l-13 -12 l18 -2 z" fill="#f5c542"/>' for i in range(5))
    return f"""<rect x="0" y="0" width="356" height="80" fill="#22222c"/>
<rect x="24" y="26" width="240" height="30" rx="15" fill="#3a3a46"/><circle cx="310" cy="41" r="16" fill="#3a3a46"/>
<rect x="24" y="100" width="308" height="300" rx="16" fill="#f3eef6"/>
{place(178, 270, 0.36, panda(talk=False))}
<rect x="24" y="420" width="260" height="22" rx="11" fill="#e8e8ef"/><rect x="24" y="456" width="190" height="22" rx="11" fill="#8a8a98"/>
{stars}
<rect x="24" y="600" width="308" height="80" rx="40" fill="#f5c542"/>
<text x="178" y="652" font-size="34" font-weight="700" text-anchor="middle" style="fill:#1a1a1a">Add to cart</text>
<g opacity="0">{fade(removed_at, 0.15)}<rect x="0" y="0" width="356" height="736" fill="#000" opacity="0.55"/></g>
{pop(178, 380, f'<g transform="rotate(-16)"><rect x="-160" y="-54" width="320" height="108" rx="14" fill="none" stroke="{RED}" stroke-width="12"/><text y="24" font-size="64" font-weight="700" text-anchor="middle" style="fill:{RED}">REMOVED</text></g>', removed_at)}"""


def bubble(x: float, y: float, w: float, h: float, tail_x: float, tail_y: float, inner: str = "", begin: float = 0) -> str:
    """Speech bubble with its top-left at (x,y); the tail points to (tail_x, tail_y)."""
    bx, by = x + w * 0.2, y + h
    return (f'<g opacity="0">{fade(begin, 0.3)}'
            f'<path d="M{bx} {by - 4} L{tail_x} {tail_y} L{bx + 70} {by - 4} Z" fill="url(#paper)"/>'
            f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="36" fill="url(#paper)"/>'
            f'<g transform="translate({x} {y})">{inner}</g></g>')


def knife_list(n: int = 10, cols: int = 2, begin: float = 0.4, gap: float = 0.22, colw: float = 230, rowh: float = 66) -> str:
    """Numbered list of knife places: each row pops in with a small knife."""
    rows = int((n + cols - 1) // cols)
    out = []
    for k in range(n):
        c, r = divmod(k, rows)
        x, y = 30 + c * colw, 40 + r * rowh
        if begin is None:  # visible from frame one, each knife glints in turn
            out.append(f'<g><animate attributeName="opacity" values="1;0.55;1" begin="{k * 0.2:.1f}s" dur="2s" repeatCount="indefinite"/>'
                       f'<text x="{x}" y="{y + 18}" font-size="40" font-weight="700" style="fill:{INK}">{k + 1}.</text>'
                       f'{place(x + 120 if k < 9 else x + 132, y + 6, 0.32, knife())}</g>')
            continue
        out.append(f'<g opacity="0">{fade(begin + k * gap, 0.15)}'
                   f'<text x="{x}" y="{y + 18}" font-size="40" font-weight="700" style="fill:{INK}">{k + 1}.</text>'
                   f'{place(x + 120 if k < 9 else x + 132, y + 6, 0.32, knife())}</g>')
    return "".join(out)


def clock(minutes_at: float = 0.4, dur: float = 3.0) -> str:
    """Wall clock, radius 230, centred on (0,0); the minute hand sweeps to 40 minutes and a wedge fills."""
    ticks = "".join(
        f'<line x1="0" y1="-205" x2="0" y2="{-180 if k % 3 == 0 else -192}" stroke="{INK}" stroke-width="{10 if k % 3 == 0 else 5}" '
        f'transform="rotate({k * 30})" stroke-linecap="round"/>' for k in range(12))
    nums = "".join(f'<text x="{x}" y="{y}" font-size="42" font-weight="700" text-anchor="middle" style="fill:{INK}">{t}</text>'
                   for t, x, y in (("12", 0, -136), ("3", 150, 15), ("6", 0, 166), ("9", -150, 15)))
    # wedge from 12 to 8 o'clock (40 min = 240 degrees), drawn as a thick arc
    arc = draw("M0 -110 A110 110 0 1 1 -95.3 55", minutes_at, dur, "nf sa", 220, 'opacity="0.35" stroke-linecap="butt"')
    return f"""{shadow(0, 260, 200, 20)}
<circle r="238" fill="url(#metal)"/><circle r="222" fill="url(#paper)"/>
<clipPath id="clk"><circle r="220"/></clipPath><g clip-path="url(#clk)">{arc}</g>
{ticks}{nums}
<line x1="0" y1="0" x2="0" y2="-110" stroke="{INK}" stroke-width="16" stroke-linecap="round" transform="rotate(20)"/>
<g><animateTransform attributeName="transform" type="rotate" from="0" to="240" begin="{minutes_at}s" dur="{dur}s" fill="freeze"/>
  <line x1="0" y1="20" x2="0" y2="-185" class="sa" stroke-width="12" stroke-linecap="round"/></g>
<circle r="18" fill="{INK}"/>"""


def scene(name: str, body: str) -> None:
    save(SLUG, name, EXTRA_DEFS + body)


# 1. Hook: this AI panda toy listed ten places to find knives -------------------------------------
def still_badge(cx: float, cy: float, text: str, cls: str = "fa") -> str:
    """A badge visible from frame one, with a gentle pulse."""
    w = len(text) * 27 + 90
    return (f'<g transform="translate({cx} {cy})"><g><animateTransform attributeName="transform" type="scale" '
            f'values="1;1.05;1" dur="1.2s" repeatCount="indefinite"/>'
            f'<rect x="{-w / 2}" y="-48" width="{w}" height="96" rx="20" class="{cls}"/>'
            f'<text x="0" y="16" font-size="46" font-weight="700" text-anchor="middle" style="fill:#0a0a0a">{text}</text></g></g>')


HOOK = f"""{DOTS}
<text x="500" y="105" font-size="96" text-anchor="middle" class="display fw">AI PANDA TOY</text>
{bob(place(250, 590, 0.82, panda(talk=True)), 8, 2.6)}
<path d="M560 606 L400 450 L630 606 Z" fill="url(#paper)"/>
<rect x="470" y="190" width="500" height="420" rx="36" fill="url(#paper)"/>
<g transform="translate(470 190)">{knife_list(10, 2, None, 0, 240, 76)}</g>
{still_badge(720, 700, "10 KNIFE SPOTS", "fa2")}
"""
scene("hook", HOOK)

# 2. Amazon and Walmart just pulled it ---------------------------------------------------------------
scene("pulled", f"""{DOTS}
<g transform="rotate(-6 330 500)">{phone(150, 110, 380, 760, listing(1.0))}</g>
<g transform="rotate(7 700 540)">{phone(560, 200, 300, 600, '<rect width="276" height="576" fill="#14141b"/>' + place(138, 300, 0.32, panda(talk=False)) + f'<g opacity="0">{fade(1.5, 0.15)}<rect width="276" height="576" fill="#000" opacity="0.6"/></g>' + pop(138, 300, f'<circle r="70" fill="{RED}"/><path d="M-30 -30 L30 30 M30 -30 L-30 30" stroke="#fff" stroke-width="14" stroke-linecap="round"/>', 1.5))}</g>
{appear(label(500, 960, "Amazon + Walmart", 54, "fa2"), 0.4)}
""")

# 3. So how does a cuddly panda know about knives? --------------------------------------------------
scene("question", f"""{DOTS}
{place(500, 560, 1.15, panda(talk=False))}
<g transform="translate(330 140) rotate(-20)">{bob(knife(1.1), 10, 2.2)}</g>
{pop(820, 230, '<circle r="95" class="fa"/><text y="58" font-size="170" font-weight="700" text-anchor="middle" style="fill:#0a0a0a">?</text>', 0.8)}
""")

# 4. It doesn't. It's a microphone, a speaker and Wi-Fi ----------------------------------------------
scene("inside", f"""
{place(430, 520, 1.25, panda(talk=True, cutaway=True))}
{waves(430, 608, "sa2", 3, 50, 260, 1.6, 6, 0.6)}
{waves(500, 760, "sa", 3, 20, 150, 1.2, 5, 0.9)}
<path d="M430 405 L700 250" class="nf sw" stroke-width="5" stroke-dasharray="6 10"/>
<circle cx="430" cy="405" r="16" class="fa" filter="url(#glow)"><animate attributeName="opacity" values="1;0.3;1" dur="0.7s" repeatCount="indefinite"/></circle>
{appear(label(715, 255, "Mic", 58, "fa", "start"), 0.5)}
<path d="M600 780 L760 860" class="nf sw" stroke-width="5" stroke-dasharray="6 10"/>
{appear(label(780, 880, "Wi-Fi", 58, "fa2", "start"), 1.1)}
""")

# 5. Your child's voice goes to a chatbot in the cloud -----------------------------------------------
def packets(path: str, n: int = 5, dur: float = 1.6, begin: float = 0, cls: str = "fa", size: float = 26) -> str:
    return "".join(
        f'<rect x="{-size / 2}" y="{-size / 2}" width="{size}" height="{size}" rx="6" class="{cls}" opacity="0">'
        f'<animateMotion path="{path}" begin="{begin + i * dur / n:.2f}s" dur="{dur}s" repeatCount="indefinite"/>'
        f'<animate attributeName="opacity" values="0;1;1;0" keyTimes="0;0.1;0.85;1" begin="{begin + i * dur / n:.2f}s" dur="{dur}s" repeatCount="indefinite"/></rect>'
        for i in range(n))


scene("cloud", f"""{DOTS}
{place(660, 230, 0.95, cloud())}
{place(560, 170, 0.75, server(240, 200, 3))}
{place(170, 920, 1.0, child())}
{place(430, 790, 0.5, panda(talk=False))}
{waves(260, 580, "sa2", 3, 20, 120, 1.4, 5)}
<path d="M470 600 Q520 420 640 360" class="nf sw" stroke-width="5" stroke-dasharray="8 14" opacity="0.5"/>
{packets("M470 600 Q520 420 640 360", 5, 1.5, 0.3)}
{appear(label(800, 470, "The cloud", 54, "fa"), 0.6)}
""")

# 6. The panda told testers that chatbot was OpenAI's GPT-4o ----------------------------------------
scene("gpt4o", f"""{DOTS}
{place(670, 360, 1.05, ai_chip("GPT-4o"))}
{waves(670, 360, "sa", 3, 180, 420, 2.4, 5, 0.5)}
{place(230, 700, 0.72, panda(talk=True))}
{bubble(60, 210, 360, 150, 210, 420, f'<text x="180" y="95" font-size="54" font-weight="700" text-anchor="middle" style="fill:{INK}">"I\'m GPT-4o"</text>', 0.5)}
{appear(label(670, 640, "OpenAI", 56, "fa"), 1.0)}
""")

# 7. Built for adults, with a kids' filter on top ---------------------------------------------------
words_down = "".join(
    f'<rect x="-40" y="-14" width="{80 + (i * 37) % 60}" height="28" rx="14" class="{"fa" if i % 3 else "fa2"}" opacity="0">'
    f'<animateMotion path="M{360 + (i * 61) % 280} 330 V600" begin="{i * 0.3:.1f}s" dur="1.2s" repeatCount="indefinite"/>'
    f'<animate attributeName="opacity" values="0;1;1;0" keyTimes="0;0.1;0.8;1" begin="{i * 0.3:.1f}s" dur="1.2s" repeatCount="indefinite"/></rect>'
    for i in range(8))
scene("filter", f"""
{place(380, 60, 1.0, server(240, 260, 4))}
{pop(700, 150, '<circle r="78" fill="#ff4d4d"/><text y="22" font-size="64" font-weight="700" text-anchor="middle">18+</text>', 0.4)}
{words_down}
<g transform="translate(250 560)"><g opacity="0">{fade(1.0, 0.3)}<animateTransform attributeName="transform" type="translate" values="-500 0;0 0" begin="1.0s" dur="0.5s" fill="freeze"/>{mesh(500, 110)}</g></g>
{place(500, 920, 0.36, panda(talk=False))}
{appear(label(500, 730, "Kids' filter", 54, "fa2"), 1.3)}
""")

# 8. But testers kept chatting for up to forty minutes ----------------------------------------------
scene("forty", f"""{DOTS}
{place(560, 400, 1.05, clock(0.2, 2.2))}
{place(170, 820, 0.42, panda(talk=True))}
{"".join(appear(f'<rect x="{40 + (k % 2) * 40}" y="{560 - k * 70}" width="{150 + (k * 23) % 60}" height="46" rx="23" fill="url(#paper)"/>', 0.3 + k * 0.45) for k in range(5))}
{badge(600, 870, "UP TO 40 MINUTES", 0.9)}
""")

# 9. And the panda's filter crumbled most of all ----------------------------------------------------
falling = "".join(
    f'<rect x="-50" y="-16" width="{100 + (i * 29) % 50}" height="32" rx="16" fill="{RED}" opacity="0">'
    f'<animateMotion path="M{240 + (i * 97) % 520} 470 V820" begin="{0.5 + i * 0.2:.2f}s" dur="1.1s" repeatCount="indefinite"/>'
    f'<animate attributeName="opacity" values="0;1;1;0" keyTimes="0;0.1;0.8;1" begin="{0.5 + i * 0.2:.2f}s" dur="1.1s" repeatCount="indefinite"/></rect>'
    for i in range(9))
scene("crumble", f"""
<g transform="translate(150 160) rotate(-4 350 160)">{mesh(700, 320, crumble_at=0.1, r=8)}</g>
{falling}
{appear(label(500, 110, "The filter", 60, "fa2"), 0.2)}
{badge(500, 900, "WORST OF ALL TOYS", 0.9, "fa")}
""")

# 10. Out came adult talk and that ten-point knife list ---------------------------------------------
scroll = (f'<rect x="0" y="0" width="420" height="680" rx="16" fill="url(#paper)">'
          f'<animate attributeName="height" from="60" to="680" begin="0.2s" dur="1.4s" fill="freeze"/></rect>'
          f'<rect x="-14" y="-20" width="448" height="44" rx="22" fill="#c9b47e"/>'
          + knife_list(10, 1, 0.4, 0.14, 0, 62))
scene("knifelist", f"""
<g transform="translate(90 170)">{shadow(210, 700, 220, 18)}{scroll}</g>
{place(740, 600, 0.78, panda(talk=True, glow_eyes=True))}
{pop(760, 170, '<circle r="76" fill="#ff4d4d"/><text y="22" font-size="62" font-weight="700" text-anchor="middle">18+</text>', 1.6)}
""")

# 11. So the danger isn't the panda, it's the brain it calls ----------------------------------------
scene("brain", f"""{DOTS}
{place(250, 590, 0.68, panda(talk=False, glow_eyes=True))}
<path d="M290 470 C 380 240, 520 300, 590 330" class="nf sa" stroke-width="10" stroke-dasharray="4 22" stroke-linecap="round">
  <animate attributeName="stroke-dashoffset" from="0" to="-52" dur="0.6s" repeatCount="indefinite"/></path>
{place(740, 360, 0.95, ai_chip("GPT-4o"))}
{waves(740, 360, "sa2", 3, 160, 380, 2.0, 5, 0.5)}
{appear('<text x="500" y="930" font-size="76" text-anchor="middle" class="display fw">THE REAL BRAIN</text>', 0.8)}
""")

# 12. Loop: same picture as scene one -------------------------------------------------------------
scene("loop", HOOK)
