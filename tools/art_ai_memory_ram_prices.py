"""Illustrations for the 'ai-memory-ram-prices' video. Run:  python tools/art_ai_memory_ram_prices.py

Objects (RAM stick, HBM tower, AI chip package, silicon wafer, server rack, laptop, chip factory) are
drawn once in their own coordinates and placed with place(), so every scene reuses the same world.
"""
import math

from artlib import appear, badge, bob, draw, fade, label, phone, pop, save, shadow, waves

SLUG = "ai-memory-ram-prices"
GOLD = "#e8b84a"
RED = "#ff4d4d"
GREEN = "#3ddc84"
PCB = "#1f6a47"


def place(x: float, y: float, s: float, inner: str) -> str:
    return f'<g transform="translate({x} {y}) scale({s})">{inner}</g>'


# ---------------------------------------------------------------------------------------------
# RAM stick: 640 x 170 at (0,0)
RAM_W, RAM_H = 640, 170


def ram_stick(uid: str, grey: bool = False) -> str:
    chips = "".join(
        f'<rect x="{28 + i * 75}" y="26" width="60" height="78" rx="5" fill="url(#metal)"/>'
        f'<rect x="{32 + i * 75}" y="30" width="52" height="6" rx="3" fill="#fff" opacity="0.15"/>'
        f'<circle cx="{38 + i * 75}" cy="96" r="3" fill="#fff" opacity="0.3"/>'
        for i in range(8))
    pins = "".join(f'<rect x="{18 + i * 12.4:.1f}" y="140" width="8" height="26" rx="2" fill="{GOLD}"/>'
                   for i in range(49) if not 22 <= i <= 23)
    body = "#55555f" if grey else f"url(#{uid}pcb)"
    return f"""<defs><linearGradient id="{uid}pcb" x1="0" y1="0" x2="0" y2="1">
<stop offset="0" stop-color="#2a8a5d"/><stop offset="1" stop-color="{PCB}"/></linearGradient></defs>
<rect x="0" y="0" width="{RAM_W}" height="{RAM_H}" rx="10" fill="{body}" stroke="#fff" stroke-opacity="0.25" stroke-width="3"/>
<rect x="8" y="6" width="{RAM_W - 16}" height="8" rx="4" fill="#fff" opacity="0.12"/>
{chips}{pins}
<rect x="{18 + 22 * 12.4:.0f}" y="138" width="22" height="34" class="fb"/>
<circle cx="-2" cy="80" r="14" class="fb"/><circle cx="{RAM_W + 2}" cy="80" r="14" class="fb"/>
<rect x="420" y="112" width="120" height="18" rx="3" fill="#fff" opacity="0.85"/>"""


# ---------------------------------------------------------------------------------------------
# Isometric silicon die / HBM tower
C30, S30 = math.cos(math.pi / 6), 0.5


def slab(cx: float, cy: float, hw: float, hd: float, h: float, top: str, left: str, right: str,
         extra: str = "") -> str:
    """A box whose top-face centre is at (cx, cy); its sides hang down by h."""
    def p(sx, sy, dz=0):
        return (cx + sx * hw * C30 - sy * hd * C30, cy + sx * hw * S30 + sy * hd * S30 + dz)
    pts = lambda ps: " ".join(f"{a:.1f},{b:.1f}" for a, b in ps)
    t = [p(1, 1), p(1, -1), p(-1, -1), p(-1, 1)]
    r = [p(1, -1), p(1, 1), p(1, 1, h), p(1, -1, h)]
    l_ = [p(-1, 1), p(1, 1), p(1, 1, h), p(-1, 1, h)]
    return (f'<polygon points="{pts(r)}" fill="{right}"/><polygon points="{pts(l_)}" fill="{left}"/>'
            f'<polygon points="{pts(t)}" fill="{top}" {extra}/>')


DIE_HW, DIE_HD, DIE_H = 125, 95, 28


def hbm_tower(n: int = 12, begin: float | None = None, step: float = 0.12, vias: bool = True) -> str:
    """An HBM stack drawn with its base at (0,0): a logic base die plus n thin memory dies."""
    out = [shadow(0, 40, 260, 30),
           slab(0, 0, DIE_HW + 14, DIE_HD + 14, 30, "#3d3f52", "#2a2b38", "#1e1f29")]
    for i in range(n):
        y = -(i + 1) * DIE_H
        piece = (slab(0, y, DIE_HW, DIE_HD, DIE_H - 4, "url(#steel)", "#7d8199", "#5a5d73")
                 + slab(0, y + DIE_H - 4, DIE_HW, DIE_HD, 4, "none", "#e0b24a", "#b88a2a"))
        if begin is None:
            out.append(piece)
        else:
            b = begin + i * step
            out.append(f'<g opacity="0">{fade(b, 0.15)}<animateTransform attributeName="transform" '
                       f'type="translate" values="0 -160;0 0" begin="{b}s" dur="0.3s" fill="freeze"/>{piece}</g>')
    if vias:
        top_y = -n * DIE_H
        dots = []
        for a in range(-3, 4):
            for b in range(-2, 3):
                x = a * 38 * C30 - b * 40 * C30
                y = top_y + a * 38 * S30 + b * 40 * S30
                dots.append(f'<ellipse cx="{x:.1f}" cy="{y:.1f}" rx="7" ry="4" fill="{GOLD}"/>')
        d = "".join(dots)
        out.append(d if begin is None else appear(d, begin + n * step + 0.1))
    return "".join(out)


# ---------------------------------------------------------------------------------------------
# AI chip package, top view: 800 x 560 at (0,0); big GPU die in the middle, 4 HBM stacks each side
PKG_W, PKG_H = 800, 560
HBM_SLOTS = [(x, 70 + j * 108) for x in (70, 610) for j in range(4)]


def hbm_top(x: float, y: float) -> str:
    return (f'<rect x="{x}" y="{y}" width="120" height="96" rx="6" fill="#2b2c38" stroke="#fff" stroke-opacity="0.2" stroke-width="2"/>'
            f'<rect x="{x + 8}" y="{y + 8}" width="104" height="80" rx="4" fill="url(#steel)" opacity="0.85"/>'
            f'<rect x="{x + 14}" y="{y + 14}" width="40" height="8" rx="4" fill="#fff" opacity="0.6"/>')


def gpu(glow_hbm: bool = False, begin: float = 0.4) -> str:
    caps = "".join(f'<rect x="{30 + i * 52}" y="{y}" width="22" height="12" rx="3" fill="#c9a56a"/>'
                   for i in range(15) for y in (18, PKG_H - 30))
    hbm = "".join(hbm_top(x, y) for x, y in HBM_SLOTS)
    glow = ""
    if glow_hbm:
        glow = "".join(
            f'<rect x="{x - 8}" y="{y - 8}" width="136" height="112" rx="10" class="nf sa2" stroke-width="7" opacity="0" filter="url(#glow)">'
            f'<animate attributeName="opacity" values="0;1;0.4;1" begin="{begin + k * 0.08:.2f}s" dur="1s" fill="freeze"/></rect>'
            for k, (x, y) in enumerate(HBM_SLOTS))
    return f"""{shadow(PKG_W / 2, PKG_H + 26, PKG_W * 0.55, 26)}
<rect x="0" y="0" width="{PKG_W}" height="{PKG_H}" rx="24" fill="#24533f" stroke="#fff" stroke-opacity="0.25" stroke-width="4"/>
<rect x="6" y="6" width="{PKG_W - 12}" height="10" rx="5" fill="#fff" opacity="0.1"/>
{caps}
<rect x="50" y="50" width="{PKG_W - 100}" height="{PKG_H - 100}" rx="12" fill="#8a8c99"/>
<rect x="210" y="70" width="380" height="420" rx="10" fill="url(#metal)" stroke="#fff" stroke-opacity="0.3" stroke-width="3"/>
<path d="M230 90 L330 90 L240 380 Z" fill="#fff" opacity="0.08"/>
<text x="400" y="296" font-size="44" text-anchor="middle" font-weight="700" fill="#fff" opacity="0.45">AI CHIP</text>
{hbm}{glow}"""


# ---------------------------------------------------------------------------------------------
# Silicon wafer centred at (0,0), radius 300
WAFER_R = 300
CELL = 54


def wafer_cells():
    cells = []
    n = int(WAFER_R // CELL) + 1
    for i in range(-n, n):
        for j in range(-n, n):
            x, y = i * CELL, j * CELL
            if all(math.hypot(x + dx, y + dy) < WAFER_R - 14 for dx in (0, CELL) for dy in (0, CELL)):
                cells.append((x, y))
    return cells


CELLS = wafer_cells()


def wafer(uid: str, spin: bool = True) -> str:
    grid = "".join(f'<rect x="{x + 3}" y="{y + 3}" width="{CELL - 6}" height="{CELL - 6}" rx="3" fill="#fff" opacity="0.13"/>'
                   for x, y in CELLS)
    rot = ('<animateTransform attributeName="transform" type="rotate" from="0" to="360" dur="24s" repeatCount="indefinite"/>'
           if spin else "")
    return f"""<defs><radialGradient id="{uid}wf" cx="0.35" cy="0.3" r="0.9">
<stop offset="0" stop-color="#d9dbe8"/><stop offset="0.45" stop-color="#8f86c9"/><stop offset="0.75" stop-color="#4f6fa8"/><stop offset="1" stop-color="#2d2f48"/></radialGradient></defs>
{shadow(0, WAFER_R + 30, WAFER_R * 0.9, 26)}
<g>{rot}
<circle r="{WAFER_R}" fill="url(#{uid}wf)" stroke="#fff" stroke-opacity="0.4" stroke-width="4"/>
<path d="M-14 {WAFER_R - 2} a14 14 0 0 1 28 0" class="fb"/>
{grid}
</g>
<ellipse cx="-110" cy="-150" rx="120" ry="40" fill="#fff" opacity="0.12" transform="rotate(-35 -110 -150)"/>"""


# ---------------------------------------------------------------------------------------------
def server_rack(begin: float = 0) -> str:
    """A data-centre rack at (0,0), 220 x 560."""
    units = []
    for k in range(9):
        y = 30 + k * 58
        leds = "".join(
            f'<circle cx="{150 + i * 18}" cy="{y + 24}" r="5" fill="{GREEN if (i + k) % 3 else "#7fd0ff"}">'
            f'<animate attributeName="opacity" values="1;0.2;1" begin="{begin + ((i * 7 + k * 3) % 10) * 0.07:.2f}s" '
            f'dur="{0.5 + ((i + k) % 4) * 0.15:.2f}s" repeatCount="indefinite"/></circle>' for i in range(3))
        units.append(f'<rect x="16" y="{y}" width="188" height="48" rx="6" fill="#16161c"/>'
                     + "".join(f'<rect x="{28 + i * 14}" y="{y + 12}" width="8" height="24" rx="2" fill="#33333d"/>' for i in range(7))
                     + leds)
    return (f'{shadow(110, 572, 150, 20)}<rect x="0" y="0" width="220" height="566" rx="14" fill="url(#metal)" '
            f'stroke="#fff" stroke-opacity="0.25" stroke-width="3"/>' + "".join(units))


def laptop(screen: str = "") -> str:
    """A laptop at (0,0): screen 420 x 270, base below."""
    return (f'{shadow(210, 330, 280, 18)}'
            f'<rect x="0" y="0" width="420" height="270" rx="18" fill="url(#metal)" stroke="#fff" stroke-opacity="0.3" stroke-width="4"/>'
            f'<rect x="16" y="16" width="388" height="238" rx="8" fill="url(#screen)"/>'
            f'<g transform="translate(16 16)">{screen}</g>'
            f'<path d="M-50 270 h520 l-30 44 h-460 z" fill="url(#steel)"/>'
            f'<rect x="160" y="274" width="100" height="10" rx="5" fill="#8f8f9a"/>')


def fab(build: float | None = None) -> str:
    """A chip factory at (0,0) = ground left, about 760 wide and 420 tall. `build` animates it rising."""
    windows = "".join(f'<rect x="{60 + i * 92}" y="{-230 + j * 80}" width="60" height="40" rx="6" fill="#9bd3ff" opacity="0.55"/>'
                      for i in range(7) for j in range(2))
    body = (f'<rect x="20" y="-300" width="680" height="300" rx="10" fill="url(#steel)"/>'
            f'<rect x="20" y="-300" width="680" height="26" rx="10" fill="#9a9aa8"/>'
            f'{windows}'
            f'<rect x="80" y="-360" width="120" height="60" rx="6" fill="#c9c9d4"/>'
            f'<rect x="480" y="-380" width="160" height="80" rx="6" fill="#c9c9d4"/>'
            + "".join(f'<rect x="{500 + i * 40}" y="-370" width="24" height="60" rx="4" fill="#8f8f9a"/>' for i in range(3))
            + f'<rect x="320" y="-90" width="90" height="90" rx="4" fill="#55555f"/>')
    if build is not None:
        body = (f'<defs><clipPath id="fabclip"><rect x="0" y="-420" width="760" height="420">'
                f'<animate attributeName="y" values="0;-420" begin="{build}s" dur="2.4s" fill="freeze"/>'
                f'<animate attributeName="height" values="0;420" begin="{build}s" dur="2.4s" fill="freeze"/></rect></clipPath></defs>'
                f'<g clip-path="url(#fabclip)">{body}</g>'
                + "".join(f'<path d="M{x} 0 V-300 M{x - 46} -300 V0 M{x - 46} 0 L{x} -100 L{x - 46} -200 L{x} -300" '
                          f'stroke="{GOLD}" stroke-width="5" fill="none" opacity="0.7"/>' for x in (66, 400, 700)))
    return f'{shadow(360, 6, 420, 22)}{body}'


def crane(swing: bool = True) -> str:
    """A tower crane with its base at (0,0), mast 620 tall."""
    lattice = "".join(f'<path d="M-22 {-y} L22 {-y - 40} M22 {-y} L-22 {-y - 40}" stroke="{GOLD}" stroke-width="4"/>'
                      for y in range(0, 600, 40))
    anim = ('<animateTransform attributeName="transform" type="translate" values="0 0;-120 0;0 0" dur="5s" repeatCount="indefinite"/>'
            if swing else "")
    return f"""{shadow(0, 6, 80, 14)}
<rect x="-26" y="-620" width="52" height="620" fill="none" stroke="{GOLD}" stroke-width="8"/>{lattice}
<rect x="-300" y="-650" width="520" height="34" fill="{GOLD}"/>
<rect x="-300" y="-650" width="520" height="34" fill="none" stroke="#000" stroke-opacity="0.25" stroke-width="3"/>
<rect x="160" y="-640" width="70" height="70" fill="#55555f"/>
<rect x="-20" y="-700" width="40" height="50" fill="{GOLD}"/>
<g>{anim}
<line x1="-240" y1="-616" x2="-240" y2="-380" stroke="#ddd" stroke-width="4"/>
<rect x="-300" y="-380" width="120" height="40" rx="4" fill="#8a8c99"/></g>"""


def price_tag(text: str, cls: str = "fa") -> str:
    """A hanging price tag drawn around (0,0) at its string hole."""
    return (f'<path d="M0 -70 L0 -10" stroke="#ddd" stroke-width="4"/>'
            f'<path d="M-120 20 L-60 -30 H230 V110 H-60 Z" fill="url(#paper)" stroke="#000" stroke-opacity="0.2" stroke-width="3" transform="translate(-20 0)"/>'
            f'<circle cx="-110" cy="40" r="10" fill="#555" transform="translate(-20 0)"/>'
            f'<text x="80" y="70" font-size="72" font-weight="700" text-anchor="middle" style="fill:#111">{text}</text>')


def arrow_path(d: str, begin: float, cls: str = "sa", width: float = 10) -> str:
    return draw(d, begin, 0.5, f"nf {cls}", width)


# =============================================================================================
# 1. A pair of RAM sticks: under $100 -> over $400 -------------------------------------------
tag_old = ('<g>' + price_tag("$99") + '<line x1="-60" y1="45" x2="120" y2="45" stroke="#ff4d4d" stroke-width="12" '
           'stroke-linecap="round" pathLength="1" stroke-dasharray="1" stroke-dashoffset="1">'
           '<animate attributeName="stroke-dashoffset" from="1" to="0" begin="1.0s" dur="0.3s" fill="freeze"/></line>'
           '<animate attributeName="opacity" from="1" to="0" begin="1.5s" dur="0.2s" fill="freeze"/></g>')
save(SLUG, "price", f"""
{shadow(500, 560, 360, 26)}
{place(210, 400, 0.95, ram_stick("a1"))}
{place(130, 300, 0.95, ram_stick("a2"))}
<g transform="translate(560 140)">
  <g><animateTransform attributeName="transform" type="rotate" values="-6;6;-6" dur="2.4s" repeatCount="indefinite"/>
  {tag_old}
  <g opacity="0">{fade(1.6, 0.1)}<animateTransform attributeName="transform" type="scale" values="0.4;1.15;1" begin="1.6s" dur="0.4s" fill="freeze"/>{price_tag("$400+")}</g>
  </g>
</g>
{appear('<text x="500" y="760" font-size="150" text-anchor="middle" class="display fa">x4</text>', 2.0)}
{appear(label(500, 900, "Two sticks of RAM, since early 2025", 46), 0.4)}
""")

# 2. So where did all the memory go? (sticks lift off an empty shelf) -----------------------------
fly = "".join(
    f'<g>{place(x, 0, 0.42, ram_stick(f"b{i}"))}'
    f'<animateTransform attributeName="transform" type="translate" values="0 {y};0 {y};{dx} -260" keyTimes="0;0.2;1" '
    f'begin="{i * 0.1:.1f}s" dur="1.0s" fill="freeze"/>'
    f'<animate attributeName="opacity" values="1;1;0" keyTimes="0;0.6;1" begin="{i * 0.1:.1f}s" dur="1.0s" fill="freeze"/></g>'
    for i, (x, y, dx) in enumerate([(90, 430, 260), (380, 430, 120), (670, 430, -40), (90, 650, 300), (380, 650, 160), (670, 650, 20)]))
save(SLUG, "empty", f"""
<rect x="60" y="300" width="880" height="560" rx="18" fill="#3a2a20"/>
<rect x="80" y="320" width="840" height="520" rx="10" fill="#241a14"/>
<rect x="60" y="510" width="880" height="26" fill="#6b4a32"/><rect x="60" y="730" width="880" height="26" fill="#6b4a32"/>
{''.join(f'<rect x="{110 + i * 290}" y="{y}" width="200" height="40" rx="6" fill="url(#paper)" opacity="0.9"/>' for i in range(3) for y in (540, 760))}
{''.join(f'<text x="{210 + i * 290}" y="{y + 30}" font-size="28" text-anchor="middle" style="fill:#c00">SOLD OUT</text>' for i in range(3) for y in (540, 760))}
{fly}
{pop(500, 170, '<circle r="100" class="fa2"/><text y="62" font-size="190" font-weight="700" text-anchor="middle" style="fill:#0a0a0a">?</text>', 0.7)}
""")

# 3. Into AI: data centres swallow memory; $192 billion in three months ---------------------------
stream = "".join(
    f'<g opacity="0">{place(0, 0, 0.18, ram_stick(f"c{i}"))}'
    f'<animateMotion path="M40 150 C 300 120 420 260 520 330" begin="{i * 0.45}s" dur="1.8s" repeatCount="indefinite"/>'
    f'<animate attributeName="opacity" values="0;1;1;0" keyTimes="0;0.1;0.8;1" begin="{i * 0.45}s" dur="1.8s" repeatCount="indefinite"/></g>'
    for i in range(4))
save(SLUG, "datacenter", f"""
{place(390, 170, 0.95, server_rack(0))}
{place(600, 130, 1.0, server_rack(0.3))}
{place(780, 200, 0.8, server_rack(0.6))}
{stream}
{appear('<text x="240" y="780" font-size="130" text-anchor="middle" class="display fa">$192B</text>', 0.8)}
{appear(label(500, 900, "Memory makers' sales, in three months", 46), 1.2)}
""")

# 4. Every AI chip is surrounded by HBM ---------------------------------------------------------
save(SLUG, "gpu", f"""
{place(100, 150, 1.0, gpu(glow_hbm=True, begin=0.6))}
{waves(500, 430, "sa", 3, 60, 460, 2.4, 6, 0.35)}
{appear(label(500, 860, "HBM: high bandwidth memory", 50, "fa2"), 1.3)}
""")

# 5. Twelve memory chips stacked like pancakes, ground super thin --------------------------------
save(SLUG, "stack", f"""
{place(470, 640, 1.2, hbm_tower(12, begin=0.3, step=0.13))}
{appear(f'<path d="M800 230 v400 M785 230 h30 M785 630 h30" class="nf sw" stroke-width="5"/>'
        f'<text x="830" y="455" font-size="72" class="display fa">12</text>', 2.1)}
{appear(label(500, 900, "Up to 12 chips, each paper-thin", 48), 2.2)}
""")

# 6. Tiny metal tunnels run straight through every chip -----------------------------------------
layers = "".join(
    f'<rect x="140" y="{200 + k * 48}" width="720" height="38" rx="4" fill="url(#steel)"/>'
    f'<rect x="140" y="{238 + k * 48}" width="720" height="10" fill="#d9a63e" opacity="0.8"/>' for k in range(12))
cols = [200 + i * 85 for i in range(8)]
vias = "".join(draw(f"M{x} 190 V790", 0.4 + i * 0.1, 0.7, "nf", 14, f'stroke="{GOLD}"') for i, x in enumerate(cols))
bits = "".join(
    f'<circle cx="{x}" cy="190" r="11" class="fa2" opacity="0"><animate attributeName="cy" from="190" to="790" '
    f'begin="{1.4 + i * 0.13:.2f}s" dur="1s" repeatCount="indefinite"/>'
    f'<animate attributeName="opacity" values="0;1;1;0" keyTimes="0;0.1;0.9;1" begin="{1.4 + i * 0.13:.2f}s" dur="1s" repeatCount="indefinite"/></circle>'
    for i, x in enumerate(cols))
save(SLUG, "vias", f"""
{shadow(500, 820, 400, 22)}
<rect x="110" y="776" width="780" height="40" rx="6" fill="#3d3f52"/>
{layers}
{vias}{bits}
{appear(label(500, 900, "Metal tunnels through every chip", 48, "fa"), 0.8)}
""")

# 7. Cut-away: the tower sits less than a millimetre from the AI chip, 2,048 wires -------------
tower_side = "".join(f'<rect x="150" y="{260 + k * 30}" width="260" height="24" rx="3" fill="url(#steel)"/>'
                     f'<rect x="150" y="{284 + k * 30}" width="260" height="6" fill="{GOLD}" opacity="0.8"/>' for k in range(12))
wires = "".join(
    f'<path d="M{410 - k * 22} 640 V672 H{560 + k * 22} V640" fill="none" stroke="{GOLD}" stroke-width="4" opacity="0.8"/>'
    for k in range(8))
pulses = "".join(
    f'<circle r="8" class="fa2"><animateMotion path="M{410 - k * 22} 640 V672 H{560 + k * 22} V640" '
    f'begin="{k * 0.12:.2f}s" dur="0.9s" repeatCount="indefinite"/></circle>' for k in range(0, 8, 2))
save(SLUG, "closeup", f"""
{shadow(500, 760, 440, 24)}
<rect x="80" y="690" width="840" height="60" rx="10" fill="#24533f"/>
<rect x="110" y="640" width="780" height="50" rx="6" fill="#8a8c99"/>
{wires}
<rect x="140" y="616" width="280" height="24" rx="3" fill="#3d3f52"/>
{tower_side}
<rect x="560" y="430" width="320" height="210" rx="8" fill="url(#metal)" stroke="#fff" stroke-opacity="0.3" stroke-width="3"/>
<text x="720" y="550" font-size="44" font-weight="700" text-anchor="middle" fill="#fff" opacity="0.6">AI CHIP</text>
<text x="280" y="230" font-size="44" font-weight="700" text-anchor="middle" class="fa2">HBM</text>
{pulses}
<g opacity="0">{fade(0.8)}<path d="M425 400 H555 M425 385 v30 M555 385 v30" class="nf sa" stroke-width="6"/>
<text x="490" y="370" font-size="40" text-anchor="middle" class="fa">&lt;1 mm</text></g>
{badge(500, 890, "2,048 CONNECTIONS", 1.6)}
""")

# 8. One HBM stack eats about three times the wafer of normal RAM ----------------------------------
hbm_cells = [c for c in CELLS if c[1] == -CELL and c[0] in (-3 * CELL, -2 * CELL, -CELL)]
ram_cells = [c for c in CELLS if c[1] == -CELL and c[0] == CELL]
hl = lambda cells, cls, b: "".join(
    f'<rect x="{x + 3}" y="{y + 3}" width="{CELL - 6}" height="{CELL - 6}" rx="3" class="{cls}" opacity="0">'
    f'{fade(b + k * 0.2, 0.2)}</rect>' for k, (x, y) in enumerate(cells))
save(SLUG, "wafer", f"""
<g transform="translate(500 380)">{wafer("w8", spin=False)}
{hl(hbm_cells, "fa2", 0.6)}{hl(ram_cells, "fa", 1.5)}
<rect x="{-3 * CELL - 4}" y="{-CELL - 4}" width="{3 * CELL + 8}" height="{CELL + 8}" rx="6" class="nf sa2" stroke-width="6" opacity="0">{fade(1.2)}</rect>
<rect x="{CELL - 4}" y="{-CELL - 4}" width="{CELL + 8}" height="{CELL + 8}" rx="6" class="nf sa" stroke-width="6" opacity="0">{fade(1.7)}</rect>
</g>
{appear(f'<text x="250" y="830" font-size="110" text-anchor="middle" class="display fa2">3x</text>{label(250, 900, "HBM", 46, "fa2")}', 1.3)}
{appear(f'<text x="750" y="830" font-size="110" text-anchor="middle" class="display fa">1x</text>{label(750, 900, "Your RAM", 46, "fa")}', 1.9)}
""")

# 9. Same wafers, same factories, as your laptop and phone ----------------------------------------
lap_screen = ''.join(f'<rect x="30" y="{30 + k * 40}" width="{300 - k * 50}" height="20" rx="8" fill="#fff" opacity="0.18"/>' for k in range(4))
save(SLUG, "samefab", f"""
<g transform="translate(500 250)">{wafer("w9")}</g>
{arrow_path("M380 470 Q300 560 260 610", 0.5)}
{arrow_path("M620 470 Q700 560 740 610", 0.8)}
{place(40, 630, 0.6, laptop(lap_screen))}
{bob(phone(320, 610, 120, 230, ''), 6, 2.8)}
{place(620, 640, 0.42, gpu())}
{appear(label(500, 940, "Same wafers, same factories", 48), 1.2)}
""")

# 10. Every wafer that goes to AI means about three fewer RAM sticks ------------------------------
lost = "".join(
    f'<g>{place(500, 180 + k * 190, 0.58, ram_stick(f"d{k}"))}'
    f'<animate attributeName="opacity" from="1" to="0.25" begin="{1.0 + k * 0.25}s" dur="0.3s" fill="freeze"/></g>'
    + pop(686, 229 + k * 190, f'<circle r="44" fill="{RED}"/><path d="M-18 -18 L18 18 M18 -18 L-18 18" stroke="#fff" stroke-width="10" stroke-linecap="round"/>', 1.0 + k * 0.25)
    for k in range(3))
save(SLUG, "tradeoff", f"""
{place(250, 610, 0.85, hbm_tower(12))}
{pop(250, 160, f'<circle r="50" fill="{GREEN}"/><path d="M-22 0 l14 16 l30 -34" fill="none" stroke="#fff" stroke-width="12" stroke-linecap="round" stroke-linejoin="round"/>', 0.5)}
{lost}
{appear(label(250, 810, "1 for AI", 46, "fa2"), 0.6)}
{badge(500, 900, "3 FEWER RAM STICKS", 1.8)}
""")

# 11. Micron shut down Crucial, its RAM brand for regular people -----------------------------------
box = (f'{shadow(0, 330, 300, 24)}'
       f'<rect x="-280" y="-300" width="560" height="620" rx="20" class="fa" opacity="0.9"/>'
       f'<rect x="-280" y="-300" width="560" height="620" rx="20" fill="url(#metal)" opacity="0.35"/>'
       f'<rect x="-240" y="-60" width="480" height="210" rx="14" fill="#0b0b10" opacity="0.85"/>'
       f'<text x="0" y="-180" font-size="86" text-anchor="middle" class="display fw">RAM</text>'
       f'<text x="0" y="-110" font-size="40" text-anchor="middle" fill="#fff" opacity="0.8">32 GB DDR5</text>'
       + place(-200, -20, 0.62, ram_stick("e1")))
stamp = (f'<g transform="rotate(-14)"><rect x="-260" y="-70" width="520" height="140" rx="16" fill="none" stroke="{RED}" stroke-width="14"/>'
         f'<text y="40" font-size="110" font-weight="700" text-anchor="middle" fill="{RED}">CLOSED</text></g>')
save(SLUG, "crucial", f"""
{place(500, 430, 1.0, box)}
<g transform="translate(500 470)"><g opacity="0">{fade(1.0, 0.05)}
<animateTransform attributeName="transform" type="scale" values="2.2;0.95;1" keyTimes="0;0.8;1" begin="1.0s" dur="0.3s" fill="freeze"/>{stamp}</g></g>
{appear(label(500, 900, "Micron's Crucial: gone for shoppers", 46), 1.4)}
""")

# 12. New factories take years: SK hynix's won't make chips before 2029 ----------------------------
years = "".join(
    f'<text x="0" y="40" font-size="96" text-anchor="middle" class="display" style="fill:{RED if y == 2029 else '#111'}" opacity="0">{y}'
    f'<animate attributeName="opacity" values="0;1;1;{1 if y == 2029 else 0}" keyTimes="0;0.1;0.85;1" begin="{0.4 + k * 0.55}s" dur="0.6s" fill="freeze"/></text>'
    for k, y in enumerate(range(2026, 2030)))
cal = (f'<rect x="-130" y="-110" width="260" height="220" rx="18" fill="url(#paper)"/>'
       f'<rect x="-130" y="-110" width="260" height="70" rx="18" fill="{RED}"/><rect x="-130" y="-60" width="260" height="20" fill="{RED}"/>'
       f'<rect x="-80" y="-130" width="16" height="44" rx="8" fill="#555"/><rect x="64" y="-130" width="16" height="44" rx="8" fill="#555"/>'
       f'<g transform="translate(0 10)">{years}</g>')
save(SLUG, "factory", f"""
{place(740, 780, 1.0, crane())}
{place(50, 780, 0.85, fab(build=0.2))}
{place(260, 230, 0.85, cal)}
{appear(label(500, 900, "SK hynix: no new chips before 2029", 46), 1.6)}
""")

# 13. Prices expected to climb another 10-15% this quarter ----------------------------------------
save(SLUG, "rising", f"""
{shadow(500, 720, 330, 22)}
{place(180, 530, 1.0, ram_stick("f1"))}
<path d="M120 470 L330 380 L480 420 L700 250 L860 160" class="nf sa2" stroke-width="16" stroke-linecap="round" stroke-linejoin="round"
  pathLength="1" stroke-dasharray="1" stroke-dashoffset="1"><animate attributeName="stroke-dashoffset" from="1" to="0" begin="0.3s" dur="1.2s" fill="freeze"/></path>
{pop(870, 150, '<path d="M-40 30 L0 -30 L40 30 Z" class="fa2"/>', 1.5)}
{appear('<text x="330" y="250" font-size="120" text-anchor="middle" class="display fa2">+10-15%</text>', 1.4)}
{appear(label(500, 880, "Expected this quarter, says TrendForce", 46), 1.8)}
""")

# 14. Payoff: not because it got better, but because AI needs memory stacked 12 high --------------
save(SLUG, "payoff", f"""
{place(340, 650, 1.2, hbm_tower(12, begin=0.2, step=0.08))}
{place(680, 640, 0.42, ram_stick("g1"))}
{appear(label(815, 760, "Your RAM", 44, "fa"), 0.6)}
{waves(340, 420, "sa2", 3, 120, 400, 2.4, 6, 0.4, 1.3)}
{badge(500, 900, "STACKED 12 HIGH FOR AI", 1.4)}
""")
