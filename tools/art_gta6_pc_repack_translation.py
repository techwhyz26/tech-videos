"""Illustrations for the 'gta6-pc-repack-translation' video. Run:  python tools/art_gta6_pc_repack_translation.py

A week after GTA VI launched on consoles, a 208.62 GB unofficial "PC version" appeared on file-sharing
networks. It is not a port: it bundles the leaked Xbox game files with a compatibility layer (VIctory).
The video explains why the processor part is easy (Xbox and PC are both x86-64) and the graphics are hard
(every shader is written for the Xbox graphics chip and has to be translated).

Objects (console tower, controller, sunset game scene, monitor, PC tower, CPU chip, graphics card, shader
card, translator machine, RAM stick, archive file) are drawn once in their own coordinates and placed with
place(). No logos.
"""
import math

from artlib import appear, badge, bob, draw, fade, label, pop, save, shadow, waves

SLUG = "gta6-pc-repack-translation"
RED = "#ff4d4d"
GREEN = "#3dff8f"
AMBER = "#ffb347"

EXTRA = """<defs>
<linearGradient id="sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#2b0b4a"/><stop offset="0.55" stop-color="#ff4f8b"/><stop offset="1" stop-color="#ffb347"/></linearGradient>
<linearGradient id="sea" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#1f4f8f"/><stop offset="1" stop-color="#0b1a33"/></linearGradient>
<linearGradient id="pcb" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#145c3a"/><stop offset="1" stop-color="#0a2e1d"/></linearGradient>
<linearGradient id="card" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#3a3a46"/><stop offset="1" stop-color="#15151b"/></linearGradient>
</defs>"""


def out(name: str, svg: str) -> None:
    save(SLUG, name, EXTRA + svg)


def place(x: float, y: float, s: float, inner: str) -> str:
    return f'<g transform="translate({x} {y}) scale({s})">{inner}</g>'


def spin(cx: float, cy: float, inner: str, dur: float = 2.0, rev: bool = False) -> str:
    to = -360 if rev else 360
    return (f'<g><animateTransform attributeName="transform" type="rotate" from="0 {cx} {cy}" '
            f'to="{to} {cx} {cy}" dur="{dur}s" repeatCount="indefinite"/>{inner}</g>')


def check(r: float = 40) -> str:
    return (f'<circle r="{r}" fill="{GREEN}"/><path d="M{-r * 0.45} 0 l{r * 0.3} {r * 0.35} l{r * 0.6} {-r * 0.7}" '
            f'fill="none" stroke="#0a0a0a" stroke-width="{r * 0.25}" stroke-linecap="round" stroke-linejoin="round"/>')


def cross(r: float = 40) -> str:
    k = r * 0.38
    return (f'<circle r="{r}" fill="{RED}"/><path d="M{-k} {-k} L{k} {k} M{k} {-k} L{-k} {k}" stroke="#fff" '
            f'stroke-width="{r * 0.25}" stroke-linecap="round"/>')


# --- objects ---------------------------------------------------------------------------------------

XB_W, XB_H = 230, 460


def xbox(glow: bool = True) -> str:
    """A tall black console tower at (0,0), 230x460, glowing vent on top, power button, disc slot."""
    vent = "".join(f'<circle cx="{38 + i * 22}" cy="22" r="7" fill="#000"/>' for i in range(8))
    g = ""
    if glow:
        g = (f'<ellipse cx="{XB_W / 2}" cy="20" rx="96" ry="14" class="fa" opacity="0.6" filter="url(#glow)">'
             f'<animate attributeName="opacity" values="0.35;0.85;0.35" dur="1.8s" repeatCount="indefinite"/></ellipse>')
    return f"""{shadow(XB_W / 2, XB_H + 10, XB_W * 0.7, 22)}
<rect x="0" y="0" width="{XB_W}" height="{XB_H}" rx="24" fill="url(#metal)" stroke="#fff" stroke-opacity="0.28" stroke-width="4"/>
<rect x="8" y="0" width="{XB_W - 16}" height="44" rx="18" fill="#0a0a0e"/>
{g}{vent}
<rect x="14" y="54" width="10" height="{XB_H - 80}" rx="5" fill="#fff" opacity="0.1"/>
<circle cx="52" cy="92" r="17" fill="#15151b" stroke="#fff" stroke-opacity="0.4" stroke-width="3"/>
<circle cx="52" cy="92" r="7" fill="#fff"><animate attributeName="opacity" values="1;0.4;1" dur="2.2s" repeatCount="indefinite"/></circle>
<rect x="88" y="86" width="120" height="10" rx="5" fill="#000"/>
<rect x="40" y="{XB_H - 50}" width="30" height="14" rx="4" fill="#000"/>
<circle cx="190" cy="{XB_H - 43}" r="8" fill="#000"/>"""


def sunset(w: float, h: float, dark: float = 0) -> str:
    """A sunset coastline with palm trees and towers filling (0,0)-(w,h): stands in for the game's world."""
    s = w / 600
    hor = h * 0.62
    towers = "".join(
        f'<rect x="{x * s}" y="{hor - th * s}" width="{tw * s}" height="{th * s}" fill="#1a0b2e"/>'
        for x, tw, th in ((330, 40, 120), (380, 30, 170), (418, 46, 95), (472, 28, 140), (508, 50, 110)))
    lights = "".join(
        f'<rect x="{(x + 8) * s}" y="{hor - (th - 20 - k * 26) * s}" width="{6 * s}" height="{8 * s}" fill="#ffd23f" opacity="0.8"/>'
        for x, th in ((380, 170), (472, 140)) for k in range(4))

    def palm(px: float, ph: float) -> str:
        tx, ty = px * s, hor - ph * s
        fr = "".join(f'<path d="M{tx} {ty} q{dx * 0.5 * s} {-30 * s} {dx * s} {dy * s}" fill="none" stroke="#12081f" '
                     f'stroke-width="{12 * s}" stroke-linecap="round"/>'
                     for dx, dy in ((-80, 20), (-60, 50), (80, 22), (64, 52), (-20, -40), (30, -36)))
        return (f'<path d="M{(px - 10) * s} {hor} q{-16 * s} {-ph * 0.5 * s} {10 * s} {-ph * s}" fill="none" stroke="#12081f" '
                f'stroke-width="{14 * s}" stroke-linecap="round"/>{fr}')

    shade = f'<rect width="{w}" height="{h}" fill="#000" opacity="{dark}"/>' if dark else ""
    return f"""<rect x="0" y="0" width="{w}" height="{h}" fill="url(#sky)"/>
<circle cx="{w * 0.42}" cy="{hor - 10 * s}" r="{90 * s}" fill="#ffd36b"/>
{''.join(f'<rect x="{w * 0.42 - 95 * s}" y="{hor - (60 - k * 18) * s}" width="{190 * s}" height="{5 * s}" fill="#ff7a8a"/>' for k in range(3))}
{towers}{lights}
<rect x="0" y="{hor}" width="{w}" height="{h - hor}" fill="url(#sea)"/>
{''.join(f'<rect x="{w * 0.42 - (70 - k * 12) * s}" y="{hor + (14 + k * 18) * s}" width="{(140 - k * 24) * s}" height="{5 * s}" fill="#ffb347" opacity="0.6"><animate attributeName="opacity" values="0.3;0.8;0.3" begin="{k * 0.3}s" dur="1.6s" repeatCount="indefinite"/></rect>' for k in range(4))}
{palm(90, 230)}{palm(170, 180)}{shade}"""


def monitor(w: float, h: float, screen: str = "", uid: str = "m") -> str:
    """A desktop monitor at (0,0) size w x h on a stand; `screen` is drawn in screen coords (0,0 top-left)."""
    return f"""{shadow(w / 2, h + 78, w * 0.4, 18)}
<rect x="{w / 2 - 34}" y="{h - 10}" width="68" height="70" fill="#2a2a32"/>
<rect x="{w / 2 - 130}" y="{h + 56}" width="260" height="20" rx="10" fill="url(#metal)" stroke="#fff" stroke-opacity="0.25" stroke-width="3"/>
<rect x="0" y="0" width="{w}" height="{h}" rx="22" fill="url(#metal)" stroke="#fff" stroke-opacity="0.3" stroke-width="4"/>
<clipPath id="{uid}s"><rect x="14" y="14" width="{w - 28}" height="{h - 28}" rx="10"/></clipPath>
<rect x="14" y="14" width="{w - 28}" height="{h - 28}" rx="10" fill="url(#screen)"/>
<g clip-path="url(#{uid}s)"><g transform="translate(14 14)">{screen}</g></g>
<circle cx="{w / 2}" cy="{h - 7}" r="3" fill="#fff" opacity="0.5"/>"""


def fan(cx: float, cy: float, r: float, dur: float = 0.8) -> str:
    blades = "".join(f'<path d="M0 0 q{r * 0.55} {-r * 0.3} {r * 0.85} {r * 0.15} q{-r * 0.45} {-r * 0.05} {-r * 0.85} {-r * 0.15} z" '
                     f'fill="#e8e8f0" opacity="0.8" transform="rotate({a})"/>' for a in range(0, 360, 72))
    return (f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="#0a0a0e" stroke="#fff" stroke-opacity="0.3" stroke-width="3"/>'
            f'<g transform="translate({cx} {cy})"><g><animateTransform attributeName="transform" type="rotate" from="0" to="360" '
            f'dur="{dur}s" repeatCount="indefinite"/>{blades}</g></g><circle cx="{cx}" cy="{cy}" r="{r * 0.22}" fill="#2a2a32"/>')


def tower() -> str:
    """A gaming PC case at (0,0), 180x360, glass side with two spinning fans and a glowing strip."""
    return f"""{shadow(90, 366, 120, 16)}
<rect x="0" y="0" width="180" height="360" rx="16" fill="url(#metal)" stroke="#fff" stroke-opacity="0.3" stroke-width="4"/>
<rect x="16" y="40" width="148" height="300" rx="10" fill="#07070a" stroke="#fff" stroke-opacity="0.2" stroke-width="2"/>
{fan(90, 120, 54)}{fan(90, 250, 54, 0.9)}
<rect x="22" y="324" width="136" height="8" rx="4" class="fa"><animate attributeName="opacity" values="1;0.35;1" dur="1.2s" repeatCount="indefinite"/></rect>
<circle cx="150" cy="22" r="8" fill="#fff" opacity="0.8"/>
<rect x="20" y="16" width="60" height="10" rx="5" fill="#000"/>"""


def pc(screen: str = "", uid: str = "p") -> str:
    """Monitor (520x330) plus tower, at (0,0), about 740x404."""
    return monitor(520, 330, screen, uid) + place(560, 44, 1, tower())


def cpu(text: str = "x86-64", cls: str = "fa") -> str:
    """A processor chip centred at (0,0), body 220 wide, gold pins all round, name printed on the lid."""
    pins = "".join(
        f'<rect x="{-88 + i * 20}" y="-128" width="10" height="22" fill="#d4b24a"/>'
        f'<rect x="{-88 + i * 20}" y="106" width="10" height="22" fill="#d4b24a"/>'
        f'<rect x="-128" y="{-88 + i * 20}" width="22" height="10" fill="#d4b24a"/>'
        f'<rect x="106" y="{-88 + i * 20}" width="22" height="10" fill="#d4b24a"/>' for i in range(9))
    return (f'{shadow(0, 150, 140, 16)}{pins}<rect x="-110" y="-110" width="220" height="220" rx="16" fill="url(#pcb)" '
            f'stroke="#fff" stroke-opacity="0.3" stroke-width="3"/>'
            f'<rect x="-80" y="-80" width="160" height="160" rx="12" fill="url(#steel)"/>'
            f'<rect x="-80" y="-80" width="160" height="30" rx="12" fill="#fff" opacity="0.4"/>'
            f'<circle cx="-62" cy="62" r="7" fill="#9a9aa6"/>'
            f'<text y="14" font-size="38" font-weight="700" text-anchor="middle" style="fill:#1a1a22;font-family:monospace">{text}</text>')


def gpu_chip(text: str = "GPU") -> str:
    """A square graphics chip centred at (0,0), 160 wide."""
    pins = "".join(
        f'<rect x="{-62 + i * 18}" y="-92" width="8" height="18" fill="#d4b24a"/>'
        f'<rect x="{-62 + i * 18}" y="74" width="8" height="18" fill="#d4b24a"/>'
        f'<rect x="-92" y="{-62 + i * 18}" width="18" height="8" fill="#d4b24a"/>'
        f'<rect x="74" y="{-62 + i * 18}" width="18" height="8" fill="#d4b24a"/>' for i in range(8))
    return (f'{pins}<rect x="-76" y="-76" width="152" height="152" rx="14" fill="url(#pcb)" '
            f'stroke="#fff" stroke-opacity="0.3" stroke-width="3"/>'
            f'<rect x="-48" y="-48" width="96" height="96" rx="8" fill="url(#steel)"/>'
            f'<text y="14" font-size="34" font-weight="700" text-anchor="middle" style="fill:#1a1a22">{text}</text>')


GC_W, GC_H = 520, 200


def gfx_card(text: str = "") -> str:
    """A PC graphics card at (0,0), 520x200 (plus bracket and gold connector), two spinning fans."""
    teeth = "".join(f'<rect x="{150 + i * 12}" y="{GC_H + 4}" width="7" height="22" fill="#d4b24a"/>' for i in range(18))
    t = (f'<text x="{GC_W / 2}" y="{GC_H - 22}" font-size="30" font-weight="700" text-anchor="middle" '
         f'style="fill:#fff;opacity:0.7">{text}</text>') if text else ""
    return f"""{shadow(GC_W / 2, GC_H + 50, GC_W * 0.5, 18)}
<rect x="130" y="{GC_H - 6}" width="230" height="16" fill="url(#pcb)"/>{teeth}
<rect x="-26" y="-16" width="26" height="{GC_H + 50}" rx="4" fill="url(#steel)"/>
<rect x="0" y="0" width="{GC_W}" height="{GC_H}" rx="22" fill="url(#card)" stroke="#fff" stroke-opacity="0.3" stroke-width="4"/>
<rect x="12" y="10" width="{GC_W - 24}" height="10" rx="5" fill="#fff" opacity="0.12"/>
<path d="M{GC_W - 40} 30 l-60 140" class="nf sa" stroke-width="8" opacity="0.8"/>
{fan(140, 96, 74, 0.6)}{fan(330, 96, 74, 0.7)}{t}"""


SH_W, SH_H = 150, 180


def shader(kind: str = "light", cls: str = "fa2", bad: bool = False) -> str:
    """A shader program card centred at (0,0), 150x180: code lines plus a small picture of what it draws."""
    col = AMBER if cls == "fa2" else GREEN
    pic = {
        "light": f'<circle cx="0" cy="-34" r="26" fill="#ffd36b"/>' + "".join(
            f'<line x1="{36 * math.cos(a):.0f}" y1="{-34 + 36 * math.sin(a):.0f}" x2="{48 * math.cos(a):.0f}" '
            f'y2="{-34 + 48 * math.sin(a):.0f}" stroke="#ffd36b" stroke-width="6" stroke-linecap="round"/>'
            for a in [k * math.pi / 4 for k in range(8)]),
        "shadow": '<rect x="-14" y="-74" width="28" height="56" rx="6" fill="#e9e9f0"/>'
                  '<path d="M14 -18 l44 0 l-24 -24 z" fill="#000" opacity="0.6"/><ellipse cx="22" cy="-16" rx="40" ry="8" fill="#000" opacity="0.5"/>',
        "reflect": '<rect x="-50" y="-70" width="100" height="34" fill="#ff7a8a"/><circle cx="0" cy="-50" r="12" fill="#ffd36b"/>'
                   '<rect x="-50" y="-36" width="100" height="34" fill="#1f4f8f"/><circle cx="0" cy="-22" r="12" fill="#ffd36b" opacity="0.5"/>',
    }[kind]
    rows = "".join(f'<rect x="-56" y="{14 + i * 18}" width="{100 - (i * 29) % 50}" height="9" rx="4" fill="{col}" opacity="0.85"/>'
                   for i in range(4))
    mark = f'<g transform="translate(58 -74)">{cross(22)}</g>' if bad else ""
    return (f'<rect x="{-SH_W / 2}" y="{-SH_H / 2}" width="{SH_W}" height="{SH_H}" rx="16" fill="url(#screen)" '
            f'stroke="{col}" stroke-width="5"/><g>{pic}</g>{rows}{mark}')


def gear(cx: float, cy: float, r: float, teeth: int, fill: str) -> str:
    pts = []
    for i in range(teeth * 2):
        a = i * math.pi / teeth
        rr = r if i % 2 == 0 else r * 0.8
        for da in (-0.3, 0.3):
            aa = a + da * math.pi / teeth
            pts.append(f"{cx + rr * math.cos(aa):.1f},{cy + rr * math.sin(aa):.1f}")
    return (f'<polygon points="{" ".join(pts)}" fill="{fill}" stroke="#000" stroke-opacity="0.35" stroke-width="3"/>'
            f'<circle cx="{cx}" cy="{cy}" r="{r * 0.42:.1f}" fill="#2a2a32"/>')


def translator(uid: str = "t", fast: float = 1.4) -> str:
    """The compatibility layer: a metal machine at (0,0), 340x260, window with turning gears, intake left, chute right."""
    g1 = spin(130, 150, gear(130, 150, 58, 10, "#d8d8e2"), fast)
    g2 = spin(232, 136, gear(232, 136, 42, 8, "#b4b4c0"), fast * 42 / 58, rev=True)
    return f"""{shadow(170, 276, 200, 20)}
<rect x="-50" y="100" width="60" height="80" rx="8" fill="#2a2a32"/>
<rect x="330" y="100" width="60" height="80" rx="8" fill="#2a2a32"/>
<rect x="0" y="0" width="340" height="260" rx="28" fill="url(#metal)" stroke="#fff" stroke-opacity="0.3" stroke-width="4"/>
<rect x="12" y="10" width="316" height="10" rx="5" fill="#fff" opacity="0.12"/>
<clipPath id="{uid}w"><rect x="34" y="56" width="272" height="170" rx="16"/></clipPath>
<rect x="34" y="56" width="272" height="170" rx="16" fill="#08080b"/>
<g clip-path="url(#{uid}w)">{g1}{g2}</g>
<rect x="34" y="56" width="272" height="170" rx="16" fill="none" stroke="#000" stroke-width="5" opacity="0.6"/>
<circle cx="290" cy="34" r="10" class="fa"><animate attributeName="opacity" values="1;0.2;1" dur="0.6s" repeatCount="indefinite"/></circle>
<circle cx="262" cy="34" r="10" class="fa2"><animate attributeName="opacity" values="0.2;1;0.2" dur="0.6s" repeatCount="indefinite"/></circle>"""


def archive(w: float = 360, h: float = 440) -> str:
    """A huge compressed download file at (0,0): folded corner and a zipper running down the middle."""
    zip_ = "".join(f'<rect x="{w / 2 - (14 if i % 2 else 0)}" y="{40 + i * 22}" width="14" height="14" fill="#55555f"/>'
                   for i in range(int((h - 150) / 22)))
    return f"""{shadow(w / 2, h + 14, w * 0.6, 22)}
<path d="M0 26 q0 -26 26 -26 h{w - 110} l84 84 v{h - 110} q0 26 -26 26 h{-(w - 52)} q-26 0 -26 -26 z" fill="url(#paper)"/>
<path d="M{w - 84} 0 v58 q0 26 26 26 h58 z" fill="#c9c5b8"/>
{zip_}
<rect x="{w / 2 - 26}" y="{h - 118}" width="52" height="64" rx="10" fill="#55555f"/>
<rect x="{w / 2 - 12}" y="{h - 104}" width="24" height="30" rx="5" fill="#c9c5b8"/>"""


def ram() -> str:
    """A memory stick at (0,0), 560x130, black chips on green board, gold contacts."""
    chips = "".join(f'<rect x="{30 + i * 64}" y="26" width="50" height="62" rx="6" fill="#16161c"/>' for i in range(8))
    pins = "".join(f'<rect x="{20 + i * 13}" y="112" width="8" height="20" fill="#d4b24a"/>' for i in range(40))
    return (f'{shadow(280, 150, 300, 14)}<rect x="0" y="0" width="560" height="120" rx="10" fill="url(#pcb)" '
            f'stroke="#fff" stroke-opacity="0.3" stroke-width="3"/>{chips}{pins}'
            f'<rect x="270" y="100" width="16" height="32" fill="#0a0a0a"/>')


# 0. A file of almost 209 GB, shared as GTA 6 for PC, appeared on November 26 ---------------------
bar = ('<rect x="230" y="760" width="540" height="40" rx="20" fill="#fff" fill-opacity="0.12"/>'
       '<rect x="230" y="760" width="20" height="40" rx="20" class="fa">'
       '<animate attributeName="width" from="20" to="540" dur="4s" fill="freeze"/></rect>')
arrow = ('<g><animateTransform attributeName="transform" type="translate" values="0 -24;0 12;0 -24" dur="1.1s" repeatCount="indefinite"/>'
         '<path d="M-30 -80 h60 v70 h40 l-70 80 l-70 -80 h40 z" class="fa"/></g>')
out("file", f"""
{place(320, 150, 1.0, archive())}
{pop(780, 300, arrow, 0.4)}
{bar}
{badge(500, 900, "208.62 GB", 0.8)}
{appear(label(220, 340, "NOV 26", 48, "fa2"), 1.2)}
""")

# 1. Rockstar still lists the game only for PlayStation 5 and Xbox Series ---------------------------
rows = []
for k, (name, ok) in enumerate((("PlayStation 5", True), ("Xbox Series X|S", True), ("PC", False))):
    y = 300 + k * 84
    rows.append(appear(f'<rect x="30" y="{y - 36}" width="692" height="72" rx="14" fill="#000" fill-opacity="0.55"/>'
                       f'<text x="60" y="{y + 15}" font-size="44" font-weight="700">{name}</text>', 0.2 + k * 0.25)
                + pop(670, y, check(30) if ok else cross(30), 0.4 + k * 0.25 + (0.2 if not ok else 0)))
out("not-listed", f"""
{place(110, 150, 1.0, monitor(780, 560, sunset(752, 532, 0.25) + ''.join(rows), "n"))}
""")

# 2. So how can an Xbox game run on a Windows PC at all? --------------------------------------------
arc = "M260 330 Q470 160 640 400"
out("question", f"""
{place(70, 330, 0.95, xbox())}
{place(380, 470, 0.78, pc(sunset(492, 302, 0.55), "q"))}
<path d="{arc}" class="nf sa" stroke-width="10" stroke-linecap="round" stroke-dasharray="22 18" opacity="0">{fade(0.4)}
<animate attributeName="stroke-dashoffset" from="0" to="-40" dur="0.5s" repeatCount="indefinite"/></path>
{pop(760, 220, '<circle r="96" class="fa"/><text y="60" font-size="170" font-weight="700" text-anchor="middle" style="fill:#0a0a0a">?</text>', 0.9)}
""")

# 3. It isn't a PC port. It's the leaked Xbox game, wrapped in a translator ------------------------
ring = ('<rect x="-30" y="-30" width="290" height="520" rx="40" fill="#fff" fill-opacity="0.05" class="sa" stroke-width="8" '
        'stroke-dasharray="26 16" opacity="0">' + fade(0.8, 0.3) +
        '<animate attributeName="stroke-dashoffset" from="0" to="-84" dur="1s" repeatCount="indefinite"/></rect>')
plug = draw("M330 560 C420 560 420 600 470 600", 1.3, 0.4, "nf sa", 12)
out("wrapped", f"""
{place(100, 300, 0.95, xbox() + ring)}
{plug}
{place(470, 420, 0.7, pc(sunset(492, 302), "w"))}
{appear(label(210, 200, "Xbox game", 46), 0.3)}
{badge(500, 900, "+ TRANSLATOR", 1.0)}
""")

# 4. An Xbox and a PC speak the same processor language, x86 ----------------------------------------
hexs = ["48 8B 05", "E8 9F 02", "0F 28 C1", "C3"]
code_rows = "".join(
    appear(f'<text x="250" y="{720 + i * 48}" font-size="46" text-anchor="middle" style="font-family:monospace;fill:#e9e9f0">{t}</text>'
           f'<text x="750" y="{720 + i * 48}" font-size="46" text-anchor="middle" style="font-family:monospace;fill:#e9e9f0">{t}</text>',
           0.9 + i * 0.2, 0.15) for i, t in enumerate(hexs))
out("same-language", f"""
{place(250, 330, 1.0, cpu())}
{place(750, 330, 1.0, cpu())}
<text x="500" y="370" font-size="140" text-anchor="middle" class="display fa" opacity="0">{fade(0.6)}=</text>
{appear(label(250, 140, "Xbox", 48, "fa2"), 0.2)}
{appear(label(750, 140, "PC", 48, "fa2"), 0.2)}
{code_rows}
""")

# 5. So most of the game's code can run on a PC processor almost as it is ---------------------------
packets = "".join(
    f'<g opacity="0"><animate attributeName="opacity" values="0;1;1;0" keyTimes="0;0.1;0.85;1" begin="{i * 0.5}s" dur="1.5s" repeatCount="indefinite"/>'
    f'<animateMotion path="M330 520 L640 520" begin="{i * 0.5}s" dur="1.5s" repeatCount="indefinite"/>'
    f'<rect x="-56" y="-30" width="112" height="60" rx="10" class="fa"/>'
    f'<text y="12" font-size="34" font-weight="700" text-anchor="middle" style="fill:#0a0a0a;font-family:monospace">E8 9F</text></g>'
    for i in range(3))
out("runs-as-is", f"""
{place(60, 290, 0.95, xbox())}
{packets}
{place(780, 520, 0.95, cpu())}
{pop(890, 360, check(44), 1.4)}
{badge(500, 880, "RUNS ALMOST AS IS", 1.6)}
""")

# 6. But here's the part most people miss: the graphics don't speak the same language --------------
bubble = lambda cls, glyph: (f'<path d="M-90 -60 h180 q20 0 20 20 v70 q0 20 -20 20 h-120 l-30 34 v-34 h-30 q-20 0 -20 -20 v-70 q0 -20 20 -20 z" '
                             f'class="{cls}"/><text y="18" font-size="54" font-weight="700" text-anchor="middle" style="fill:#0a0a0a;font-family:monospace">{glyph}</text>')
out("graphics-differ", f"""
{place(230, 560, 1.15, gpu_chip("GPU"))}
{place(560, 470, 0.8, gfx_card())}
{pop(230, 250, bubble("fa2", "#@%"), 0.5)}
{pop(770, 250, bubble("fa", "&amp;*!"), 0.8)}
<text x="500" y="300" font-size="140" text-anchor="middle" class="display" opacity="0" style="fill:{RED}">{fade(1.3)}≠</text>
{appear(label(230, 800, "Xbox graphics", 44, "fa2"), 0.3)}
{appear(label(770, 800, "PC graphics card", 44), 0.6)}
""")

# 7. Every light, shadow and reflection is drawn by tiny programs called shaders -------------------
sun_glow = ('<circle cx="320" cy="270" r="120" fill="#ffd36b" opacity="0.25" filter="url(#glow)">'
            '<animate attributeName="r" values="100;150;100" dur="2s" repeatCount="indefinite"/></circle>')
cards = "".join(pop(x, 830, shader(k), 0.5 + i * 0.35) for i, (x, k) in enumerate(((230, "light"), (500, "shadow"), (770, "reflect"))))
links = "".join(draw(f"M{x} 735 L{x} 640", 0.8 + i * 0.35, 0.3, "nf sa", 6) for i, x in enumerate((230, 500, 770)))
out("shaders", f"""
{place(120, 90, 1.0, monitor(760, 480, sunset(732, 452) + sun_glow, "sh"))}
{links}
{cards}
""")

# 8. They're written for the Xbox graphics chip, so a PC card can't read them -----------------------
toss = (f'<g><animateTransform attributeName="transform" type="translate" values="180 300;470 470;400 380" keyTimes="0;0.6;1" '
        f'dur="1.2s" begin="0.4s" fill="freeze"/>{shader("light", "fa2")}</g>')
out("cant-read", f"""
{place(270, 560, 1.0, gfx_card())}
{toss}
{pop(560, 330, cross(54), 1.6)}
{appear(label(530, 900, "Written for Xbox only", 46, "fa2"), 1.7)}
""")


# 9. So the translator rewrites them, live, into a language PC graphics cards understand ----------
def conveyor(path: str, inner: str, n: int, dur: float, begin: float = 0) -> str:
    return "".join(
        f'<g opacity="0"><animate attributeName="opacity" values="0;1;1;0" keyTimes="0;0.1;0.85;1" '
        f'begin="{begin + i * dur / n:.2f}s" dur="{dur}s" repeatCount="indefinite"/>'
        f'<animateMotion path="{path}" begin="{begin + i * dur / n:.2f}s" dur="{dur}s" repeatCount="indefinite"/>{inner}</g>'
        for i in range(n))


live = (f'<rect x="-82" y="-32" width="164" height="64" rx="14" fill="#000" opacity="0.75"/>'
        f'<circle cx="-46" cy="0" r="13" fill="{RED}"><animate attributeName="opacity" values="1;0.2;1" dur="0.8s" repeatCount="indefinite"/></circle>'
        f'<text x="16" y="14" font-size="40" font-weight="700" text-anchor="middle">LIVE</text>')
out("rewrite-live", f"""
{conveyor("M110 420 L300 420", place(0, 0, 0.6, shader("light", "fa2")), 3, 1.8)}
{place(330, 290, 1.0, translator())}
{conveyor("M720 420 L890 420", place(0, 0, 0.6, shader("light", "fa")), 3, 1.8, 0.9)}
{place(300, 680, 0.8, gfx_card())}
{draw("M840 470 C900 560 880 640 760 700", 0.6, 0.6, "nf sa", 8)}
{pop(500, 210, live, 0.5)}
""")

# 10. One fan project translated all 26,503 of them -----------------------------------------------
grid = []
for j in range(4):
    for i in range(7):
        k = j * 7 + i
        grid.append(pop(140 + i * 120, 160 + j * 150, place(0, 0, 0.62, shader(("light", "shadow", "reflect")[k % 3], "fa")),
                        0.2 + k * 0.05))
out("count", f"""
{''.join(grid)}
<rect x="120" y="740" width="760" height="190" rx="30" fill="#000" opacity="0">{fade(1.5, 0.3, 0.7)}</rect>
{appear('<text x="500" y="890" font-size="170" text-anchor="middle" class="display fa">26,503</text>', 1.6)}
""")

# 11. Players report ten to thirty frames per second, dark scenes and glitches ----------------------
glitch = "".join(
    f'<rect x="0" y="{y}" width="752" height="{h}" fill="{c}" opacity="0">'
    f'<animate attributeName="opacity" values="0;0.8;0;0" keyTimes="0;0.05;0.12;1" begin="{b}s" dur="1.7s" repeatCount="indefinite"/>'
    f'<animateTransform attributeName="transform" type="translate" values="0 0;40 0;-30 0" dur="0.2s" repeatCount="indefinite"/></rect>'
    for y, h, c, b in ((80, 18, "#ff4f8b", 0.2), (230, 10, "#7fd1ff", 0.7), (330, 24, "#3dff8f", 1.1), (150, 8, "#fff", 1.4)))
fps = ('<rect x="560" y="18" width="176" height="64" rx="12" fill="#000" opacity="0.8"/>'
       + "".join(f'<text x="648" y="64" font-size="40" font-weight="700" text-anchor="middle" opacity="{v[0]}" '
                 f'style="fill:#ffd23f;font-family:monospace">{t} FPS<animate attributeName="opacity" values="{v}" '
                 f'keyTimes="0;0.25;0.5;0.75;1" calcMode="discrete" dur="2s" repeatCount="indefinite"/></text>'
                 for t, v in (("12", "1;0;0;0;1"), ("27", "0;1;0;0;0"), ("18", "0;0;1;0;0"), ("30", "0;0;0;1;0"))))
out("fps", f"""
{place(110, 120, 1.0, monitor(780, 500, sunset(752, 472, 0.62) + glitch + fps, "fp"))}
{badge(500, 880, "10-30 FPS", 1.0)}
""")

# 12. It reportedly needs 32 GB of memory and a 16 GB graphics card -------------------------------
out("requirements", f"""
{pop(500, 230, place(-280, -65, 1.0, ram()), 0.2)}
{appear('<text x="500" y="410" font-size="90" text-anchor="middle" class="display fa2">32 GB</text>', 0.6)}
{pop(500, 610, place(-260, -100, 1.0, gfx_card()), 1.0)}
{appear('<text x="500" y="890" font-size="90" text-anchor="middle" class="display fa">16 GB</text>', 1.4)}
""")

# 13. And there's no guarantee a huge anonymous download like this is safe -------------------------
warn = (f'<path d="M0 -110 L105 80 H-105 Z" fill="#ffd23f" stroke="#0a0a0a" stroke-width="8" stroke-linejoin="round"/>'
        f'<rect x="-11" y="-50" width="22" height="80" rx="10" fill="#0a0a0a"/><circle cx="0" cy="56" r="13" fill="#0a0a0a"/>')
out("unsafe", f"""
{place(90, 200, 1.0, archive(320, 400))}
{waves(700, 430, "sa2", 3, 80, 260, 2.0, 6, 0.6)}
{pop(700, 420, bob(warn, 8, 2.2), 0.6)}
{appear(label(500, 900, "Unverified, anonymous", 50), 1.0)}
""")

# 14. So the PC already speaks the Xbox's language. The hard part is translating every picture -----
out("payoff", f"""
{place(250, 320, 0.95, cpu())}
{pop(370, 190, check(40), 0.5)}
{place(530, 220, 0.8, translator("pt", 0.9))}
{place(540, 560, 0.7, gfx_card())}
{draw("M680 430 L680 545", 0.8, 0.4, "nf sa", 10)}
{appear(label(250, 560, "Code: easy", 48, "fa2"), 0.4)}
{appear(label(720, 830, "Pictures: hard", 48, "fa"), 1.2)}
""")
