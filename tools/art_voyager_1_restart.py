"""Illustrations for the 'voyager-1-restart' video. Run:  python tools/art_voyager_1_restart.py

Objects (Voyager probe, Earth, Deep Space Network dish, the 1970s flight data computer, the 1981 notes)
are drawn once in their own coordinates and placed with place(), so every scene can reuse them.
"""
import random

from artlib import appear, badge, bob, fade, label, pop, save, shadow, sine, waves

SLUG = "voyager-1-restart"
RED = "#ff4d4d"
GREEN = "#3ddc84"
GOLD = "#e8b84a"

EXTRA_DEFS = """<defs>
<radialGradient id="ocean" cx="0.35" cy="0.3" r="0.8"><stop offset="0" stop-color="#5fb8ff"/><stop offset="0.6" stop-color="#1f5fb8"/><stop offset="1" stop-color="#0a2350"/></radialGradient>
<radialGradient id="dishface" cx="0.4" cy="0.35" r="0.75"><stop offset="0" stop-color="#ffffff"/><stop offset="0.7" stop-color="#d7d7e0"/><stop offset="1" stop-color="#9c9cab"/></radialGradient>
<linearGradient id="foil" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#f6d77a"/><stop offset="0.5" stop-color="#c99532"/><stop offset="1" stop-color="#7a5418"/></linearGradient>
<linearGradient id="oldpaper" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#f3e6c4"/><stop offset="1" stop-color="#d6c08e"/></linearGradient>
<linearGradient id="concrete" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#c8c8d2"/><stop offset="1" stop-color="#8a8a98"/></linearGradient>
</defs>"""

random.seed(7)
STARS = "".join(
    f'<circle cx="{random.randint(10, 990)}" cy="{random.randint(10, 990)}" r="{random.choice((1.5, 2, 2.5, 3))}" fill="#fff" '
    f'opacity="{random.uniform(0.25, 0.8):.2f}"><animate attributeName="opacity" values="0.2;0.9;0.2" '
    f'dur="{random.uniform(1.5, 3.5):.1f}s" begin="{random.uniform(0, 2):.1f}s" repeatCount="indefinite"/></circle>'
    for _ in range(55))


def place(x: float, y: float, s: float, inner: str) -> str:
    return f'<g transform="translate({x} {y}) scale({s})">{inner}</g>'


def power_icon(r: float = 50, cls: str = "sa", width: float = 12) -> str:
    return (f'<path d="M{-r * 0.62:.0f} {-r * 0.55:.0f} A{r} {r} 0 1 0 {r * 0.62:.0f} {-r * 0.55:.0f}" class="nf {cls}" '
            f'stroke-width="{width}" stroke-linecap="round"/>'
            f'<line x1="0" y1="{-r * 1.05:.0f}" x2="0" y2="{-r * 0.15:.0f}" class="{cls}" stroke-width="{width}" stroke-linecap="round"/>')


# ---------------------------------------------------------------------------------------------
def voyager(transmit: bool = True, science_on: bool = True) -> str:
    """Voyager at (0,0) = centre of its big dish. Fits in x -300..350, y -280..290."""
    rtg = "".join(
        f'<g transform="translate({-70 - k * 62} {150 + k * 36}) rotate(30)">'
        f'<rect x="-26" y="-24" width="52" height="48" rx="8" fill="url(#metal)" stroke="#fff" stroke-opacity="0.25" stroke-width="3"/>'
        + "".join(f'<line x1="{-22 + f * 11}" y1="-30" x2="{-22 + f * 11}" y2="30" stroke="#6a6a78" stroke-width="4"/>' for f in range(5))
        + '</g>' for k in range(3))
    sci_lamp = (f'<circle cx="300" cy="248" r="9" fill="{GREEN if science_on else RED}">'
                f'<animate attributeName="opacity" values="1;0.3;1" dur="1s" repeatCount="indefinite"/></circle>')
    feed = "".join(f'<line x1="{x}" y1="{y}" x2="0" y2="-6" stroke="#8c8c9a" stroke-width="5"/>'
                   for x, y in ((-120, 95), (120, 95), (0, -150)))
    tx = ""
    if transmit:
        tx = (f'<circle cx="0" cy="-6" r="14" fill="#fff" filter="url(#glow)">'
              f'<animate attributeName="opacity" values="1;0.35;1" dur="0.9s" repeatCount="indefinite"/></circle>')
    return f"""
<line x1="60" y1="40" x2="340" y2="-270" stroke="#cfcfdc" stroke-width="5"/>
<circle cx="340" cy="-270" r="9" fill="#e9e9f0"/><circle cx="200" cy="-115" r="6" fill="#e9e9f0"/>
<line x1="-40" y1="140" x2="-230" y2="250" stroke="#bdbdc8" stroke-width="10"/>
{rtg}
<line x1="60" y1="150" x2="250" y2="245" stroke="#bdbdc8" stroke-width="10"/>
<rect x="230" y="215" width="96" height="66" rx="10" fill="url(#metal)" stroke="#fff" stroke-opacity="0.3" stroke-width="3"/>
<rect x="244" y="232" width="34" height="34" rx="17" fill="#0a0a10" stroke="#8c8c9a" stroke-width="4"/>
<circle cx="256" cy="244" r="6" fill="#fff" opacity="0.5"/>
{sci_lamp}
<polygon points="-90,120 -55,80 55,80 90,120 90,200 55,235 -55,235 -90,200" fill="url(#foil)" stroke="#5a3d10" stroke-width="4"/>
<path d="M-70 120 h140 M-70 160 h140 M-70 200 h140" stroke="#fff3c4" stroke-opacity="0.35" stroke-width="3"/>
<circle cx="0" cy="0" r="172" fill="#5a5a68"/>
<circle cx="0" cy="0" r="164" fill="url(#dishface)"/>
<circle cx="0" cy="0" r="122" fill="none" stroke="#9c9cab" stroke-width="3" opacity="0.7"/>
<circle cx="0" cy="0" r="78" fill="none" stroke="#9c9cab" stroke-width="3" opacity="0.6"/>
<path d="M-118 -80 a150 150 0 0 1 120 -72" fill="none" stroke="#fff" stroke-width="12" stroke-linecap="round" opacity="0.8"/>
{feed}
<rect x="-18" y="-26" width="36" height="40" rx="8" fill="url(#metal)"/>
{tx}"""


def earth(r: float = 100) -> str:
    """Earth at (0,0) with radius r, slowly turning continents."""
    land = ("M-40 -60 q30 -20 50 0 q10 25 -10 40 q-25 10 -30 35 q-20 -10 -25 -35 q-5 -25 15 -40 z "
            "M30 10 q25 -5 40 15 q5 30 -20 45 q-25 0 -30 -25 z M-90 20 q15 -10 25 5 q-5 20 -25 15 z")
    sc = r / 100
    return (f'<circle r="{r * 1.12:.0f}" fill="#5fb8ff" opacity="0.25" filter="url(#soft)"/>'
            f'<clipPath id="eclip{int(r)}"><circle r="{r}"/></clipPath>'
            f'<circle r="{r}" fill="url(#ocean)"/>'
            f'<g clip-path="url(#eclip{int(r)})"><g transform="scale({sc:.2f})">'
            f'<g><animateTransform attributeName="transform" type="translate" values="-60 0;60 0" dur="8s" repeatCount="indefinite"/>'
            f'<path d="{land}" fill="#3fae6a"/><path d="{land}" fill="#3fae6a" transform="translate(-200 0)"/>'
            f'<path d="{land}" fill="#3fae6a" transform="translate(200 0)"/></g>'
            f'<path d="M-70 -30 q40 -12 80 0 M-30 50 q40 -10 90 2" stroke="#fff" stroke-width="9" fill="none" opacity="0.55" stroke-linecap="round"/>'
            f'</g></g>'
            f'<circle r="{r}" fill="none" stroke="#bfe6ff" stroke-width="{max(3, r * 0.04):.0f}" opacity="0.6"/>')


def dsn_dish(tilt: float = -32) -> str:
    """A Deep Space Network ground antenna; (0,0) = ground centre, about 460 tall, dish faces upper right."""
    return f"""{shadow(0, 6, 210, 22)}
<polygon points="-120,0 -80,-150 80,-150 120,0" fill="url(#concrete)"/>
<rect x="-120" y="-12" width="240" height="14" rx="4" fill="#6c6c78"/>
<polygon points="-70,-150 -40,-250 40,-250 70,-150" fill="url(#steel)"/>
<g transform="translate(0 -275) rotate({tilt})">
  <path d="M-200 0 q200 120 400 0 z" fill="#7c7c8a"/>
  <ellipse cx="0" cy="0" rx="200" ry="58" fill="url(#dishface)" stroke="#6a6a78" stroke-width="5"/>
  <ellipse cx="0" cy="2" rx="140" ry="38" fill="none" stroke="#9c9cab" stroke-width="3"/>
  <ellipse cx="0" cy="3" rx="70" ry="18" fill="none" stroke="#9c9cab" stroke-width="3"/>
  <line x1="-120" y1="20" x2="0" y2="-150" stroke="#a5a5b2" stroke-width="7"/>
  <line x1="120" y1="20" x2="0" y2="-150" stroke="#a5a5b2" stroke-width="7"/>
  <line x1="0" y1="45" x2="0" y2="-150" stroke="#a5a5b2" stroke-width="7"/>
  <ellipse cx="0" cy="-152" rx="26" ry="10" fill="#e8e8ef"/>
</g>"""


def computer(lamps: str = "fa", rows: str = "") -> str:
    """The 1970s flight data computer: a metal box 420x300 at (0,0) with lamps, switches and a memory window."""
    lamp = "".join(
        f'<circle cx="{40 + i * 34}" cy="{42 + j * 30}" r="9" class="{lamps}">'
        f'<animate attributeName="opacity" values="1;0.15;1" begin="{(i * 7 + j * 3) % 10 * 0.09:.2f}s" dur="{0.6 + (i + j) % 3 * 0.25:.2f}s" repeatCount="indefinite"/></circle>'
        for i in range(6) for j in range(2))
    sw = "".join(
        f'<rect x="{34 + i * 30}" y="250" width="16" height="22" rx="4" fill="#2a2a32"/>'
        f'<rect x="{38 + i * 30}" y="{236 if i % 3 else 254}" width="8" height="22" rx="4" fill="#e8e8ef"/>' for i in range(12))
    return f"""{shadow(210, 316, 240, 20)}
<rect x="0" y="0" width="420" height="300" rx="22" fill="url(#metal)" stroke="#fff" stroke-opacity="0.3" stroke-width="4"/>
<rect x="10" y="8" width="400" height="8" rx="4" fill="#fff" opacity="0.12"/>
{lamp}
<rect x="250" y="24" width="150" height="70" rx="8" fill="#0a0a0d"/>
<text x="325" y="72" font-size="40" font-weight="700" text-anchor="middle" class="fa">FDS</text>
<rect x="24" y="110" width="372" height="114" rx="10" fill="url(#screen)" stroke="#000" stroke-width="4"/>
<clipPath id="fdsw"><rect x="24" y="110" width="372" height="114" rx="10"/></clipPath>
<g clip-path="url(#fdsw)"><g transform="translate(24 110)">{rows}</g></g>
{sw}"""


def memory_rows(scrambled: bool, fix_at: float | None = None, begin: float = 0.3) -> str:
    """Rows of settings inside the computer window (372x114). Scrambled rows sit out of place in red."""
    out = []
    offsets = [0, 50, -26, 60, 0, -30]
    for k in range(6):
        y = 10 + k * 17
        w = 300 - (k * 37) % 120
        dx = offsets[k] if scrambled else 0
        bad = scrambled and dx != 0
        col = RED if bad else "#8f7cff"
        anim = ""
        if bad and fix_at is not None:
            anim = (f'<animateTransform attributeName="transform" type="translate" from="{dx} 0" to="0 0" '
                    f'begin="{fix_at + k * 0.12:.2f}s" dur="0.35s" fill="freeze"/>'
                    f'<animate attributeName="fill" from="{RED}" to="#8f7cff" begin="{fix_at + k * 0.12:.2f}s" dur="0.35s" fill="freeze"/>')
        elif bad:
            anim = (f'<animateTransform attributeName="transform" type="translate" values="0 0;{dx} 0" '
                    f'begin="{begin + k * 0.15:.2f}s" dur="0.4s" fill="freeze"/>')
        start = f'transform="translate({dx} 0)"' if bad and fix_at is not None else ""
        out.append(f'<rect x="{36}" y="{y}" width="{w}" height="11" rx="5" fill="{"#8f7cff" if not bad or fix_at is None else RED}" {start}>{anim}'
                   + (f'<animate attributeName="fill" from="#8f7cff" to="{RED}" begin="{begin + k * 0.15:.2f}s" dur="0.4s" fill="freeze"/>' if bad and fix_at is None else "")
                   + '</rect>')
        out.append(f'<text x="18" y="{y + 11}" font-size="13" text-anchor="middle" fill="#8f8f9c">{k + 1}</text>')
    return "".join(out)


def notes(year: str = "1981") -> str:
    """A stack of yellowed 1981 notes in a binder, 380x460 at (0,0)."""
    typed = "".join(
        f'<rect x="50" y="{150 + k * 34}" width="{260 - (k * 53) % 110}" height="12" rx="4" fill="#3a3122" opacity="0.65"/>'
        for k in range(8))
    rings = "".join(f'<circle cx="22" cy="{80 + k * 140}" r="12" fill="none" stroke="#9c9cab" stroke-width="7"/>' for k in range(3))
    return f"""{shadow(190, 470, 220, 20)}
<rect x="18" y="14" width="370" height="460" rx="10" fill="#b9a26e" transform="rotate(3 190 240)"/>
<rect x="6" y="6" width="370" height="460" rx="10" fill="#c9b47e" transform="rotate(-2 190 240)"/>
<rect x="0" y="0" width="370" height="460" rx="10" fill="url(#oldpaper)" stroke="#8a7448" stroke-width="3"/>
<rect x="250" y="-26" width="100" height="56" rx="8" fill="{GOLD}"/>
<text x="300" y="14" font-size="34" font-weight="700" text-anchor="middle" style="fill:#2a1d08">{year}</text>
<text x="50" y="96" font-size="34" font-weight="700" style="fill:#2a1d08">VOYAGER 1</text>
<rect x="50" y="112" width="200" height="6" rx="3" fill="#2a1d08"/>
{typed}
<circle cx="300" cy="400" r="34" fill="none" stroke="#b33a2a" stroke-width="5" opacity="0.7"/>
{rings}"""


def packets(x0: float, y0: float, x1: float, y1: float, n: int = 4, dur: float = 1.6, begin: float = 0,
            stop: float | None = None, cls: str = "fa", size: float = 26) -> str:
    """Little square data packets flowing from (x0,y0) to (x1,y1); they stop being sent at `stop`."""
    out = []
    end = f'<set attributeName="visibility" to="hidden" begin="{stop}s"/>' if stop is not None else ""
    for i in range(n):
        b = begin + i * dur / n
        out.append(f'<rect x="{-size / 2}" y="{-size / 2}" width="{size}" height="{size}" rx="5" class="{cls}" opacity="0">'
                   f'<animateMotion path="M{x0} {y0} L{x1} {y1}" begin="{b:.2f}s" dur="{dur}s" repeatCount="indefinite"/>'
                   f'<animate attributeName="opacity" values="0;1;1;0" keyTimes="0;0.1;0.85;1" begin="{b:.2f}s" dur="{dur}s" repeatCount="indefinite"/>'
                   f'{end}</rect>')
    return "".join(out)


def pulse(path: str, begin: float, dur: float, cls: str = "fa2", r: float = 18, repeat: bool = False) -> str:
    rep = 'repeatCount="indefinite"' if repeat else 'fill="freeze"'
    return (f'<circle r="{r}" class="{cls}" filter="url(#glow)" opacity="0">'
            f'<set attributeName="opacity" to="1" begin="{begin}s"/>'
            f'<animateMotion path="{path}" begin="{begin}s" dur="{dur}s" {rep}/></circle>')


def tone(x0: float, x1: float, y: float, amp: float = 26, period: float = 70, cls: str = "sa", width: float = 7,
         extra: str = "") -> str:
    """A clean scrolling sine: the carrier signal."""
    return (f'<path d="{sine(x0 - 2 * period, x1 + 2 * period, y, amp, period)}" class="nf {cls}" stroke-width="{width}" '
            f'stroke-linecap="round" {extra}><animateTransform attributeName="transform" type="translate" from="0 0" '
            f'to="{period} 0" dur="0.7s" repeatCount="indefinite"/></path>')


def scene(name: str, body: str) -> None:
    save(SLUG, name, EXTRA_DEFS + body)


CHECK = '<circle r="34" fill="#3ddc84"/><path d="M-15 0 l10 12 l20 -24" fill="none" stroke="#fff" stroke-width="9" stroke-linecap="round" stroke-linejoin="round"/>'
CROSS = f'<circle r="44" fill="{RED}"/><path d="M-18 -18 L18 18 M18 -18 L-18 18" stroke="#fff" stroke-width="11" stroke-linecap="round"/>'

# 1. Hook: sixteen billion miles away, only a hum for four weeks ------------------------------------
scene("hook", f"""{STARS}
<defs><clipPath id="hk"><rect x="0" y="0" width="1000" height="1000"/></clipPath></defs>
<path d="M170 800 Q 420 620 610 430" class="nf sw" stroke-width="4" stroke-dasharray="6 16" opacity="0.4"/>
<g clip-path="url(#hk)" opacity="0">{fade(0.8, 0.5)}
  <g transform="translate(395 615) rotate(-42)">{tone(-170, 170, 0, 18, 60, "sa", 6)}</g>
</g>
{place(170, 810, 0.85, earth(100))}
{bob(place(640, 330, 0.95, voyager()), 10, 4)}
{appear(label(170, 960, "Earth", 44), 0.3)}
{badge(640, 900, "16 BILLION MILES", 1.2)}
""")

# 2. So how do you fix a computer a full light-day away? ------------------------------------------
scene("question", f"""{STARS}
{place(150, 520, 0.75, earth(100))}
{place(810, 470, 0.5, voyager())}
<path d="M260 520 H690" class="nf sw" stroke-width="5" stroke-dasharray="10 14" opacity="0.5"/>
{pulse("M260 520 H690", 0.4, 3.5, "fa2", 16, True)}
<path d="M270 640 v-24 M270 628 H680 M680 640 v-24" class="nf sw" stroke-width="6" stroke-linecap="round"/>
{appear('<text x="475" y="720" font-size="80" text-anchor="middle" class="display fa2">1 LIGHT-DAY</text>', 0.6)}
{pop(475, 300, '<circle r="90" class="fa"/><text y="56" font-size="170" font-weight="700" text-anchor="middle" style="fill:#0a0a0a">?</text>', 1.2)}
""")

# 3. You restart it, using notes from 1981 ---------------------------------------------------------
scene("answer", f"""
{place(40, 300, 1.05, computer(rows=memory_rows(False)))}
<g transform="translate(260 175)"><circle r="78" fill="#0a0a0d" stroke="#fff" stroke-opacity="0.3" stroke-width="4"/>
  <g filter="url(#glow)">{power_icon(42, "sa2", 13)}<animate attributeName="opacity" values="1;0.2;1" dur="1.2s" repeatCount="indefinite"/></g></g>
{bob(place(600, 230, 0.85, notes()), 8, 3.4)}
{appear(label(260, 720, "Restart", 50, "fa2"), 0.4)}
{appear(label(760, 720, "Old notes", 50, "fa"), 1.0)}
""")

# 4. Nov 14: Voyager stops sending its data --------------------------------------------------------
scene("silent", f"""{STARS}
{place(400, 420, 0.85, voyager())}
{packets(560, 380, 960, 180, 5, 1.4, 0, stop=1.6, size=30)}
{pop(800, 300, CROSS, 1.7)}
{badge(500, 880, "NOV 14: DATA STOPS", 1.9, "fa2")}
""")

# 5. A dish in Australia still heard a carrier tone with nothing on it -----------------------------
scene("carrier", f"""
{place(270, 880, 1.2, dsn_dish())}
<defs><clipPath id="cw"><rect x="480" y="120" width="440" height="230" rx="20"/></clipPath></defs>
<g clip-path="url(#cw)" opacity="0">{fade(0.4, 0.4)}
  <g transform="rotate(-32 700 235)">{tone(420, 980, 235, 34, 80, "sa", 9)}</g>
</g>
<g transform="translate(585 470) scale(1.2)">
  <rect x="0" y="0" width="320" height="230" rx="22" fill="url(#metal)" stroke="#fff" stroke-opacity="0.3" stroke-width="4"/>
  <rect x="16" y="16" width="288" height="150" rx="10" fill="url(#screen)"/>
  <defs><clipPath id="sc"><rect x="16" y="16" width="288" height="150" rx="10"/></clipPath></defs>
  <g clip-path="url(#sc)">{tone(16, 304, 91, 40, 72, "sa", 6)}</g>
  <text x="160" y="212" font-size="38" font-weight="700" text-anchor="middle" class="fa2" opacity="0">{fade(1.4)}NO DATA</text>
</g>
{appear(label(500, 960, "Canberra, Australia", 44), 0.8)}
""")

# 6. That tone meant the antenna and transmitter still worked --------------------------------------
scene("alive", f"""{STARS}
<path d="M620 420 L180 800" class="nf sa" stroke-width="10" stroke-dasharray="4 22" stroke-linecap="round" opacity="0.8">
  <animate attributeName="stroke-dashoffset" from="0" to="-52" dur="0.6s" repeatCount="indefinite"/></path>
{place(160, 820, 0.7, earth(100))}
{place(620, 380, 0.75, voyager())}
{pop(460, 170, CHECK, 0.8)}
{appear(label(510, 184, "Antenna", 46, anchor="start"), 0.8)}
{pop(560, 720, CHECK, 1.4)}
{appear(label(610, 734, "Transmitter", 46, anchor="start"), 1.4)}
""")

# 7. The fault was in the flight data subsystem that packs data for the radio ----------------------
scene("fds", f"""
{place(40, 300, 1.1, computer(lamps="fa2", rows=memory_rows(False)))}
{packets(510, 470, 760, 470, 4, 1.4, 0.3, size=30)}
<g transform="translate(760 360)">
  <rect x="0" y="0" width="190" height="220" rx="20" fill="url(#steel)"/>
  <rect x="24" y="30" width="142" height="70" rx="10" fill="#0a0a0d"/>
  <g transform="translate(95 65)">{''.join(f'<rect x="{-50 + i * 22}" y="{-14 + abs(2 - i) * 6}" width="12" height="{28 - abs(2 - i) * 12}" rx="3" class="fa"/>' for i in range(5))}</g>
  <circle cx="95" cy="160" r="34" fill="#5a5a68"/><circle cx="95" cy="160" r="12" fill="#2a2a32"/>
</g>
{waves(855, 330, "sa", 3, 30, 170, 1.6, 6)}
{appear(label(270, 740, "Flight data subsystem", 46, "fa2"), 0.4)}
{appear(label(855, 650, "Radio", 46), 0.8)}
""")

# 8. But here's the part most people miss: every question takes two days ---------------------------
def calendar(day: str, begin: float) -> str:
    return (f'<g opacity="0">{fade(begin, 0.25)}'
            f'<rect x="0" y="0" width="260" height="280" rx="24" fill="url(#paper)"/>'
            f'<rect x="0" y="0" width="260" height="80" rx="24" class="fa2"/><rect x="0" y="50" width="260" height="30" class="fa2"/>'
            f'<circle cx="70" cy="0" r="12" fill="#55555f"/><circle cx="190" cy="0" r="12" fill="#55555f"/>'
            f'<text x="130" y="58" font-size="40" font-weight="700" text-anchor="middle" style="fill:#0a0a0a">DAY</text>'
            f'<text x="130" y="230" font-size="150" font-weight="700" text-anchor="middle" style="fill:#16161c">{day}</text></g>')


scene("twodays", f"""{STARS}
{place(150, 250, 0.55, earth(100))}
{place(860, 250, 0.32, voyager())}
<path d="M220 250 H780" class="nf sw" stroke-width="4" stroke-dasharray="8 14" opacity="0.4"/>
{pulse("M220 250 H780 H220", 0.3, 3.4, "fa2", 15, True)}
<g transform="translate(220 420)">{shadow(130, 300, 150, 16)}{calendar("1", 0.4)}</g>
<g transform="translate(520 420)">{shadow(130, 300, 150, 16)}{calendar("2", 1.6)}</g>
{badge(500, 830, "2 DAYS PER QUESTION", 2.2)}
""")

# 9. A command takes over a day to get there, and the reply another day back -----------------------
scene("trip", f"""{STARS}
{place(140, 500, 0.7, earth(100))}
{place(240, 680, 0.3, dsn_dish())}
{place(850, 500, 0.4, voyager())}
<path d="M240 420 H720" class="nf sa" stroke-width="5" stroke-dasharray="8 14" opacity="0.6"/>
<path d="M720 580 H240" class="nf sa2" stroke-width="5" stroke-dasharray="8 14" opacity="0.6"/>
{pulse("M240 420 H720", 0.3, 1.6, "fa", 18)}
{pulse("M720 580 H240", 2.0, 1.6, "fa2", 18)}
{appear(label(480, 380, "Command: over 1 day", 44, "fa"), 0.3)}
{appear(label(500, 660, "Reply: over 1 day", 44, "fa2"), 2.0)}
""")

# 10. The team dug up notes from 1981, when Voyager went quiet the same way -------------------------
scene("notes1981", f"""
{place(300, 200, 1.15, notes())}
<g><animateTransform attributeName="transform" type="translate" values="0 0;-120 120;0 220;0 0" dur="4s" repeatCount="indefinite"/>
  <g transform="translate(700 330)">
    <circle r="95" fill="#bfe6ff" fill-opacity="0.18" stroke="#2a2a32" stroke-width="22"/>
    <circle r="95" fill="none" stroke="url(#steel)" stroke-width="12"/>
    <line x1="68" y1="68" x2="150" y2="150" stroke="#2a2a32" stroke-width="30" stroke-linecap="round"/>
    <path d="M-50 -40 a65 65 0 0 1 40 -30" fill="none" stroke="#fff" stroke-width="9" stroke-linecap="round" opacity="0.7"/>
  </g>
</g>
{appear(label(500, 880, "Went quiet the same way", 50, "fa2"), 0.5)}
""")

# 11. The culprit: state vectors, a list of settings, knocked out of place -------------------------
scene("vectors", f"""
{place(80, 220, 2.0, computer(rows=memory_rows(True, None, 0.6)))}
{appear(label(500, 140, "State vectors", 58, "fa2"), 0.3)}
{badge(500, 900, "OUT OF PLACE", 1.6, "fa2")}
""")

# 12. Engineers reset the computer and fixed the list; Dec 8 data flowed again ----------------------
scene("reset", f"""{STARS}
{place(40, 360, 1.0, computer(rows=memory_rows(True, 1.0)))}
<g transform="translate(250 240)"><circle r="66" fill="#0a0a0d" stroke="#fff" stroke-opacity="0.3" stroke-width="4"/>
  <g filter="url(#glow)">{power_icon(36, "sa", 12)}</g>
  <circle r="66" fill="none" stroke="{GREEN}" stroke-width="8" opacity="0">{fade(0.6, 0.2)}</circle></g>
{packets(480, 510, 730, 510, 4, 1.3, 1.8, size=30)}
{place(830, 510, 0.85, earth(100))}
{badge(500, 900, "DEC 8: DATA BACK", 2.4)}
""")

# 13. Science data stays off until the team checks the whole memory ---------------------------------
dump = "".join(
    f'<text x="0" y="0" font-size="30" font-family="monospace" class="fa" opacity="0">'
    f'{" ".join(f"{random.randint(0, 255):02X}" for _ in range(6))}'
    f'<animateMotion path="M0 0 V-330" begin="{i * 0.45:.2f}s" dur="2.7s" repeatCount="indefinite"/>'
    f'<animate attributeName="opacity" values="0;1;1;0" keyTimes="0;0.1;0.8;1" begin="{i * 0.45:.2f}s" dur="2.7s" repeatCount="indefinite"/></text>'
    for i in range(6))
scene("memory", f"""{STARS}
{place(300, 420, 0.95, voyager(science_on=False))}
<g transform="translate(660 420)">{dump}</g>
{pop(600, 770, f'<rect x="-80" y="-40" width="160" height="80" rx="20" fill="{RED}"/><text y="18" font-size="50" font-weight="700" text-anchor="middle">OFF</text>', 1.0)}
{appear(label(300, 880, "Science data", 46, "fa2"), 1.0)}
{appear(label(780, 880, "Full memory check", 46, "fa"), 0.4)}
""")

# 14. Payoff: almost fifty years after launch, the oldest fix still works --------------------------
scene("payoff", f"""{STARS}
{waves(520, 400, "sa", 3, 180, 460, 2.4, 6)}
{bob(place(520, 400, 1.0, voyager()), 10, 4)}
<g transform="translate(160 160)"><circle r="78" fill="#0a0a0d" stroke="#fff" stroke-opacity="0.35" stroke-width="4"/>
  <g filter="url(#glow)">{power_icon(42, "sa2", 13)}<animate attributeName="opacity" values="1;0.2;1;1" dur="1.6s" repeatCount="indefinite"/></g></g>
{appear('<text x="500" y="890" font-size="80" text-anchor="middle" class="display fw">OFF, THEN ON AGAIN</text>', 1.0)}
""")
