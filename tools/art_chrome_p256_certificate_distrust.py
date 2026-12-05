"""Illustrations for the 'chrome-p256-certificate-distrust' video. Run:  python tools/art_chrome_p256_certificate_distrust.py

Objects (browser window, padlock, certificate card, chain link, server, phone, curve, tree) are drawn
once in their own coordinates and placed with translate+scale, so every scene reuses them.
"""
import math

from artlib import appear, badge, bob, draw, fade, label, phone, pop, save, shadow, waves

SLUG = "chrome-p256-certificate-distrust"
RED = "#ff4d4d"
GREEN = "#3ddc84"
GOLD = "#f2c14e"
INK = "#14161c"

CW, CH = 460, 290  # certificate card size


def place(x: float, y: float, s: float, inner: str) -> str:
    return f'<g transform="translate({x} {y}) scale({s})">{inner}</g>'


def dark(x, y, text, size=34, anchor="start", weight=700) -> str:
    return (f'<text x="{x}" y="{y}" font-size="{size}" font-weight="{weight}" text-anchor="{anchor}" '
            f'style="fill:{INK}">{text}</text>')


# ---------------------------------------------------------------- objects
def padlock(body: str = "url(#steel)", glow: str = "") -> str:
    """A padlock, body centred on x=0 from y=0 to y=230; shackle reaches y=-175."""
    return f"""{shadow(0, 250, 170, 20)}
<path d="M-100 20 V-70 a100 100 0 0 1 200 0 V20" fill="none" stroke="#8d8d99" stroke-width="46" stroke-linecap="round"/>
<path d="M-100 20 V-70 a100 100 0 0 1 200 0 V20" fill="none" stroke="#e8e8ee" stroke-width="16" stroke-linecap="round" opacity="0.7" transform="translate(-8 -4)"/>
<rect x="-160" y="0" width="320" height="230" rx="36" fill="{body}" stroke="#fff" stroke-opacity="0.4" stroke-width="4" {glow}/>
<rect x="-140" y="14" width="280" height="22" rx="11" fill="#fff" opacity="0.35"/>
<circle cx="0" cy="100" r="30" fill="{INK}"/><path d="M-14 110 h28 l10 62 h-48 z" fill="{INK}"/>"""


def keytag(x, y, text, color, w=190) -> str:
    """Pill showing the kind of key used, drawn on a card."""
    return (f'<rect x="{x}" y="{y}" width="{w}" height="60" rx="30" fill="{color}"/>'
            f'<circle cx="{x + 32}" cy="{y + 30}" r="13" fill="none" stroke="#fff" stroke-width="6"/>'
            f'<path d="M{x + 44} {y + 30} h26 v12 M{x + 62} {y + 30} v10" stroke="#fff" stroke-width="6" fill="none" stroke-linecap="round"/>'
            f'<text x="{x + 82}" y="{y + 42}" font-size="34" font-weight="700" style="fill:#fff">{text}</text>')


def cert(title: str, key: str = "", key_color: str = "#2e3a55", head: str = "fa", uid: str = "c") -> str:
    """A certificate, like an ID card for a website, at (0,0) size 460x290."""
    tag = keytag(24, 206, key, key_color) if key else ""
    seal = (f'<path d="M370 230 l-16 56 l22 -12 l14 22 l10 -60 z" fill="#c0392b"/>'
            f'<path d="M398 230 l16 56 l-22 -12 l-14 22 l-10 -60 z" fill="#e74c3c"/>'
            f'<circle cx="384" cy="214" r="44" fill="{GOLD}"/><circle cx="384" cy="214" r="32" fill="none" stroke="#a87b16" stroke-width="5"/>'
            f'<path d="M384 196 l6 12 l13 2 l-10 9 l3 13 l-12 -7 l-12 7 l3 -13 l-10 -9 l13 -2 z" fill="#a87b16"/>')
    return f"""{shadow(CW / 2, CH + 16, CW * 0.48, 16, 0.45)}
<clipPath id="{uid}cl"><rect x="0" y="0" width="{CW}" height="{CH}" rx="22"/></clipPath>
<rect x="0" y="0" width="{CW}" height="{CH}" rx="22" fill="url(#paper)"/>
<g clip-path="url(#{uid}cl)"><rect x="0" y="0" width="{CW}" height="70" class="{head}"/></g>
{dark(CW / 2, 48, title, 36, "middle")}
<circle cx="70" cy="132" r="38" fill="#dfe6f2"/><circle cx="70" cy="132" r="38" fill="none" stroke="#6b7a99" stroke-width="5"/>
<ellipse cx="70" cy="132" rx="16" ry="38" fill="none" stroke="#6b7a99" stroke-width="4"/>
<line x1="32" y1="132" x2="108" y2="132" stroke="#6b7a99" stroke-width="4"/>
<rect x="128" y="104" width="230" height="16" rx="8" fill="#c9c4b6"/>
<rect x="128" y="134" width="180" height="16" rx="8" fill="#d8d3c6"/>
<rect x="128" y="164" width="120" height="16" rx="8" fill="#d8d3c6"/>
{tag}{seal}
<rect x="0" y="0" width="{CW}" height="{CH}" rx="22" fill="none" stroke="#fff" stroke-opacity="0.5" stroke-width="3"/>"""


def link_v(x, y, begin=0.0) -> str:
    """Two interlocking chain links, vertical, centred on (x, y)."""
    return (f'<g opacity="0">{fade(begin, 0.3)}'
            f'<rect x="{x - 22}" y="{y - 58}" width="44" height="70" rx="22" fill="none" stroke="#b9b9c6" stroke-width="13"/>'
            f'<rect x="{x - 22}" y="{y - 12}" width="44" height="70" rx="22" fill="none" stroke="#8d8d99" stroke-width="13"/>'
            f'<rect x="{x - 22}" y="{y - 58}" width="44" height="70" rx="22" fill="none" stroke="#fff" stroke-opacity="0.35" stroke-width="4"/></g>')


def link_h(x, y, begin=0.0) -> str:
    return (f'<g opacity="0">{fade(begin, 0.3)}'
            f'<rect x="{x - 58}" y="{y - 22}" width="70" height="44" rx="22" fill="none" stroke="#b9b9c6" stroke-width="13"/>'
            f'<rect x="{x - 12}" y="{y - 22}" width="70" height="44" rx="22" fill="none" stroke="#8d8d99" stroke-width="13"/>'
            f'<rect x="{x - 58}" y="{y - 22}" width="70" height="44" rx="22" fill="none" stroke="#fff" stroke-opacity="0.35" stroke-width="4"/></g>')


def browser(w: float, h: float, url: str, content: str, lock: str = GREEN, uid: str = "b") -> str:
    """A browser window at (0,0); `content` is drawn in page coordinates (0,0 = page top-left)."""
    ph = h - 130
    return f"""{shadow(w / 2, h + 18, w * 0.5, 22)}
<rect x="0" y="0" width="{w}" height="{h}" rx="26" fill="url(#metal)" stroke="#fff" stroke-opacity="0.3" stroke-width="4"/>
<circle cx="36" cy="34" r="11" fill="#ff5f57"/><circle cx="70" cy="34" r="11" fill="#febc2e"/><circle cx="104" cy="34" r="11" fill="#28c840"/>
<path d="M140 58 v-30 q0 -14 14 -14 h200 q14 0 14 14 v30 z" fill="#2c2c36"/>
<rect x="160" y="28" width="150" height="12" rx="6" fill="#fff" opacity="0.3"/>
<rect x="20" y="66" width="{w - 40}" height="50" rx="25" fill="#121218"/>
<g transform="translate(52 91)"><path d="M-9 -2 v-6 a9 9 0 0 1 18 0 v6" fill="none" stroke="{lock}" stroke-width="5"/>
<rect x="-13" y="-3" width="26" height="20" rx="5" fill="{lock}"/></g>
<text x="80" y="103" font-size="30" style="fill:#d8d8e0">{url}</text>
<clipPath id="{uid}pg"><rect x="12" y="124" width="{w - 24}" height="{ph}" rx="14"/></clipPath>
<rect x="12" y="124" width="{w - 24}" height="{ph}" rx="14" fill="#f4f5f8"/>
<g clip-path="url(#{uid}pg)"><g transform="translate(12 124)">{content}</g></g>"""


def site_page(w: float, h: float) -> str:
    """An ordinary web page: hero picture, headline, text lines, a button."""
    return (f'<rect x="0" y="0" width="{w}" height="{h * 0.42}" class="fa" opacity="0.85"/>'
            f'<circle cx="{w * 0.78}" cy="{h * 0.14}" r="{h * 0.07}" fill="#fff" opacity="0.6"/>'
            f'<path d="M0 {h * 0.42} L{w * 0.3} {h * 0.22} L{w * 0.55} {h * 0.42} z" fill="#000" opacity="0.18"/>'
            f'<rect x="40" y="{h * 0.5}" width="{w * 0.6}" height="34" rx="10" fill="#2a2d38"/>'
            + "".join(f'<rect x="40" y="{h * 0.6 + k * 40}" width="{w * (0.8 - k * 0.12)}" height="18" rx="9" fill="#c8ccd6"/>' for k in range(3))
            + f'<rect x="40" y="{h * 0.82}" width="200" height="60" rx="30" class="fa"/>')


def warning_page(w: float, h: float, begin: float, small: bool = False) -> str:
    """Full-page red security warning that wipes down over the page."""
    s = 0.7 if small else 1
    cx = w / 2
    return (f'<g opacity="0">{fade(begin, 0.01)}'
            f'<rect x="0" y="0" width="{w}" height="0" fill="#b3261e">'
            f'<animate attributeName="height" from="0" to="{h}" begin="{begin}s" dur="0.35s" fill="freeze"/></rect>'
            f'<g opacity="0">{fade(begin + 0.3, 0.3)}'
            f'<g transform="translate({cx} {h * 0.36}) scale({s})">'
            f'<path d="M0 -110 L120 100 H-120 Z" fill="#fff" stroke="#fff" stroke-width="20" stroke-linejoin="round"/>'
            f'<rect x="-11" y="-40" width="22" height="90" rx="11" fill="#b3261e"/><circle cx="0" cy="76" r="13" fill="#b3261e"/></g>'
            f'<text x="{cx}" y="{h * 0.36 + 190 * s}" font-size="{int(44 * s)}" font-weight="700" text-anchor="middle" style="fill:#fff">Not secure</text>'
            f'<rect x="{cx - 150 * s}" y="{h * 0.36 + 230 * s}" width="{300 * s}" height="{24 * s}" rx="{12 * s}" fill="#fff" opacity="0.5"/>'
            f'<rect x="{cx - 110 * s}" y="{h * 0.36 + 272 * s}" width="{220 * s}" height="{24 * s}" rx="{12 * s}" fill="#fff" opacity="0.5"/>'
            f'</g></g>')


def server() -> str:
    """A web server tower at (0,0), 230x400."""
    slots = "".join(
        f'<rect x="24" y="{40 + k * 80}" width="182" height="58" rx="10" fill="#15151b"/>'
        f'<circle cx="54" cy="{69 + k * 80}" r="9" fill="{GREEN}"><animate attributeName="opacity" values="1;0.2;1" begin="{k * 0.23}s" dur="0.8s" repeatCount="indefinite"/></circle>'
        f'<rect x="80" y="{63 + k * 80}" width="100" height="12" rx="6" fill="#fff" opacity="0.15"/>' for k in range(4))
    return f"""{shadow(115, 412, 150, 18)}
<rect x="0" y="0" width="230" height="400" rx="24" fill="url(#metal)" stroke="#fff" stroke-opacity="0.3" stroke-width="4"/>
<rect x="10" y="8" width="210" height="10" rx="5" fill="#fff" opacity="0.12"/>{slots}
<rect x="24" y="360" width="182" height="14" rx="7" fill="#000" opacity="0.4"/>"""


def check(begin: float) -> str:
    return (f'<circle r="40" fill="{GREEN}"/><path d="M-18 0 l12 14 l24 -28" fill="none" stroke="#fff" '
            f'stroke-width="10" stroke-linecap="round" stroke-linejoin="round"/>')


def cross() -> str:
    return (f'<circle r="40" fill="{RED}"/><path d="M-16 -16 L16 16 M16 -16 L-16 16" stroke="#fff" '
            f'stroke-width="10" stroke-linecap="round"/>')


def person(look: str = "right") -> str:
    """A standing person at (0,0) = feet centre, about 520 tall."""
    flip = "" if look == "right" else ' transform="scale(-1 1)"'
    return f"""<g{flip}>{shadow(0, 8, 120, 16)}
<rect x="-52" y="-230" width="42" height="236" rx="20" fill="#2b3550"/>
<rect x="10" y="-230" width="42" height="236" rx="20" fill="#2b3550"/>
<path d="M-82 -230 q0 -150 82 -158 q82 8 82 158 z" class="fa2"/>
<path d="M60 -350 q60 40 74 110" fill="none" stroke="#f2c6a0" stroke-width="30" stroke-linecap="round"/>
<path d="M-60 -350 q-40 60 -40 130" fill="none" stroke="#f2c6a0" stroke-width="30" stroke-linecap="round"/>
<rect x="-16" y="-410" width="32" height="34" rx="10" fill="#e8b48c"/>
<circle cx="0" cy="-458" r="64" fill="#f2c6a0"/>
<path d="M-64 -470 q4 -66 70 -64 q56 2 62 56 q-38 -26 -132 8 z" fill="#2a1d18"/>
<circle cx="34" cy="-458" r="8" fill="#1a1a1a"/>
<path d="M30 -424 q14 6 24 -2" fill="none" stroke="#7a3f30" stroke-width="5" stroke-linecap="round"/></g>"""


def curve_path(cx: float, cy: float, k: float, a: float = -3, b: float = 5, xmax: float = 2.2) -> str:
    """The elliptic curve y^2 = x^3 + ax + b, as one path through both branches."""
    lo = -3.0
    while lo ** 3 + a * lo + b < 0:
        lo += 0.001
    xs = [lo + (xmax - lo) * (i / 160) ** 1.6 for i in range(161)]
    up = [(cx + x * k, cy - math.sqrt(max(0, x ** 3 + a * x + b)) * k) for x in xs]
    dn = [(cx + x * k, cy + math.sqrt(max(0, x ** 3 + a * x + b)) * k) for x in xs]
    ptsl = list(reversed(up)) + dn[1:]
    return "M " + " L ".join(f"{p[0]:.1f} {p[1]:.1f}" for p in ptsl)


def advisory() -> str:
    """A government security advisory document at (0,0), 420x540."""
    lines = "".join(f'<rect x="44" y="{200 + k * 44}" width="{332 - (k % 3) * 60}" height="18" rx="9" fill="#cfcabd"/>' for k in range(6))
    return f"""{shadow(210, 556, 230, 18)}
<rect x="0" y="0" width="420" height="540" rx="18" fill="url(#paper)"/>
<rect x="0" y="0" width="420" height="16" rx="8" class="fa"/>
<circle cx="80" cy="96" r="46" fill="#1f2f5a"/><circle cx="80" cy="96" r="34" fill="none" stroke="{GOLD}" stroke-width="5"/>
<path d="M80 72 l8 16 l18 3 l-13 12 l3 18 l-16 -9 l-16 9 l3 -18 l-13 -12 l18 -3 z" fill="{GOLD}"/>
{dark(146, 88, "SECURITY", 36)}{dark(146, 128, "ADVISORY", 36)}
<rect x="44" y="160" width="332" height="4" fill="#bdb7a8"/>{lines}"""


def ai_chip() -> str:
    """A glowing AI chip at (0,0), 260x260."""
    pins = "".join(
        f'<rect x="{40 + k * 40}" y="-26" width="16" height="30" rx="4" fill="#b9b9c6"/>'
        f'<rect x="{40 + k * 40}" y="256" width="16" height="30" rx="4" fill="#b9b9c6"/>'
        f'<rect x="-26" y="{40 + k * 40}" width="30" height="16" rx="4" fill="#b9b9c6"/>'
        f'<rect x="256" y="{40 + k * 40}" width="30" height="16" rx="4" fill="#b9b9c6"/>' for k in range(5))
    return f"""{shadow(130, 310, 160, 18)}{pins}
<rect x="0" y="0" width="260" height="260" rx="30" fill="url(#metal)" stroke="#fff" stroke-opacity="0.35" stroke-width="4"/>
<rect x="40" y="40" width="180" height="180" rx="18" class="fa" opacity="0.9">
<animate attributeName="opacity" values="0.55;1;0.55" dur="1.4s" repeatCount="indefinite"/></rect>
<text x="130" y="156" font-size="96" font-weight="700" text-anchor="middle" style="fill:{INK}">AI</text>"""


def envelope() -> str:
    return (f'<rect x="-60" y="-40" width="120" height="80" rx="10" fill="url(#paper)"/>'
            f'<path d="M-60 -36 L0 8 L60 -36" fill="none" stroke="#a9a39a" stroke-width="6" stroke-linejoin="round"/>'
            f'<circle cx="0" cy="10" r="14" fill="#c0392b"/>')


def calendar(month: str, day: str) -> str:
    """A tear-off calendar page at (0,0), 260x280."""
    return f"""{shadow(130, 296, 140, 14)}
<rect x="0" y="0" width="260" height="280" rx="24" fill="url(#paper)"/>
<path d="M0 24 q0 -24 24 -24 h212 q24 0 24 24 v60 h-260 z" fill="{RED}"/>
<text x="130" y="64" font-size="44" font-weight="700" text-anchor="middle" style="fill:#fff">{month}</text>
<text x="130" y="230" font-size="140" font-weight="700" text-anchor="middle" style="fill:{INK}">{day}</text>
<rect x="56" y="-16" width="20" height="40" rx="10" fill="#8d8d99"/><rect x="184" y="-16" width="20" height="40" rx="10" fill="#8d8d99"/>"""


def spin_in(x, y, inner, begin) -> str:
    return pop(x, y, inner, begin)


# ---------------------------------------------------------------- scenes
# 1. Hook: a browser with a padlock, then a full-page warning wipes over it ---------------------
BW, BH = 820, 700
save(SLUG, "hook", f"""
{place(90, 110, 1, browser(BW, BH, "your-site.com", site_page(BW - 24, BH - 130) + warning_page(BW - 24, BH - 130, 1.2), uid="h"))}
<g transform="translate(142 201)" opacity="0">{fade(1.2, 0.2)}
<circle r="22" fill="#121218"/><path d="M-12 -12 L12 12 M12 -12 L-12 12" stroke="{RED}" stroke-width="6" stroke-linecap="round"/></g>
{badge(500, 900, "CHROME · MARCH 15", 2.0)}
""")

# 2. So what's wrong with those padlocks? -------------------------------------------------------
glass = ('<circle r="95" fill="#9fd3ff" fill-opacity="0.18" stroke="#e8e8ee" stroke-width="18"/>'
         '<circle r="95" fill="none" stroke="#fff" stroke-opacity="0.5" stroke-width="4"/>'
         '<line x1="70" y1="70" x2="170" y2="170" stroke="#8d8d99" stroke-width="34" stroke-linecap="round"/>')
save(SLUG, "question", f"""
{place(430, 380, 1.35, padlock())}
<g transform="translate(250 300)"><animateTransform attributeName="transform" type="translate"
 values="250 300;560 520;330 600;250 300" dur="3.2s" repeatCount="indefinite"/>{glass}</g>
{pop(810, 240, '<circle r="88" class="fa2"/><text y="52" font-size="160" font-weight="700" text-anchor="middle" style="fill:#0a0a0a">?</text>', 0.9)}
""")

# 3. One link in the chain uses a key called P-256 ---------------------------------------------
save(SLUG, "answer", f"""
{link_h(80, 430, 0.1)}{link_h(920, 430, 0.1)}
<g transform="translate(150 260) scale(1.52)">{cert("Middleman", "P-256", RED, uid="a")}</g>
<rect x="164" y="560" width="320" height="120" rx="60" fill="none" stroke="{RED}" stroke-width="10" opacity="0" filter="url(#glow)">
<animate attributeName="opacity" values="0;1;0.3;1" begin="0.8s" dur="1.2s" fill="freeze"/></rect>
{appear(label(500, 860, "One link in the chain", 48), 1.4)}
""")

# 4. The site hands Chrome a certificate, like an ID card ---------------------------------------
fly = (f'<g opacity="0">{fade(0.6, 0.2)}<g><animateMotion path="M0 0 Q 260 -260 520 0" begin="0.6s" dur="1.3s" fill="freeze"/>'
       f'<g transform="scale(0.52)">{cert("your-site.com", uid="f")}</g></g></g>')
save(SLUG, "idcard", f"""
{place(50, 330, 1, server())}
{place(560, 250, 0.52, browser(760, 820, "your-site.com", site_page(736, 690), uid="i"))}
<g transform="translate(150 380)">{fly}</g>
{appear(label(165, 820, "Website", 44), 0.3)}
{appear(label(760, 820, "Chrome", 44), 0.3)}
{badge(500, 910, "THE SITE'S ID CARD", 2.0)}
""")

# 5. The chain: website card signed by middleman, signed by a root Chrome trusts --------------
save(SLUG, "chain", f"""
{link_v(500, 335, 1.1)}
{link_v(500, 640, 0.5)}
{pop(500, 180, place(-CW * 0.47, -CH * 0.47, 0.94, cert("Root", head="fa2", uid="r")), 1.3)}
{pop(500, 488, place(-CW * 0.47, -CH * 0.47, 0.94, cert("Middleman", uid="m")), 0.7)}
{pop(500, 796, place(-CW * 0.47, -CH * 0.47, 0.94, cert("your-site.com", uid="s")), 0.1)}
""")

# 6. Chrome checks every signature, link by link -----------------------------------------------
row = ""
for k, (t, h, b) in enumerate((("your-site", "fa", 0.5), ("Middleman", "fa", 1.1), ("Root", "fa2", 1.7))):
    x = 30 + k * 330
    row += place(x, 330, 0.62, cert(t, head=h, uid=f"k{k}"))
    row += pop(x + 143, 300, check(b), b)
beam = (f'<rect x="20" y="300" width="14" height="240" rx="7" class="fa" filter="url(#glow)" opacity="0">'
        f'<animate attributeName="opacity" values="0;1;1;0" keyTimes="0;0.1;0.9;1" begin="0.3s" dur="1.6s" fill="freeze"/>'
        f'<animate attributeName="x" from="20" to="960" begin="0.3s" dur="1.6s" fill="freeze"/></rect>')
save(SLUG, "check", f"""
{link_h(325, 420, 0)}{link_h(655, 420, 0)}
{row}
{beam}
{appear(label(500, 700, "Every signature, every link", 48), 1.0)}
""")

# 7. Of November's new certificates, 27.5% came from a P-256 middleman ------------------------
cards = []
red_set = {2, 5, 9, 12, 16, 19, 23, 27, 30, 34, 37}
for i in range(40):
    r, c = divmod(i, 8)
    x, y = 60 + c * 110, 120 + r * 110
    fill = "url(#paper)"
    card_svg = (f'<rect x="{x}" y="{y}" width="92" height="88" rx="10" fill="{fill}"/>'
                f'<rect x="{x}" y="{y}" width="92" height="20" rx="8" class="fa" opacity="0.8"/>'
                f'<circle cx="{x + 70}" cy="{y + 66}" r="12" fill="{GOLD}"/>'
                f'<rect x="{x + 12}" y="{y + 34}" width="56" height="8" rx="4" fill="#c9c4b6"/>')
    if i in red_set:
        card_svg += (f'<rect x="{x}" y="{y}" width="92" height="88" rx="10" fill="{RED}" opacity="0">'
                     f'{fade(1.3 + (i % 5) * 0.08, 0.2, 0.92)}</rect>'
                     f'<text x="{x + 46}" y="{y + 58}" font-size="26" font-weight="700" text-anchor="middle" opacity="0" style="fill:#fff">{fade(1.4, 0.2)}P-256</text>')
    cards.append(f'<g opacity="0">{fade(0.05 + i * 0.02, 0.2)}{card_svg}</g>')
save(SLUG, "count", f"""
{''.join(cards)}
{appear('<text x="500" y="790" font-size="150" text-anchor="middle" class="display fa">27.5%</text>', 1.7)}
{appear(label(500, 880, "of November's new certificates", 44), 2.0)}
""")

# 8. Signal, Visa and Coinbase were spotted on chains like that --------------------------------
mini = lambda u, uid: browser(520, 340, u, site_page(496, 210), RED, uid)
save(SLUG, "sites", f"""
{pop(330, 300, place(-260, -170, 1, mini("signal.org", "s1")), 0.1)}
{pop(560, 500, place(-260, -170, 1, mini("visa.com", "s2")), 0.5)}
{pop(670, 700, place(-260, -170, 1, mini("coinbase.com", "s3")), 0.9)}
{pop(850, 250, f'<g transform="scale(1.1)">{keytag(-95, -30, "P-256", RED)}</g>', 1.4)}
""")

# 9. But: nobody has publicly shown P-256 being broken -----------------------------------------
cpath = curve_path(500, 470, 110)
pts_hop = [(500 + x * 110, 470 - math.sqrt(x ** 3 - 3 * x + 5) * 110) for x in (-1.6, 0.4, 1.9)]
hops = "".join(pop(px, py, f'<circle r="20" class="fa2"/>', 0.8 + k * 0.35) for k, (px, py) in enumerate(pts_hop))
save(SLUG, "unbroken", f"""
<line x1="120" y1="470" x2="900" y2="470" stroke="#fff" stroke-opacity="0.2" stroke-width="4"/>
<line x1="500" y1="120" x2="500" y2="820" stroke="#fff" stroke-opacity="0.2" stroke-width="4"/>
{draw(cpath, 0.1, 1.0, "nf sa", 12)}
{hops}
{place(860, 400, 0.42, padlock())}
{badge(500, 900, "NO PUBLIC BREAK", 1.8)}
""")

# 10. The NSA said AI companies privately disclosed discoveries -------------------------------
save(SLUG, "nsa", f"""
{place(80, 280, 1, ai_chip())}
<g opacity="0">{fade(0.6, 0.2)}<g><animateMotion path="M210 400 Q 400 250 600 420" begin="0.6s" dur="1.2s" fill="freeze"/>
<g transform="scale(1.2)">{envelope()}</g></g></g>
{place(540, 170, 0.95, advisory())}
<g transform="translate(750 560) rotate(-12)" opacity="0">{fade(1.9, 0.15)}
<animateTransform attributeName="transform" type="scale" values="1.6;1" begin="1.9s" dur="0.25s" fill="freeze" additive="sum"/>
<rect x="-150" y="-46" width="300" height="92" rx="12" fill="none" stroke="{RED}" stroke-width="10"/>
<text x="0" y="20" font-size="58" font-weight="700" text-anchor="middle" style="fill:{RED}">URGENT</text></g>
{appear(label(210, 650, "AI companies", 44), 0.3)}
""")

# 11. Some cryptographers suspect these curves are weaker than thought ---------------------------
cpath2 = curve_path(470, 460, 105)
save(SLUG, "suspect", f"""
<line x1="100" y1="460" x2="880" y2="460" stroke="#fff" stroke-opacity="0.2" stroke-width="4"/>
{draw(cpath2, 0, 0.8, "nf sa", 12)}
<g transform="translate(840 380)">
<g><animateTransform attributeName="transform" type="rotate" values="0;-4;4;-3;0" begin="1.2s" dur="0.5s" repeatCount="indefinite"/>
<g transform="scale(0.6)">{padlock()}
<path d="M-40 20 L-10 80 L-50 130 L-5 200" fill="none" stroke="{INK}" stroke-width="10" stroke-linejoin="round"
 pathLength="1" stroke-dasharray="1" stroke-dashoffset="1"><animate attributeName="stroke-dashoffset" from="1" to="0" begin="1.0s" dur="0.5s" fill="freeze"/></path></g></g></g>
{pop(860, 190, '<circle r="70" class="fa2"/><text y="44" font-size="130" font-weight="700" text-anchor="middle" style="fill:#0a0a0a">?</text>', 1.5)}
{appear(label(500, 880, "Weaker than we thought?", 50), 1.7)}
""")

# 12. After March 15, a full-page warning instead of the site -----------------------------------
scr_w, scr_h = 276, 516
pscreen = site_page(scr_w, scr_h) + warning_page(scr_w, scr_h, 1.0, small=True)
save(SLUG, "warning", f"""
{shadow(680, 860, 200, 24)}
{bob(phone(530, 220, 300, 540, f'<clipPath id="wpc"><rect width="{scr_w}" height="{scr_h}" rx="30"/></clipPath><g clip-path="url(#wpc)">{pscreen}</g>'), 6, 3)}
{pop(250, 420, place(-130, -140, 1, calendar("MAR", "15")), 0.2)}
{appear(label(250, 720, "2027", 50, "fa"), 0.5)}
{badge(500, 910, "FULL-PAGE WARNING", 1.6)}
""")

# 13. The fix: swap the middleman for one without a P-256 key ----------------------------------
old = (f'<g><animateTransform attributeName="transform" type="translate" values="0 0;0 0;-700 60" keyTimes="0;0.4;1" begin="0.2s" dur="1.6s" fill="freeze"/>'
       f'<animate attributeName="opacity" values="1;1;0" keyTimes="0;0.5;1" begin="0.2s" dur="1.4s" fill="freeze"/>'
       f'{place(430, 280, 0.66, cert("Middleman", "P-256", RED, uid="o"))}</g>')
new = (f'<g transform="translate(700 0)"><animateTransform attributeName="transform" type="translate" from="700 0" to="0 0" begin="1.2s" dur="0.7s" fill="freeze"/>'
       f'{place(430, 280, 0.66, cert("Middleman", "P-384", "#1e9e5a", uid="n"))}</g>')
save(SLUG, "fix", f"""
{place(200, 800, 1.0, person())}
{link_v(582, 250, 0)}
{place(430, 50, 0.66, cert("Root", head="fa2", uid="r2"))}
{link_v(582, 490, 0)}
{old}{new}
{place(430, 520, 0.66, cert("your-site.com", uid="s2"))}
{pop(860, 360, check(2.0), 2.0)}
{appear(label(640, 900, "Let's Encrypt uses P-384", 46), 2.0)}
""")

# 14. Merkle Tree Certificates: one signature covers millions -----------------------------------
levels = [(220, [500]), (380, [300, 700]), (540, [190, 410, 590, 810]), (700, [135, 245, 355, 465, 535, 645, 755, 865])]
edges, nodes = [], []
for li in range(1, 4):
    y, xs = levels[li]
    py_, pxs = levels[li - 1]
    for j, x in enumerate(xs):
        px_ = pxs[j // 2]
        b = 1.4 - li * 0.3
        edges.append(draw(f"M{x} {y} L{px_} {py_}", b, 0.3, "nf sw", 6, 'opacity="0.6"'))
path_hi = {(3, 5), (2, 2), (1, 1), (0, 0)}
for li, (y, xs) in enumerate(levels):
    for j, x in enumerate(xs):
        b = 0.1 if li == 3 else 1.4 - li * 0.3 + 0.3
        if li == 3:
            inner = (f'<rect x="-40" y="-28" width="80" height="56" rx="8" fill="url(#paper)"/>'
                     f'<rect x="-40" y="-28" width="80" height="14" rx="6" class="fa"/>'
                     f'<circle cx="22" cy="14" r="8" fill="{GOLD}"/>')
        elif li == 0:
            inner = (f'<circle r="62" fill="{GOLD}"/><circle r="46" fill="none" stroke="#a87b16" stroke-width="6"/>'
                     f'<path d="M0 -26 l8 16 l18 3 l-13 12 l3 18 l-16 -9 l-16 9 l3 -18 l-13 -12 l18 -3 z" fill="#a87b16"/>')
        else:
            hi = "fa2" if (li, j) in path_hi else "fw"
            inner = f'<circle r="30" class="{hi}"/><circle r="30" fill="none" stroke="#000" stroke-opacity="0.25" stroke-width="5"/>'
        nodes.append(pop(x, y, inner, b))
glowpath = draw("M645 700 L590 540 L700 380 L500 220", 1.9, 0.6, "nf sa2", 14, 'filter="url(#glow)"')
save(SLUG, "merkle", f"""
{''.join(edges)}{glowpath}{''.join(nodes)}
{appear(label(500, 110, "One signature", 46, "fa"), 1.4)}
{appear(label(500, 880, "covers millions of certificates", 46), 1.8)}
""")

# 15. Payoff: the padlock gets swapped before anyone proves it's broken --------------------------
old_lock = (f'<g><animateTransform attributeName="transform" type="translate" values="0 0;0 0;0 700" keyTimes="0;0.35;1" begin="0s" dur="1.6s" fill="freeze"/>'
            f'<animate attributeName="opacity" values="1;1;0" keyTimes="0;0.5;1" dur="1.6s" fill="freeze"/>'
            f'{place(500, 360, 1.1, padlock())}{pop(500, 500, keytag(-95, -30, "P-256", RED), 0.1)}</g>')
save(SLUG, "payoff", f"""
{old_lock}
<g opacity="0">{fade(1.3, 0.1)}{waves(500, 470, "sa", 3, 120, 460, 2.2, 8, 0.6, 1.3)}</g>
{pop(500, 360, place(0, 0, 1.1, padlock("url(#steel)", 'stroke-width="4"')) + f'<g transform="translate(0 150)">{keytag(-100, -30, "new key", GREEN, 220)}</g>', 1.3)}
""")
print("done")
