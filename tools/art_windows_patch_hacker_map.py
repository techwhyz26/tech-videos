"""Illustrations for the 'windows-patch-hacker-map' video. Run:  python tools/art_windows_patch_hacker_map.py

NemesIIS (CVE-2026-142748): one crafted web request takes over Windows web servers (IIS + ASP.NET).
Reported Dec 2, patched Dec 8, reversed within hours, exploited from Dec 9 on about 1,579 servers
(source: CSO Online).

Objects (server rack, browser window, code panel, laptop, person, calendar, terminal, memory stick,
magnifier, stopwatch, coin, key, request packet) are drawn once in their own coordinates and placed
with place(), so every scene can reuse them at any size.
"""
from artlib import appear, badge, bob, draw, fade, label, pop, save, shadow, waves

SLUG = "windows-patch-hacker-map"
RED = "#ff3b4a"
GREEN = "#3dff8f"
GOLD = "#ffc93d"
MONO = 'font-family="monospace"'


def place(x: float, y: float, s: float, inner: str) -> str:
    return f'<g transform="translate({x} {y}) scale({s})">{inner}</g>'


def esc(t: str) -> str:
    return t.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def blink(dur: float = 0.8, begin: float = 0) -> str:
    return (f'<animate attributeName="opacity" values="1;0.25;1" begin="{begin}s" dur="{dur}s" '
            f'repeatCount="indefinite"/>')


def turn_red(begin: float) -> str:
    """Child animation that switches a shape's fill to red at `begin`."""
    return f'<set attributeName="fill" to="{RED}" begin="{begin}s" fill="freeze"/>'


# ---------------------------------------------------------------------------------------------
# Objects
# ---------------------------------------------------------------------------------------------
def server(hack_at: float | None = None, shade: bool = True) -> str:
    """A server tower at (0,0), 300 wide x 520 tall. LEDs blink green; from `hack_at` they go red
    and a red glow pulses around the case."""
    units = []
    for k in range(5):
        y = 40 + k * 92
        leds = "".join(
            f'<circle cx="{228 + i * 22}" cy="{y + 40}" r="8" fill="{GREEN}">'
            f'{turn_red(hack_at + k * 0.08) if hack_at is not None else ""}{blink(0.5 + 0.13 * ((i + k) % 3), 0.1 * i)}</circle>'
            for i in range(3))
        slots = "".join(f'<rect x="{28 + j * 34}" y="{y + 18}" width="24" height="44" rx="4" fill="#0d0d12"/>'
                        for j in range(5))
        units.append(f'<rect x="14" y="{y}" width="272" height="80" rx="10" fill="#2b2b35" stroke="#fff" '
                     f'stroke-opacity="0.12" stroke-width="2"/>{slots}{leds}')
    glow = ""
    if hack_at is not None:
        glow = (f'<rect x="-14" y="-14" width="328" height="548" rx="34" fill="none" stroke="{RED}" stroke-width="10" '
                f'opacity="0" filter="url(#glow)"><animate attributeName="opacity" values="0;0.9;0.3;0.9" '
                f'keyTimes="0;0.2;0.6;1" begin="{hack_at}s" dur="1.2s" fill="freeze"/></rect>')
    sh = shadow(150, 540, 190, 20) if shade else ""
    return (f'{sh}{glow}<rect x="0" y="0" width="300" height="520" rx="22" fill="url(#metal)" stroke="#fff" '
            f'stroke-opacity="0.3" stroke-width="4"/><rect x="10" y="8" width="280" height="10" rx="5" fill="#fff" '
            f'opacity="0.12"/>{"".join(units)}<rect x="30" y="508" width="50" height="22" rx="6" fill="#141418"/>'
            f'<rect x="220" y="508" width="50" height="22" rx="6" fill="#141418"/>')


def browser(w: float, h: float, url: str, body: str = "", url_cls: str = "fw", url_size: float = 34) -> str:
    """A browser window at (0,0); `body` drawn in its own coordinates below the address bar (y=110)."""
    return (f'{shadow(w / 2, h + 20, w * 0.45, 18)}'
            f'<rect x="0" y="0" width="{w}" height="{h}" rx="24" fill="url(#screen)" stroke="#fff" stroke-opacity="0.3" stroke-width="4"/>'
            f'<rect x="0" y="0" width="{w}" height="96" rx="24" fill="#2c2c36"/><rect x="0" y="60" width="{w}" height="36" fill="#2c2c36"/>'
            + "".join(f'<circle cx="{34 + i * 30}" cy="48" r="10" fill="{c}"/>' for i, c in enumerate(("#ff5f57", "#febc2e", "#28c840")))
            + f'<rect x="130" y="22" width="{w - 160}" height="52" rx="26" fill="#14141a"/>'
            f'<text x="160" y="{48 + url_size * 0.36:.0f}" font-size="{url_size}" {MONO} class="{url_cls}">{url}</text>'
            f'<g transform="translate(0 110)">{body}</g>')


def code_lines(x: float, y: float, w: float, n: int, gap: float = 40, seed: int = 0,
               hot: int | None = None, hot_fill: str = RED, hot_begin: float = 0.5) -> str:
    """Rows of code as coloured bars. Row `hot` lights up in `hot_fill` at `hot_begin`."""
    out = []
    widths = [0.8, 0.55, 0.7, 0.4, 0.9, 0.6, 0.5, 0.75, 0.45, 0.65]
    for i in range(n):
        ind = 30 if (i + seed) % 3 == 1 else (60 if (i + seed) % 5 == 2 else 0)
        bw = (w - ind) * widths[(i + seed) % len(widths)]
        out.append(f'<rect x="{x + ind}" y="{y + i * gap}" width="{bw * 0.25:.0f}" height="16" rx="6" fill="#c792ea" opacity="0.8"/>'
                   f'<rect x="{x + ind + bw * 0.28:.0f}" y="{y + i * gap}" width="{bw * 0.72:.0f}" height="16" rx="6" fill="#fff" opacity="0.32"/>')
        if i == hot:
            out.append(f'<rect x="{x - 14}" y="{y + i * gap - 10}" width="{w + 28}" height="36" rx="8" fill="{hot_fill}" opacity="0">'
                       f'{fade(hot_begin, 0.3, 0.55)}</rect>')
    return "".join(out)


def code_panel(w: float, h: float, title: str, n: int, seed: int = 0, hot: int | None = None,
               hot_fill: str = RED, hot_begin: float = 0.5, title_cls: str = "fw") -> str:
    """A code file panel at (0,0) with a title tab."""
    return (f'{shadow(w / 2, h + 18, w * 0.45, 16)}'
            f'<rect x="0" y="0" width="{w}" height="{h}" rx="22" fill="url(#screen)" stroke="#fff" stroke-opacity="0.3" stroke-width="4"/>'
            f'<rect x="0" y="0" width="{w}" height="70" rx="22" fill="#2c2c36"/><rect x="0" y="40" width="{w}" height="30" fill="#2c2c36"/>'
            f'<text x="30" y="50" font-size="36" font-weight="700" class="{title_cls}">{title}</text>'
            f'{code_lines(36, 110, w - 72, n, (h - 140) / n, seed, hot, hot_fill, hot_begin)}')


def laptop(screen: str = "", w: float = 420) -> str:
    """A laptop at (0,0) = top-left of the lid; screen content in its own coordinates (w-40 x h-40)."""
    h = w * 0.62
    return (f'{shadow(w / 2, h + 46, w * 0.62, 18)}'
            f'<rect x="0" y="0" width="{w}" height="{h}" rx="18" fill="url(#metal)" stroke="#fff" stroke-opacity="0.3" stroke-width="4"/>'
            f'<rect x="16" y="16" width="{w - 32}" height="{h - 32}" rx="8" fill="url(#screen)"/>'
            f'<g transform="translate(20 20)">{screen}</g>'
            f'<path d="M-50 {h + 6} h{w + 100} l-30 30 h-{w + 40} z" fill="url(#steel)"/>'
            f'<rect x="{w / 2 - 50}" y="{h + 6}" width="100" height="10" rx="5" fill="#8f8f9a"/>')


def person(shirt: str = "fa2", hood: bool = False) -> str:
    """A standing person at (0,0) = feet centre, about 520 tall, facing right."""
    hair = (f'<path d="M-82 -440 q0 -110 82 -112 q82 2 82 112 q-20 -40 -82 -44 q-62 4 -82 44 z" fill="#20242c"/>'
            if hood else '<path d="M-64 -470 q4 -66 70 -64 q56 2 62 56 q-38 -26 -132 8 z" fill="#2a1d18"/>')
    return f"""{shadow(0, 8, 120, 16)}
<rect x="-52" y="-230" width="42" height="236" rx="20" fill="#2b3550"/>
<rect x="10" y="-230" width="42" height="236" rx="20" fill="#2b3550"/>
<path d="M-82 -230 q0 -150 82 -158 q82 8 82 158 z" class="{shirt}"/>
<path d="M60 -350 q60 40 64 120" fill="none" stroke="#f2c6a0" stroke-width="30" stroke-linecap="round"/>
<path d="M-60 -350 q-40 60 -40 130" fill="none" stroke="#f2c6a0" stroke-width="30" stroke-linecap="round"/>
<rect x="-16" y="-410" width="32" height="34" rx="10" fill="#e8b48c"/>
<circle cx="0" cy="-458" r="64" fill="#f2c6a0"/>{hair}
<circle cx="34" cy="-458" r="8" fill="#1a1a1a"/>
<path d="M30 -424 q14 6 24 -2" fill="none" stroke="#7a3f30" stroke-width="5" stroke-linecap="round"/>"""


def calendar(day: str, month: str = "DEC", s: float = 1) -> str:
    """A desk calendar page centred on (0,0), 240x260."""
    return (f'<g transform="scale({s})">{shadow(0, 140, 130, 14)}'
            f'<rect x="-120" y="-120" width="240" height="250" rx="24" fill="url(#paper)"/>'
            f'<path d="M-120 -96 q0 -24 24 -24 h192 q24 0 24 24 v40 h-240 z" fill="{RED}"/>'
            f'<text x="0" y="-70" font-size="42" font-weight="700" text-anchor="middle" fill="#fff">{month}</text>'
            f'<text x="0" y="80" font-size="130" font-weight="700" text-anchor="middle" style="fill:#1a1a22">{day}</text>'
            f'<rect x="-80" y="-136" width="16" height="40" rx="8" fill="#8f8f9a"/><rect x="64" y="-136" width="16" height="40" rx="8" fill="#8f8f9a"/></g>')


def magnifier(s: float = 1) -> str:
    """A magnifying glass; lens centred on (0,0), r=90."""
    return (f'<g transform="scale({s})"><line x1="66" y1="66" x2="160" y2="160" stroke="#6b4a32" stroke-width="34" stroke-linecap="round"/>'
            f'<circle r="90" fill="#fff" fill-opacity="0.1" stroke="url(#steel)" stroke-width="20"/>'
            f'<path d="M-50 -40 a64 64 0 0 1 40 -40" fill="none" stroke="#fff" stroke-width="10" stroke-linecap="round" opacity="0.6"/></g>')


def packet(fill: str = RED) -> str:
    """A web request: a small glowing envelope of data centred on (0,0)."""
    return (f'<g filter="url(#glow)"><rect x="-44" y="-30" width="88" height="60" rx="10" fill="{fill}"/>'
            f'<path d="M-44 -26 L0 6 L44 -26" fill="none" stroke="#fff" stroke-width="6" stroke-linejoin="round"/></g>')


def fly(path: str, inner: str, begin: float, dur: float = 0.9, repeat: bool = False) -> str:
    """Moves `inner` (drawn around the origin) along `path`."""
    rc = 'repeatCount="indefinite"' if repeat else 'fill="freeze"'
    return (f'<g opacity="0"><set attributeName="opacity" to="1" begin="{begin}s"/>'
            f'<animateMotion path="{path}" begin="{begin}s" dur="{dur}s" {rc}/>{inner}</g>')


def terminal(w: float, h: float, lines: list[tuple[str, str]], begin: float = 0.4, step: float = 0.45,
             size: float = 38, title: str = "web shell") -> str:
    """A command window at (0,0); each (text, colour) line types in one after another."""
    rows = []
    for i, (text, col) in enumerate(lines):
        y = 130 + i * size * 1.5
        b = begin + i * step
        rows.append(f'<clipPath id="tm{i}{int(w)}"><rect x="30" y="{y - size}" width="0" height="{size * 1.4}">'
                    f'<animate attributeName="width" from="0" to="{w - 60}" begin="{b}s" dur="{step * 0.9:.2f}s" fill="freeze"/></rect></clipPath>'
                    f'<text x="30" y="{y}" font-size="{size}" {MONO} style="fill:{col}" clip-path="url(#tm{i}{int(w)})">{esc(text)}</text>')
    return (f'{shadow(w / 2, h + 18, w * 0.45, 16)}'
            f'<rect x="0" y="0" width="{w}" height="{h}" rx="20" fill="#07070a" stroke="#fff" stroke-opacity="0.3" stroke-width="4"/>'
            f'<rect x="0" y="0" width="{w}" height="64" rx="20" fill="#2c2c36"/><rect x="0" y="40" width="{w}" height="24" fill="#2c2c36"/>'
            f'<text x="{w / 2}" y="44" font-size="30" text-anchor="middle" fill="#ddd" {MONO}>{title}</text>'
            + "".join(rows))


def coin(r: float = 56) -> str:
    """A spinning gold coin centred on (0,0)."""
    return (f'<g><animateTransform attributeName="transform" type="scale" values="1 1;0.15 1;1 1" dur="1.1s" repeatCount="indefinite"/>'
            f'<circle r="{r}" fill="{GOLD}"/><circle r="{r * 0.74}" fill="none" stroke="#b8860b" stroke-width="6"/>'
            f'<text y="{r * 0.36:.0f}" font-size="{r:.0f}" font-weight="700" text-anchor="middle" style="fill:#8a5a00">₿</text></g>')


def key(s: float = 1, fill: str = GOLD) -> str:
    """A door key pointing right, bow centred on (0,0)."""
    return (f'<g transform="scale({s})"><circle r="44" fill="{fill}"/><circle r="18" fill="#0a0a0a"/>'
            f'<rect x="36" y="-12" width="150" height="24" rx="6" fill="{fill}"/>'
            f'<rect x="146" y="10" width="18" height="34" rx="4" fill="{fill}"/><rect x="112" y="10" width="18" height="24" rx="4" fill="{fill}"/></g>')


def cloud(s: float = 1) -> str:
    return (f'<g transform="scale({s})"><path d="M-120 40 a60 60 0 0 1 10 -118 a80 80 0 0 1 150 -20 a64 64 0 0 1 80 138 z" '
            f'fill="url(#steel)"/></g>')


def ram(old: bool = True, begin: float = 0.6) -> str:
    """A memory stick at (0,0), 520x150, with chips. If `old`, the chips glow red: old code still loaded."""
    chips = "".join(
        f'<rect x="{30 + i * 118}" y="26" width="96" height="70" rx="8" fill="#15151b"/>'
        + (f'<rect x="{36 + i * 118}" y="32" width="84" height="58" rx="6" fill="{RED}" opacity="0">'
           f'<animate attributeName="opacity" values="0;0.85;0.4;0.85" keyTimes="0;0.3;0.6;1" begin="{begin + i * 0.12}s" dur="1.2s" fill="freeze"/></rect>' if old else "")
        for i in range(4))
    pins = "".join(f'<rect x="{24 + i * 16}" y="122" width="9" height="26" fill="{GOLD}"/>' for i in range(30))
    return (f'{shadow(260, 175, 280, 16)}<rect x="0" y="0" width="520" height="130" rx="10" fill="#1d6b3f"/>'
            f'<rect x="0" y="0" width="520" height="14" rx="7" fill="#fff" opacity="0.12"/>{chips}{pins}'
            f'<rect x="250" y="118" width="20" height="34" fill="#040a07"/>')


def stopwatch(s: float = 1, dur: float = 2.0) -> str:
    """A stopwatch with a sweeping hand, centred on (0,0), r=150."""
    ticks = "".join(f'<line x1="0" y1="-128" x2="0" y2="-110" stroke="#1a1a22" stroke-width="8" transform="rotate({a})"/>'
                    for a in range(0, 360, 30))
    return (f'<g transform="scale({s})">{shadow(0, 180, 150, 16)}'
            f'<rect x="-26" y="-200" width="52" height="40" rx="8" fill="url(#steel)"/>'
            f'<rect x="-40" y="-214" width="80" height="22" rx="10" fill="{RED}"/>'
            f'<circle r="150" fill="url(#steel)"/><circle r="132" fill="url(#paper)"/>{ticks}'
            f'<line x1="0" y1="0" x2="0" y2="-112" stroke="{RED}" stroke-width="10" stroke-linecap="round">'
            f'<animateTransform attributeName="transform" type="rotate" from="0" to="360" dur="{dur}s" repeatCount="indefinite"/></line>'
            f'<circle r="14" fill="#1a1a22"/></g>')


def check(r: float = 44) -> str:
    return (f'<circle r="{r}" fill="{GREEN}"/><path d="M{-r * .4} 0 l{r * .28} {r * .32} l{r * .55} {-r * .62}" fill="none" '
            f'stroke="#04120a" stroke-width="{r * .24:.0f}" stroke-linecap="round" stroke-linejoin="round"/>')


def alert(r: float = 50) -> str:
    return (f'<circle r="{r}" fill="{RED}"/><text y="{r * 0.36:.0f}" font-size="{r * 1.3:.0f}" font-weight="700" '
            f'text-anchor="middle" fill="#fff">!</text>')


BAD_URL = '/app/<tspan fill="' + RED + '">%22%0A..%22</tspan>'


# ---------------------------------------------------------------------------------------------
# Scenes
# ---------------------------------------------------------------------------------------------

# 1. One weird web address takes over a Windows server. No password, no clicks --------------------
save(SLUG, "hook", f"""
{place(40, 90, 1, browser(560, 300, BAD_URL, code_lines(40, 40, 480, 3, 44, 2), url_size=32))}
{place(590, 330, 1, server(hack_at=1.3))}
{draw("M330 400 Q420 600 590 560", 0.3, 0.6, "nf sa", 6)}
{fly("M330 400 Q420 600 590 560", packet(), 0.4, 0.9)}
{waves(740, 590, "sa", 3, 40, 280, 1.6, 6, 0.6, start=1.3)}
{pop(740, 590, alert(70), 1.4)}
{badge(280, 800, "NO PASSWORD", 1.9, "fa")}
""")

# 2. Nearly sixteen hundred servers in just days ---------------------------------------------------
grid = []
for r in range(4):
    for c in range(8):
        x, y = 70 + c * 112, 170 + r * 160
        b = 0.3 + (r * 8 + c) * 0.06 + (0.1 if (r + c) % 2 else 0)
        grid.append(place(x, y, 0.27, server(hack_at=b, shade=False)))
save(SLUG, "question", f"""
{"".join(grid)}
{pop(500, 450, '<circle r="110" class="fa2"/><text y="68" font-size="200" font-weight="700" text-anchor="middle" style="fill:#0a0a0a">?</text>', 2.4)}
{appear(label(500, 860, "~1,600 servers, in days", 56, "display fw"), 1.2)}
""")

# 3. The fix itself works like a map ---------------------------------------------------------------
map_path = "M150 680 C200 560 320 620 360 500 S470 360 520 300"
save(SLUG, "map", f"""
<g transform="rotate(-4 330 470)">
{shadow(330, 800, 290, 22)}
<rect x="50" y="140" width="560" height="640" rx="20" fill="url(#paper)"/>
<rect x="50" y="140" width="560" height="100" rx="20" fill="#0078d4"/><rect x="50" y="200" width="560" height="40" fill="#0078d4"/>
<text x="330" y="208" font-size="46" font-weight="700" text-anchor="middle" fill="#fff">SECURITY UPDATE</text>
{"".join(f'<rect x="100" y="{290 + i * 52}" width="{[400, 280, 360, 230, 380, 310, 260, 340, 280][i]}" height="18" rx="8" fill="#b8b2a4"/>' for i in range(9))}
</g>
{draw(map_path, 0.1, 0.7, "nf", 12, f'stroke="{RED}"')}
{pop(530, 290, f'<path d="M-40 -40 L40 40 M40 -40 L-40 40" stroke="{RED}" stroke-width="22" stroke-linecap="round"/>', 0.75)}
{draw("M590 300 Q660 280 690 330", 0.85, 0.25, "nf", 8, f'stroke="{RED}"')}
{place(680, 280, 0.95, server(hack_at=1.0))}
{badge(400, 900, "THE FIX = A MAP", 0.6, "fa")}
""")

# 4. Nicknamed NemesIIS: in the software that runs websites on Windows Server --------------------
sites = "".join(
    pop(x, y, f'<g transform="translate({-130} {-85})">{browser(260, 170, "", code_lines(20, 10, 220, 1, 30, k), url_size=1)}</g>', b)
    for k, (x, y, b) in enumerate(((210, 230, 0.5), (790, 230, 0.7), (180, 520, 0.9), (820, 520, 1.1))))
save(SLUG, "iis", f"""
{waves(500, 400, "sa", 3, 120, 420, 2.4, 5, 0.4)}
{place(350, 150, 1.0, server())}
{sites}
{appear(label(500, 800, "Windows Server web software", 50, "fw"), 0.4)}
{badge(500, 900, "NemesIIS", 1.4, "fa")}
""")

# 5. A request with strange characters makes the server compile and run the attacker's code ------
gear = (f'<g><animateTransform attributeName="transform" type="rotate" from="0" to="360" dur="2s" repeatCount="indefinite"/>'
        f'<circle r="52" fill="none" stroke="{RED}" stroke-width="28" stroke-dasharray="16 11.2"/><circle r="40" fill="{RED}"/>'
        f'<circle r="16" fill="#0a0a0a"/></g>')
save(SLUG, "request", f"""
{place(30, 60, 1, browser(940, 200, BAD_URL, "", url_size=54))}
<rect x="440" y="160" width="480" height="64" rx="32" fill="none" stroke="{RED}" stroke-width="6" opacity="0">{fade(0.5, 0.3)}{blink(0.9, 0.8)}</rect>
{fly("M680 260 L680 300 Q500 330 330 380", packet(), 0.9, 0.8)}
{place(110, 360, 0.72, server(hack_at=1.7))}
{place(520, 400, 1, terminal(420, 300, [("compile...", "#ddd"), ("run evil.dll", RED), ("OK", GREEN)], 1.7, 0.5, 40, "server"))}
{pop(860, 610, gear, 2.4)}
{appear(label(500, 900, "Odd characters, hidden in the address", 46, "fw"), 0.6)}
""")

# 6. A researcher found it with help from OpenAI's models, reported on December second -----------
ai_screen = (code_lines(20, 30, 340, 4, 36, 1, hot=2, hot_begin=1.0)
             + f'<rect x="200" y="160" width="170" height="56" rx="20" class="fa"/>'
             f'<text x="285" y="198" font-size="30" font-weight="700" text-anchor="middle" style="fill:#04120a">AI: here</text>')
save(SLUG, "found", f"""
<rect x="0" y="700" width="1000" height="40" fill="#6b4a32"/><rect x="0" y="740" width="1000" height="200" fill="#4a3324"/>
{place(160, 800, 1, person("fa"))}
{place(340, 440, 1, laptop(ai_screen, 420))}
{bob(place(550, 340, 0.9, magnifier()), 8, 2.4)}
{fly("M760 450 Q840 300 880 220", packet(GREEN), 1.6, 0.8)}
{place(860, 200, 0.6, calendar("2"))}
{appear(label(820, 400, "Sent to Microsoft", 40, "fa"), 1.9)}
""")

# 7. Six days later, Microsoft shipped the fix ------------------------------------------------------
flip_days = "".join(
    f'<g opacity="0"><set attributeName="opacity" to="1" begin="{0.05 + i * 0.18:.2f}s"/>'
    + (f'<set attributeName="opacity" to="0" begin="{0.23 + i * 0.18:.2f}s"/>' if i < 6 else "")
    + f'{calendar(str(2 + i))}</g>' for i in range(7))
bar = (f'<rect x="0" y="0" width="420" height="40" rx="20" fill="#fff" opacity="0.15"/>'
       f'<rect x="0" y="0" width="0" height="40" rx="20" class="fa"><animate attributeName="width" from="0" to="420" begin="1.25s" dur="0.9s" fill="freeze"/></rect>')
save(SLUG, "patch", f"""
<g transform="translate(250 380)">{flip_days}</g>
{place(560, 180, 0.9, server())}
<g transform="translate(500 760)">{appear(bar, 1.15, 0.2)}</g>
{appear(label(710, 840, "Update installing", 42, "fa"), 1.2)}
{pop(830, 160, check(54), 2.15)}
{appear(label(250, 620, "6 days", 64, "display fa2"), 1.15)}
""")

# 8. But here's the part most people miss: a patch shows exactly which code changed --------------
save(SLUG, "diff", f"""
{place(130, 120, 1, code_panel(740, 640, "patch.diff", 10, 3))}
<rect x="150" y="{230 + 4 * 52 - 12}" width="700" height="44" rx="8" fill="{RED}" opacity="0">{fade(0.8, 0.3, 0.5)}</rect>
<text x="170" y="{230 + 4 * 52 + 22}" font-size="44" font-weight="700" fill="#fff" opacity="0">{fade(0.8)}−</text>
<rect x="150" y="{230 + 5 * 52 - 12}" width="700" height="44" rx="8" fill="{GREEN}" opacity="0">{fade(1.3, 0.3, 0.5)}</rect>
<text x="170" y="{230 + 5 * 52 + 22}" font-size="44" font-weight="700" fill="#fff" opacity="0">{fade(1.3)}+</text>
{bob(place(700, 470, 1, magnifier()), 8, 2.2)}
{badge(500, 900, "EXACTLY WHAT CHANGED", 1.8, "fa")}
""")

# 9. Compare old file with new: the fix points straight at the hole --------------------------------
save(SLUG, "compare", f"""
{place(40, 140, 0.95, code_panel(440, 620, "OLD", 9, 0, hot=4, hot_begin=0.8, title_cls="fw"))}
{place(540, 140, 0.95, code_panel(440, 620, "NEW", 9, 0, hot=4, hot_fill=GREEN, hot_begin=1.1, title_cls="fa"))}
{draw("M456 {:.0f} L556 {:.0f}".format(140 + 0.95 * (110 + 4 * 470 / 9 + 8), 140 + 0.95 * (110 + 4 * 470 / 9 + 8)), 1.4, 0.4, "nf", 8, f'stroke="{GOLD}"')}
{pop(250, 140 + 0.95 * (110 + 4 * 470 / 9 + 8) - 110, alert(46), 1.8)}
{badge(500, 900, "HERE'S THE HOLE", 2.0, "fa")}
""")

# 10. Reversed within hours. The next day, attacks began -------------------------------------------
hacker_screen = (code_lines(20, 30, 340, 3, 40, 4)
                 + f'<rect x="20" y="160" width="340" height="60" rx="10" fill="{RED}" opacity="0.85">{blink(0.7)}</rect>'
                 f'<text x="190" y="200" font-size="32" font-weight="700" text-anchor="middle" fill="#fff">FIRE</text>')
shots = "".join(fly("M330 560 Q520 420 700 520", packet(), 1.2 + i * 0.6, 1.0, True) for i in range(3))
save(SLUG, "race", f"""
{place(80, 470, 0.9, laptop(hacker_screen, 420))}
{place(700, 360, 0.75, server(hack_at=2.2))}
{shots}
<g transform="translate(250 220)">{stopwatch(0.75, 1.2)}</g>
{place(660, 70, 0.75, calendar("9"))}
{appear(label(250, 440, "Hours", 50, "display fa2"), 0.5)}
{appear(label(820, 300, "Next day", 44, "fw"), 1.0)}
""")

# 11. Huntress saw commands run on 1,579 servers ---------------------------------------------------
many = []
for r in range(4):
    for c in range(10):
        x, y = 40 + c * 94, 110 + r * 132
        many.append(place(x, y, 0.22, server(hack_at=0.3 + (c + r * 10) * 0.04, shade=False)))
save(SLUG, "count", f"""
{"".join(many)}
<g opacity="0">{fade(2.2, 0.4)}<rect x="160" y="780" width="680" height="170" rx="30" fill="#040a07" stroke="{RED}" stroke-width="6"/>
<text x="500" y="895" font-size="130" text-anchor="middle" class="display" style="fill:{RED}">1,579</text></g>
{appear(label(500, 760, "servers running attacker commands", 44, "fw"), 2.4)}
""")

# 12. Web shells, crypto miners, and a sweep for cloud passwords -----------------------------------
save(SLUG, "loot", f"""
{place(40, 230, 1, terminal(560, 400, [("> whoami", GREEN), ("iis apppool", "#ddd"), ("> start miner.exe", GOLD), ("> find cloud keys", RED)], 0.4, 0.55, 40))}
{place(660, 320, 0.7, server(hack_at=0.2))}
{fly("M760 360 Q760 160 600 120", coin(44), 1.6, 1.4, True)}
{fly("M880 360 Q920 180 840 110", coin(40), 2.1, 1.4, True)}
<g transform="translate(780 820)">{cloud(1.1)}</g>
{fly("M820 720 L820 560 L780 360", key(0.6, GOLD), 2.6, 1.2, True)}
{appear(label(310, 720, "Web shell", 46, "fa"), 0.4)}
""")

# 13. Installing isn't enough. Until a restart, the old code stays in memory ----------------------
power = (f'<circle r="74" fill="#14141a" stroke="{GREEN}" stroke-width="8"><animate attributeName="stroke-opacity" values="1;0.3;1" dur="0.8s" repeatCount="indefinite"/></circle>'
         f'<path d="M-30 -20 a40 40 0 1 0 60 0" fill="none" stroke="{GREEN}" stroke-width="12" stroke-linecap="round"/>'
         f'<line x1="0" y1="-48" x2="0" y2="-4" stroke="{GREEN}" stroke-width="12" stroke-linecap="round"/>')
save(SLUG, "restart", f"""
{place(60, 110, 0.8, server())}
{pop(260, 110, check(46), 0.3)}
{appear(label(185, 600, "Update installed", 40, "fa"), 0.4)}
{place(420, 230, 1, ram(True, 1.0))}
{appear(label(680, 460, "Old code, still in memory", 44, "fw"), 1.2)}
{pop(680, 680, power, 2.0)}
{badge(500, 890, "RESTART", 2.4, "fa")}
""")

# 14. Every fix starts a race: patch and restart before someone reads the map --------------------
save(SLUG, "payoff", f"""
<g transform="rotate(-6 230 500)">{shadow(230, 790, 190, 18)}
<rect x="70" y="250" width="320" height="460" rx="16" fill="url(#paper)"/>
<rect x="70" y="250" width="320" height="80" rx="16" fill="#0078d4"/><rect x="70" y="300" width="320" height="30" fill="#0078d4"/>
<text x="230" y="303" font-size="36" font-weight="700" text-anchor="middle" fill="#fff">FIX</text>
{draw("M120 670 C160 580 260 620 280 510 S340 420 350 380", 0.4, 1.2, "nf", 9, f'stroke="{RED}"')}
<path d="M330 360 l40 40 M370 360 l-40 40" stroke="{RED}" stroke-width="14" stroke-linecap="round"/></g>
<g transform="translate(500 470)">{stopwatch(0.6, 1.4)}</g>
{place(640, 250, 0.8, server())}
{pop(760, 220, check(50), 1.6)}
{appear(label(500, 840, "Patch. Restart.", 60, "display fa"), 1.8)}
{appear(label(500, 920, "Before someone reads the map", 44, "fw"), 2.2)}
""")
