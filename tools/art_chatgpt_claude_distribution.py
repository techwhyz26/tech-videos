"""Illustrations for the 'chatgpt-claude-distribution' video. Run:  python tools/art_chatgpt_claude_distribution.py

Each app is a plain chat-bubble icon in its own colour (no logos, names as text labels). The App Store
phone, podium, cash stack, laptop, runner, calendar page, Android phone and Pentagon are drawn once as
functions and placed with place().
"""
from artlib import appear, badge, bob, draw, fade, label, phone, pop, save, shadow

SLUG = "chatgpt-claude-distribution"
GPT = "#19c37d"
GEM = "#4f8cff"
CLA = "#e07a4f"
GREY = "#8a8a99"
RED = "#ff4d5e"
SKIN = "#e8b48c"


def place(x: float, y: float, s: float, inner: str) -> str:
    return f'<g transform="translate({x} {y}) scale({s})">{inner}</g>'


# --- objects -----------------------------------------------------------------------------------------
def icon(color: str, size: float = 120) -> str:
    """An app icon centred on (0,0): rounded square in `color` with a white chat bubble."""
    h = size / 2
    s = size / 120
    return (f'<rect x="{-h}" y="{-h}" width="{size}" height="{size}" rx="{size * 0.24}" fill="{color}"/>'
            f'<rect x="{-h}" y="{-h}" width="{size}" height="{size / 2}" rx="{size * 0.24}" fill="#fff" opacity="0.14"/>'
            f'<g transform="scale({s})"><path d="M-34 -26 h68 q12 0 12 12 v34 q0 12 -12 12 h-36 l-20 18 v-18 h-12 '
            f'q-12 0 -12 -12 v-34 q0 -12 12 -12 z" fill="#fff"/>'
            f'<circle cx="-16" cy="3" r="6" fill="{color}"/><circle cx="0" cy="3" r="6" fill="{color}"/>'
            f'<circle cx="16" cy="3" r="6" fill="{color}"/></g>')


def store(rows: list, w: float, t0: float = 0.2, header: str = "Top Free iPhone Apps") -> str:
    """App Store chart inside a phone screen (screen coords). rows = [(rank, name, color, glow)]."""
    out = [f'<text x="{w / 2}" y="110" font-size="34" font-weight="700" text-anchor="middle">{header}</text>',
           f'<rect x="24" y="130" width="{w - 48}" height="4" rx="2" fill="#fff" opacity="0.2"/>']
    for k, (rank, name, color, glow) in enumerate(rows):
        y = 160 + k * 145
        ring = crown = ""
        if glow:
            ring = (f'<rect x="12" y="{y - 4}" width="{w - 24}" height="138" rx="22" class="fa" opacity="0.28">'
                    f'<animate attributeName="opacity" values="0.15;0.45;0.15" dur="1.2s" repeatCount="indefinite"/></rect>')
            crown = pop(130, y + 6, '<path d="M-30 10 l-8 -34 l22 16 l16 -28 l16 28 l22 -16 l-8 34 z" class="fa" '
                                    'stroke="#0a0a0a" stroke-width="4" stroke-linejoin="round"/>', t0 + 1.0)
        row = (f'{ring}<text x="44" y="{y + 86}" font-size="48" font-weight="700" text-anchor="middle" '
               f'class="{"fa" if glow else "fw"}">{rank}</text>'
               f'{place(130, y + 70, 0.85, icon(color))}{crown}'
               f'<text x="198" y="{y + 70}" font-size="38" font-weight="700">{name}</text>'
               f'<rect x="198" y="{y + 90}" width="{w - 240}" height="12" rx="6" fill="#fff" opacity="0.18"/>')
        out.append(f'<g opacity="0"><animate attributeName="opacity" from="0" to="1" begin="{t0 + k * 0.18}s" dur="0.25s" fill="freeze"/>'
                   f'<animateTransform attributeName="transform" type="translate" from="0 40" to="0 0" begin="{t0 + k * 0.18}s" dur="0.3s" fill="freeze"/>{row}</g>')
    return "".join(out)


def big_phone(x: float, y: float, screen: str, w: float = 420, h: float = 780) -> str:
    return f'{shadow(x + w / 2, y + h + 18, w * 0.55, 22)}{phone(x, y, w, h, screen)}'


def podium() -> str:
    """Two-step winners' podium; (0,0) = ground centre. Step 1 is 240 wide, 300 tall."""
    def step(x, w, h, num, name):
        return (f'<rect x="{x}" y="{-h}" width="{w}" height="{h}" rx="10" fill="url(#steel)"/>'
                f'<rect x="{x}" y="{-h}" width="{w}" height="22" rx="10" fill="#fff" opacity="0.6"/>'
                f'<rect x="{x + w - 26}" y="{-h + 22}" width="26" height="{h - 22}" fill="#000" opacity="0.12"/>'
                f'<text x="{x + w / 2}" y="{-h + 130}" font-size="120" text-anchor="middle" class="display" style="fill:#3a3a48">{num}</text>'
                f'<text x="{x + w / 2}" y="{-h + 190}" font-size="38" font-weight="700" text-anchor="middle" style="fill:#3a3a48">{name}</text>')
    return (f'{shadow(-60, 12, 380, 24)}'
            f'{step(-360, 240, 220, "2", "Gemini")}{step(-120, 240, 300, "1", "ChatGPT")}')


def bill() -> str:
    """One banknote seen from the side-top; (0,0) = top-left, 260 x 46."""
    return ('<rect x="0" y="0" width="260" height="46" rx="6" fill="#3f9b5a"/>'
            '<rect x="10" y="7" width="240" height="32" rx="4" fill="none" stroke="#bfe8c8" stroke-width="3"/>'
            '<ellipse cx="130" cy="23" rx="26" ry="14" fill="#bfe8c8" opacity="0.7"/>'
            '<rect x="0" y="38" width="260" height="8" rx="4" fill="#000" opacity="0.18"/>')


def cash_stack(n: int, t0: float, step: float = 0.07) -> str:
    """A stack of n bills that builds up from the ground; (0,0) = bottom-left."""
    return "".join(f'<g transform="translate(0 {-46 - i * 40})" opacity="0">{fade(t0 + i * step, 0.15)}{bill()}</g>'
                   for i in range(n))


def tower() -> str:
    """An office tower; (0,0) = ground centre, 300 wide, 620 tall, windows flickering."""
    wins = "".join(
        f'<rect x="{-118 + i * 62}" y="{-590 + j * 62}" width="42" height="40" rx="4" fill="#ffe9a8" opacity="0.85">'
        + (f'<animate attributeName="opacity" values="0.85;0.2;0.85" begin="{(i * 7 + j * 3) % 10 * 0.17}s" dur="2.2s" repeatCount="indefinite"/>'
           if (i + j) % 3 == 0 else '') + '</rect>'
        for i in range(4) for j in range(9))
    return (f'{shadow(0, 8, 200, 22)}<rect x="-150" y="-620" width="300" height="620" rx="8" fill="url(#metal)"/>'
            f'<rect x="-150" y="-620" width="40" height="620" fill="#fff" opacity="0.06"/>{wins}'
            f'<rect x="-40" y="-70" width="80" height="70" fill="#1a1a22"/><rect x="-170" y="-640" width="340" height="26" rx="6" fill="#55556a"/>')


def laptop(screen: str) -> str:
    """An open laptop; (0,0) = front centre of the base. Screen area is 560 x 340 at (-280, -400)."""
    return (f'{shadow(0, 20, 400, 22)}'
            f'<rect x="-300" y="-420" width="600" height="380" rx="22" fill="url(#metal)" stroke="#fff" stroke-opacity="0.25" stroke-width="4"/>'
            f'<rect x="-280" y="-400" width="560" height="340" rx="8" fill="url(#screen)"/>'
            f'<g transform="translate(-280 -400)">{screen}</g>'
            f'<path d="M-350 0 l40 -40 h620 l40 40 z" fill="url(#steel)"/>'
            f'<rect x="-350" y="0" width="700" height="16" rx="8" fill="#9a9aaa"/>'
            f'<rect x="-60" y="-26" width="120" height="14" rx="5" fill="#000" opacity="0.18"/>')


def code_screen(t0: float = 0.3) -> str:
    cols = ["#c792ea", "#82aaff", "#c3e88d", "#ffcb6b", "#89ddff", "#f78c6c"]
    lines = []
    for k in range(8):
        indent = (0, 30, 30, 60, 60, 30, 0, 30)[k]
        segs = ((90, 140), (120, 60, 90), (70, 180), (110, 90), (150, 50, 60), (80, 120), (60,), (130, 70))[k]
        x = 30 + indent
        for m, wd in enumerate(segs):
            b = t0 + k * 0.22 + m * 0.07
            lines.append(f'<rect x="{x}" y="{36 + k * 36}" width="0" height="16" rx="8" fill="{cols[(k + m) % 6]}">'
                         f'<animate attributeName="width" from="0" to="{wd}" begin="{b}s" dur="0.18s" fill="freeze"/></rect>')
            x += wd + 14
    cursor = ('<rect x="30" y="322" width="14" height="22" fill="#fff"><animate attributeName="opacity" values="1;0;1" '
              'dur="0.8s" repeatCount="indefinite"/></rect>')
    return "".join(lines) + cursor


def runner(shirt: str, dur: float = 0.45, skin: str = SKIN, hair: str = "#2a1d18") -> str:
    """A stylised person running to the right; (0,0) = ground under the hips, ~330 tall."""
    def limb(x, y, length, width, color, vals, begin=0):
        return (f'<g transform="translate({x} {y})"><g><animateTransform attributeName="transform" type="rotate" values="{vals}" '
                f'begin="{begin}s" dur="{dur}s" repeatCount="indefinite"/>'
                f'<line x1="0" y1="0" x2="0" y2="{length}" stroke="{color}" stroke-width="{width}" stroke-linecap="round"/></g></g>')
    return (f'{shadow(0, 4, 90, 12)}'
            f'{limb(0, -150, 140, 30, "#2b3550", "40;-40;40")}'
            f'{limb(14, -280, 110, 22, skin, "-50;50;-50")}'
            f'<path d="M-32 -150 q-4 -100 26 -150 q40 -10 50 20 l-20 130 z" fill="{shirt}"/>'
            f'<rect x="-36" y="-170" width="74" height="34" rx="14" fill="#2b3550"/>'
            f'{limb(0, -150, 140, 30, "#33405e", "-40;40;-40")}'
            f'{limb(14, -280, 110, 22, skin, "50;-50;50")}'
            f'<circle cx="34" cy="-335" r="38" fill="{skin}"/>'
            f'<path d="M-4 -342 q4 -44 44 -38 q30 6 32 30 q-30 -14 -76 8 z" fill="{hair}"/>'
            f'<circle cx="56" cy="-338" r="5" fill="#1a1a1a"/>')


def calendar(month: str, year: str, accent: str = "fa") -> str:
    """A tear-off calendar page centred on (0,0), 240 x 250."""
    rings = "".join(f'<rect x="{x}" y="-140" width="16" height="40" rx="8" fill="#9a9aaa"/>' for x in (-70, 54))
    return (f'{shadow(0, 138, 120, 14, 0.4)}<rect x="-120" y="-120" width="240" height="250" rx="20" fill="url(#paper)"/>'
            f'<rect x="-120" y="-120" width="240" height="80" rx="20" class="{accent}"/><rect x="-120" y="-60" width="240" height="20" class="{accent}"/>'
            f'<text x="0" y="-62" font-size="48" font-weight="700" text-anchor="middle" style="fill:#0a0a0a">{month}</text>'
            f'<text x="0" y="70" font-size="80" text-anchor="middle" class="display" style="fill:#1a1a22">{year}</text>{rings}')


def android(screen: str, w: float = 400, h: float = 760) -> str:
    """An Android phone at (0,0) with a power button on the right edge at y 200-290."""
    return (f'{shadow(w / 2, h + 18, w * 0.55, 22)}'
            f'<rect x="{w - 4}" y="200" width="16" height="90" rx="6" fill="#6a6a78"/>'
            f'<rect x="{w - 4}" y="320" width="14" height="140" rx="6" fill="#6a6a78"/>'
            f'{phone(0, 0, w, h, screen)}')


def finger() -> str:
    """A finger pointing left, tip at (0,0)."""
    return (f'<path d="M0 -30 h150 q40 0 70 -20 l60 0 v110 h-90 q-20 -10 -40 -10 h-150 q-30 0 -30 -30 q0 -50 30 -50 z" fill="{SKIN}"/>'
            f'<rect x="12" y="-22" width="40" height="44" rx="14" fill="#fff" opacity="0.35"/>'
            f'<path d="M280 -50 h120 v110 h-120 z" fill="#2b3550"/>')


def gemini_screen(w: float = 376, t: float = 1.0) -> str:
    """Screen of an Android phone: Assistant card fades, Gemini panel rises with a glowing edge."""
    old = (f'<g><animate attributeName="opacity" from="1" to="0" begin="{t}s" dur="0.3s" fill="freeze"/>'
           f'<rect x="20" y="470" width="{w - 40}" height="230" rx="30" fill="#fff" opacity="0.92"/>'
           f'{"".join(f"<circle cx={chr(34)}{w / 2 - 60 + i * 40}{chr(34)} cy={chr(34)}560{chr(34)} r={chr(34)}14{chr(34)} fill={chr(34)}{c}{chr(34)}/>" for i, c in enumerate(("#4285f4", "#ea4335", "#fbbc05", "#34a853")))}'
           f'<text x="{w / 2}" y="640" font-size="28" text-anchor="middle" style="fill:#333">Google Assistant</text></g>')
    new = (f'<g opacity="0">{fade(t + 0.3, 0.3)}'
           f'<animateTransform attributeName="transform" type="translate" from="0 120" to="0 0" begin="{t + 0.3}s" dur="0.4s" fill="freeze"/>'
           f'<rect x="20" y="430" width="{w - 40}" height="270" rx="30" fill="#141a2e" stroke="{GEM}" stroke-width="6">'
           f'<animate attributeName="stroke-opacity" values="1;0.3;1" dur="1s" repeatCount="indefinite"/></rect>'
           f'{place(w / 2, 520, 0.85, icon(GEM))}'
           f'<text x="{w / 2}" y="640" font-size="38" font-weight="700" text-anchor="middle">Gemini</text></g>')
    wall = (f'<rect x="0" y="0" width="{w}" height="736" rx="40" fill="#1d2a4a" opacity="0.5"/>'
            f'<text x="{w / 2}" y="200" font-size="90" text-anchor="middle" class="display">9:41</text>')
    return wall + old + new


def pentagon_building(r: float = 300) -> str:
    """The Pentagon seen from above at an angle; centred on (0,0)."""
    import math

    def poly(rad, sy=0.62):
        return " ".join(f"{rad * math.cos(math.radians(-90 + k * 72)):.0f},{rad * math.sin(math.radians(-90 + k * 72)) * sy:.0f}"
                        for k in range(5))
    walls = "".join(f'<polygon points="{poly(r * f)}" fill="{c}"/>' for f, c in
                    ((1, "#b9b9c6"), (0.92, "#e4e4ec"), (0.78, "#8d8d9c"), (0.7, "#d6d6e0"), (0.56, "#8d8d9c"), (0.48, "#d0d0da")))
    return (f'{shadow(0, r * 0.62, r * 1.05, 30)}'
            f'<g transform="translate(0 34)"><polygon points="{poly(r)}" fill="#55556a"/></g>{walls}'
            f'<polygon points="{poly(r * 0.32)}" fill="#3f8f4f"/><circle cx="0" cy="0" r="18" fill="#2f6f3b"/>')


def contract() -> str:
    """A contract page centred on (0,0), 300 x 380, lines drawing in, then a red stamp."""
    lines = "".join(draw(f"M-110 {-110 + k * 40} h{200 if k % 3 else 150}", 0.6 + k * 0.1, 0.25,
                         "nf", 10, 'stroke="#b0aca0"') for k in range(6))
    return (f'{shadow(0, 200, 150, 14, 0.4)}<rect x="-150" y="-190" width="300" height="380" rx="14" fill="url(#paper)"/>'
            f'<text x="0" y="-136" font-size="36" font-weight="700" text-anchor="middle" style="fill:#1a1a22">CONTRACT</text>{lines}')


def stamp(text: str) -> str:
    return (f'<g transform="rotate(-14)"><rect x="-150" y="-50" width="300" height="100" rx="14" fill="none" stroke="{RED}" stroke-width="10"/>'
            f'<text x="0" y="20" font-size="56" font-weight="700" text-anchor="middle" style="fill:{RED}">{text}</text></g>')


def arrow_rain(x: float, n: int = 3, cls: str = "fa", y0: float = 80, y1: float = 640) -> str:
    """Download arrows falling past x, looping."""
    return "".join(
        f'<g opacity="0"><animate attributeName="opacity" values="0;1;1;0" keyTimes="0;0.15;0.8;1" begin="{i * 0.5}s" dur="1.5s" repeatCount="indefinite"/>'
        f'<animateTransform attributeName="transform" type="translate" from="{x} {y0}" to="{x} {y1}" begin="{i * 0.5}s" dur="1.5s" repeatCount="indefinite"/>'
        f'<path d="M-12 -40 h24 v40 h22 l-34 40 l-34 -40 h22 z" class="{cls}"/></g>' for i in range(n))


SW = 376  # screen width of a 400-wide phone
TOP4 = [("1", "ChatGPT", GPT, True), ("2", "Gemini", GEM, False), ("3", "TikTok", GREY, False), ("4", "WhatsApp", GREY, False)]

# 1. ChatGPT: America's most downloaded iPhone app of 2026 ------------------------------------------
save(SLUG, "store", f"""
{arrow_rain(150)}{arrow_rain(850, cls="fa2")}
{big_phone(290, 40, store(TOP4, 396), 420, 780)}
{badge(500, 905, "#1 APP OF 2026", 1.6)}
""")

# 2. Gemini second, Claude thirteenth ------------------------------------------------------------------
crate = ('<rect x="-90" y="-120" width="180" height="120" rx="10" fill="#7a5a3a"/>'
         '<rect x="-90" y="-120" width="180" height="16" rx="6" fill="#9a7650"/>'
         '<path d="M-90 -104 l180 104 M90 -104 l-180 104" stroke="#5a4028" stroke-width="10"/>')
save(SLUG, "podium", f"""
{place(480, 780, 1, podium())}
{bob(place(480, 380, 1.3, icon(GPT)), 10, 2.4)}
{bob(place(240, 460, 1.15, icon(GEM)), 8, 2.6, 0.4)}
{pop(840, 780, crate, 0.8)}
{pop(840, 600, icon(CLA, 110), 1.1)}
{pop(840, 470, '<rect x="-80" y="-42" width="160" height="84" rx="20" class="fa2"/><text y="20" font-size="56" font-weight="700" text-anchor="middle" style="fill:#0a0a0a">13th</text>', 1.5)}
{appear(label(840, 880, "Claude", 48, "fa2"), 1.5)}
""")

# 3. At work it flips: an estimated 40% of business AI spending goes to Anthropic -----------------------
flying = "".join(
    f'<g opacity="0"><animate attributeName="opacity" values="0;1;1;0" keyTimes="0;0.1;0.85;1" begin="{0.6 + i * 0.35}s" dur="1.4s" repeatCount="indefinite"/>'
    f'<animateMotion path="M330 {260 + i * 30} Q500 {120 + i * 20} 640 {360 - i * 10}" begin="{0.6 + i * 0.35}s" dur="1.4s" repeatCount="indefinite"/>'
    f'<g transform="rotate({-15 + i * 12}) scale(0.4) translate(-130 -23)">{bill()}</g></g>' for i in range(4))
save(SLUG, "spend", f"""
{place(200, 800, 1, tower())}
{shadow(770, 812, 190, 20)}
{place(640, 800, 1, cash_stack(13, 0.4))}
{flying}
{appear('<text x="770" y="230" font-size="150" text-anchor="middle" class="display fa">40%</text>', 1.4)}
{appear(label(770, 880, "Anthropic", 48, "fa"), 1.6)}
{appear(label(200, 880, "Business AI spend", 40), 0.3)}
""")

# 4. OpenAI 27. In coding, Claude leads 54 to 21 -------------------------------------------------------
save(SLUG, "coding", f"""
{place(500, 820, 1.05, laptop(code_screen()))}
{pop(300, 160, f'<text y="40" font-size="140" text-anchor="middle" class="display" style="fill:{CLA}">54%</text><text y="100" font-size="42" text-anchor="middle">Claude</text>', 1.6)}
{pop(720, 160, f'<text y="40" font-size="110" text-anchor="middle" class="display" style="fill:{GPT}">21%</text><text y="100" font-size="42" text-anchor="middle">OpenAI</text>', 2.0)}
{badge(500, 920, "CODING", 0.4, "fa2")}
""")

# 5. So why does the pros' pick lose on your phone? ----------------------------------------------------
save(SLUG, "question", f"""
{bob(big_phone(50, 250, place(0, 0, 0.62, store(TOP4[:3], 396, 0.2, "Top Apps")), 270, 500), 8, 3)}
{place(700, 720, 0.6, laptop(code_screen(0.2)))}
{pop(700, 330, icon(CLA, 130), 0.6)}
{pop(470, 170,'<circle r="90" class="fa"/><text y="56" font-size="170" font-weight="700" text-anchor="middle" style="fill:#0a0a0a">?</text>', 1.2)}
{appear(label(190, 880, "Your phone", 44), 0.4)}
{appear(label(700, 880, "At work", 44, "fa2"), 0.7)}
""")

# 6. ChatGPT launched November 2022, a million users in five days -------------------------------------
counts = ["1,000", "40,000", "250,000", "600,000", "1,000,000"]
counter = "".join(
    f'<text x="{SW / 2}" y="330" font-size="{60 if len(c) > 7 else 70}" text-anchor="middle" class="display fa" opacity="0">'
    f'<set attributeName="opacity" to="1" begin="{0.5 + k * 0.35}s"/>'
    + (f'<set attributeName="opacity" to="0" begin="{0.5 + (k + 1) * 0.35}s"/>' if k < len(counts) - 1 else '')
    + f'{c}</text>' for k, c in enumerate(counts))
people = "".join(
    f'<g opacity="0">{fade(0.5 + k * 0.2, 0.2)}<circle cx="{60 + (k % 4) * 85}" cy="{440 + (k // 4) * 110}" r="22" fill="#f2c6a0"/>'
    f'<path d="M{30 + (k % 4) * 85} {510 + (k // 4) * 110} q30 -54 60 0 z" class="fa2"/></g>' for k in range(12))
launch_screen = (f'{place(SW / 2, 150, 0.9, icon(GPT))}{counter}'
                 f'<text x="{SW / 2}" y="385" font-size="32" text-anchor="middle">users</text>{people}')
save(SLUG, "launch", f"""
{pop(210, 330, calendar("NOV", "2022"), 0.2)}
{big_phone(500, 50, launch_screen, 400, 780)}
{badge(210, 640, "5 DAYS", 2.4, "fa2")}
""")

# 7. Claude didn't open to everyone until July 2023: a head start --------------------------------------
lanes = "".join(f'<line x1="0" y1="{y}" x2="1000" y2="{y}" stroke="#fff" stroke-opacity="0.5" stroke-width="5"/>' for y in (560, 700, 840))
track = (f'<rect x="0" y="560" width="1000" height="280" fill="#b5523b"/>{lanes}'
         f'<g><animateTransform attributeName="transform" type="translate" from="0 0" to="-120 0" dur="0.6s" repeatCount="indefinite"/>'
         + "".join(f'<rect x="{x}" y="626" width="60" height="8" fill="#fff" opacity="0.4"/>' for x in range(0, 1200, 120)) + '</g>')
start_line = '<rect x="90" y="560" width="14" height="280" fill="#fff"/>'
save(SLUG, "race", f"""
{track}{start_line}
{place(760, 690, 0.95, runner(GPT))}
{place(170, 830, 0.85, runner(CLA, 0.9, "#d9a07a", "#6b4a32"))}
{appear(label(790, 290, "ChatGPT", 46), 0.3)}
{pop(190, 300, calendar("JUL", "2023", "fa2"), 0.7)}
{appear(label(500, 940, "Claude, open to everyone", 44, "fa2"), 1.2)}
""")

# 8. But here's the part most people miss: Gemini wasn't first either ----------------------------------
rollers = "".join(
    f'<g transform="translate({x} 712)"><g><animateTransform attributeName="transform" type="rotate" from="0" to="360" dur="0.5s" repeatCount="indefinite"/>'
    f'<circle r="20" fill="#6a6a78"/><line x1="-14" y1="0" x2="14" y2="0" stroke="#222" stroke-width="5"/></g></g>' for x in range(80, 940, 70))
speed = "".join(
    f'<line x1="{x}" y1="{y}" x2="{x + 120}" y2="{y}" stroke="#fff" stroke-width="6" stroke-linecap="round" opacity="0.5">'
    f'<animateTransform attributeName="transform" type="translate" from="200 0" to="-300 0" begin="{i * 0.2}s" dur="0.6s" repeatCount="indefinite"/></line>'
    for i, (x, y) in enumerate(((300, 360), (220, 440), (360, 520), (260, 600))))
save(SLUG, "conveyor", f"""
{shadow(500, 770, 480, 24)}
<rect x="40" y="680" width="920" height="64" rx="32" fill="url(#metal)"/>
{rollers}
<rect x="40" y="672" width="920" height="16" rx="8" fill="#9a9aaa"/>
{speed}
<g><animateTransform attributeName="transform" type="translate" values="-80 0;80 0" dur="2.4s" fill="freeze"/>
{place(560, 672, 1.15, runner(GEM, 0.9, "#c78c64", "#1a1a1a"))}</g>
{appear(label(600, 200, "Gemini", 52, "fa"), 0.4)}
{badge(500, 900, "NOT FIRST EITHER", 1.2)}
""")

# 9. Google built it into Android; in September it replaced Google Assistant -------------------------
save(SLUG, "android", f"""
{place(250, 60, 1, android(gemini_screen(SW, 1.2)))}
<g transform="translate(920 270)"><g><animateTransform attributeName="transform" type="translate" values="140 0;0 0;0 0;10 0" keyTimes="0;0.4;0.8;1" dur="1.2s" fill="freeze"/>{place(-250, 0, 0.9, finger())}</g></g>
{appear(label(500, 900, "Hold power = Gemini", 46, "fa"), 1.6)}
""")

# 10. Being the default on your phone can beat being the best -----------------------------------------
grid = []
for k in range(8):
    col, row = k % 4, k // 4
    x, y = 70 + col * 225, 110 + row * 370
    scr = (f'<rect x="0" y="0" width="156" height="306" rx="24" fill="{GEM}" opacity="0"><animate attributeName="opacity" from="0" to="0.45" '
           f'begin="{0.4 + k * 0.18}s" dur="0.25s" fill="freeze"/></rect>'
           f'<g opacity="0">{fade(0.4 + k * 0.18, 0.25)}{place(78, 150, 0.7, icon(GEM))}</g>')
    grid.append(f'{shadow(x + 90, y + 340, 90, 10, 0.4)}{phone(x, y, 180, 330, scr)}')
save(SLUG, "default", f"""
{"".join(grid)}
{badge(500, 905, "DEFAULT BEATS BEST", 2.0)}
""")

# 11. Claude's biggest jump came from culture: a fight with the Pentagon over surveillance limits -------
save(SLUG, "pentagon", f"""
{place(340, 380, 1, pentagon_building(290))}
{appear(label(340, 720, "Pentagon", 46), 0.3)}
<g><animateTransform attributeName="transform" type="translate" from="300 60" to="0 0" begin="0.2s" dur="0.5s" fill="freeze"/>
{place(790, 560, 0.85, contract())}</g>
{pop(790, 640, stamp("LIMITS"), 1.5)}
{appear(label(500, 900, "Mass surveillance? No.", 46, "fa2"), 1.9)}
""")

# 12. That week Claude hit number one on the App Store, past ChatGPT ----------------------------------
up = [("1", "Claude", CLA, True), ("2", "ChatGPT", GPT, False), ("3", "Gemini", GEM, False), ("4", "TikTok", GREY, False)]
save(SLUG, "number1", f"""
{arrow_rain(150, cls="fa2")}{arrow_rain(850)}
{big_phone(290, 40, store(up, 396, 0.2, "Top Free · Feb 28"), 420, 780)}
{badge(500, 905, "CLAUDE HITS #1", 1.5)}
""")
