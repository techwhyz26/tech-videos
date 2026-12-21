"""Illustrations for the 'slate-truck-no-paint' video. Run:  python tools/art_slate_truck_no_paint.py

The Slate truck is drawn once from the side (panel by panel, so it can be exploded, wrapped or turned into
an SUV) and once from the front. Side view: (0,0) = ground under the rear bumper, 900 long, 351 tall, facing right.
"""
from artlib import appear, badge, bob, draw, fade, label, pop, save, shadow

SLUG = "slate-truck-no-paint"
RED = "#ff3b30"
BLUE = "#3aa0ff"
TRIM = "#33373e"

EXTRA_DEFS = """<defs>
<linearGradient id="slate" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#c3cad3"/><stop offset="0.45" stop-color="#99a2ad"/><stop offset="1" stop-color="#6b747f"/></linearGradient>
<linearGradient id="redwrap" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ff7a6e"/><stop offset="0.45" stop-color="#ee3527"/><stop offset="1" stop-color="#a31710"/></linearGradient>
<linearGradient id="glass" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#4f6a7d"/><stop offset="0.5" stop-color="#22313d"/><stop offset="1" stop-color="#121a21"/></linearGradient>
<linearGradient id="yellow" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#ffd76a"/><stop offset="1" stop-color="#c98a16"/></linearGradient>
<linearGradient id="tube" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#8a909b"/><stop offset="0.4" stop-color="#e2e6ec"/><stop offset="1" stop-color="#5a606b"/></linearGradient>
<radialGradient id="spot"><stop offset="0" stop-color="#f5c451" stop-opacity="0.34"/><stop offset="1" stop-color="#f5c451" stop-opacity="0"/></radialGradient>
</defs>"""


def place(x: float, y: float, s: float, inner: str) -> str:
    return f'<g transform="translate({x} {y}) scale({s})">{inner}</g>'


def spot(cx: float, cy: float, rx: float, ry: float) -> str:
    return f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" fill="url(#spot)"/>'


def slide(inner: str, dx: float, dy: float, begin: float, dur: float = 0.6, back: bool = False) -> str:
    """Move a group from (dx,dy) into place (or away to it, with back=True), eased."""
    a, b = (f"{dx} {dy}", "0 0") if not back else ("0 0", f"{dx} {dy}")
    return (f'<g transform="translate({a})"><animateTransform attributeName="transform" type="translate" values="{a};{b}" '
            f'calcMode="spline" keySplines="0.2 0.8 0.2 1" keyTimes="0;1" begin="{begin}s" dur="{dur}s" fill="freeze"/>{inner}</g>')


def floor(y: float, moving: bool = False) -> str:
    dash = ""
    if moving:
        dash = (f'<line x1="-300" y1="{y + 46}" x2="1300" y2="{y + 46}" stroke="#f5c451" stroke-width="10" stroke-dasharray="90 70" opacity="0.8">'
                f'<animate attributeName="stroke-dashoffset" from="0" to="160" dur="0.4s" repeatCount="indefinite"/></line>')
    return f'<line x1="-60" y1="{y}" x2="1060" y2="{y}" stroke="#fff" stroke-opacity="0.28" stroke-width="4"/>{dash}'


# --- the truck, side view ---------------------------------------------------------------------
P = {
    "bed": "M12 -216 H338 V-62 H270 A98 98 0 0 0 74 -62 H12 Z",
    "cab": "M346 -216 V-334 Q346 -351 363 -351 H560 Q578 -351 589 -338 L672 -216 Z",
    "door": "M348 -212 H562 V-72 Q562 -62 552 -62 H358 Q348 -62 348 -72 Z",
    "fender": "M570 -212 H872 Q893 -212 893 -190 V-62 H833 A98 98 0 0 0 637 -62 H570 Z",
    "hood": "M668 -232 H850 Q884 -230 892 -214 H656 Z",
}
TOPPER = "M12 -220 V-334 Q12 -351 29 -351 H344 V-220 Z"


def wheel(x: float, spin: bool = True, r: float = 76) -> str:
    rot = '<animateTransform attributeName="transform" type="rotate" from="0" to="360" dur="0.9s" repeatCount="indefinite"/>' if spin else ""
    holes = "".join(f'<rect x="-9" y="-41" width="18" height="17" rx="7" fill="#22252b" transform="rotate({k * 45})"/>' for k in range(8))
    lugs = "".join(f'<circle cx="0" cy="-13" r="3.4" fill="#3a3e46" transform="rotate({k * 72})"/>' for k in range(5))
    return (f'<g transform="translate({x} {-r})"><circle r="{r}" fill="#17181c" stroke="#5d626c" stroke-width="4"/>'
            f'<circle r="{r - 11}" fill="none" stroke="#33363d" stroke-width="5" stroke-dasharray="12 8"/>'
            f'<circle r="50" fill="url(#steel)" stroke="#555b66" stroke-width="3"/>'
            f'<g>{rot}{holes}{lugs}</g><circle r="7" fill="#555b66"/></g>')


def chassis() -> str:
    """Steel frame, battery and seats: what is left without the panels."""
    return (f'<rect x="22" y="-92" width="860" height="24" rx="6" fill="url(#tube)"/>'
            f'<rect x="282" y="-88" width="346" height="48" rx="9" fill="url(#metal)" stroke="#fff" stroke-opacity="0.35" stroke-width="3"/>'
            + "".join(f'<line x1="{318 + k * 46}" y1="-80" x2="{318 + k * 46}" y2="-48" stroke="#7d828d" stroke-width="4"/>' for k in range(7)))


def skeleton() -> str:
    """The bare steel cage that the plastic panels bolt onto."""
    t = 'fill="none" stroke="url(#steel)" stroke-width="13" stroke-linejoin="round" stroke-linecap="round"'
    return (chassis() + f'<path d="M352 -88 V-338 H572 L662 -212 H874 V-88 M352 -212 H662 M566 -212 V-88 M28 -88 V-205 H352" {t}/>')


def cabin() -> str:
    """Seat and steering wheel seen through the side window."""
    return ('<path d="M400 -216 L392 -296 Q391 -306 402 -306 H424 Q434 -306 436 -296 L450 -216 Z" fill="#59616c"/>'
            '<rect x="398" y="-326" width="30" height="26" rx="8" fill="#59616c"/>'
            '<ellipse cx="560" cy="-240" rx="8" ry="30" fill="none" stroke="#8e96a1" stroke-width="7" transform="rotate(-24 560 -240)"/>')


def cab_panel(fill: str) -> str:
    return (f'<path d="{P["cab"]} M374 -224 H634 L574 -318 Q570 -324 562 -324 H380 Q374 -324 374 -318 Z" fill-rule="evenodd" fill="{fill}" '
            f'stroke="#2b2f35" stroke-width="3"/>')


def screws(pts) -> str:
    return "".join(f'<circle cx="{x}" cy="{y}" r="4.5" fill="#3b4048"/><circle cx="{x - 1}" cy="{y - 1}" r="1.6" fill="#dfe4ea"/>' for x, y in pts)


def door_panel(fill: str) -> str:
    return (f'<path d="{P["door"]}" fill="{fill}" stroke="#2b2f35" stroke-width="3"/>'
            f'<rect x="366" y="-190" width="54" height="15" rx="7" fill="{TRIM}"/>'
            f'<path d="M352 -104 H558" stroke="#000" stroke-opacity="0.22" stroke-width="4"/>')


def bed_panel(fill: str) -> str:
    return (f'<path d="{P["bed"]}" fill="{fill}" stroke="#2b2f35" stroke-width="3"/>'
            f'<rect x="10" y="-222" width="330" height="13" rx="5" fill="{TRIM}"/>'
            f'<path d="M282 -62 A110 110 0 0 0 62 -62" fill="none" stroke="{TRIM}" stroke-width="22"/>' + screws([(28, -192), (322, -192), (322, -80), (30, -80)]))


def fender_panel(fill: str) -> str:
    return (f'<path d="{P["fender"]}" fill="{fill}" stroke="#2b2f35" stroke-width="3"/>'
            f'<path d="M845 -62 A110 110 0 0 0 625 -62" fill="none" stroke="{TRIM}" stroke-width="22"/>'
            f'<ellipse cx="884" cy="-172" rx="11" ry="25" fill="#fff6d8" stroke="#3b4048" stroke-width="4"/>' + screws([(586, -192), (586, -80), (840, -194)]))


def hood_panel(fill: str) -> str:
    return f'<path d="{P["hood"]}" fill="{fill}" stroke="#2b2f35" stroke-width="3"/>'


def bumpers() -> str:
    return (f'<rect x="868" y="-116" width="42" height="56" rx="10" fill="{TRIM}" stroke="#666d78" stroke-width="3"/>'
            f'<rect x="-10" y="-104" width="36" height="42" rx="8" fill="{TRIM}" stroke="#666d78" stroke-width="3"/>'
            f'<rect x="9" y="-198" width="13" height="58" rx="5" fill="{RED}"/>')


def topper(fill: str = "url(#slate)") -> str:
    return (f'<path d="{TOPPER} M44 -234 H318 V-322 H52 Q44 -322 44 -314 Z" fill-rule="evenodd" fill="{fill}" stroke="#2b2f35" stroke-width="3"/>'
            f'<path d="M44 -234 H318 V-322 H52 Q44 -322 44 -314 Z" fill="#7ba7c2" opacity="0.22"/>'
            f'<path d="M90 -238 L150 -318 M120 -238 L180 -318" stroke="#fff" stroke-opacity="0.22" stroke-width="9"/>')


def truck(fill: str = "url(#slate)", spin: bool = True) -> str:
    body = (f'<path d="M374 -220 V-324 H568 L636 -220 Z" fill="url(#glass)"/>{cabin()}'
            f'<path d="M440 -224 L510 -322 M470 -224 L540 -322" stroke="#fff" stroke-opacity="0.18" stroke-width="10"/>'
            + cab_panel(fill) + bed_panel(fill) + door_panel(fill) + fender_panel(fill) + hood_panel(fill) + bumpers()
            + '<path d="M600 -246 h30 q10 0 10 10 v22 h-34 z" fill="#33373e" stroke="#666d78" stroke-width="2"/>'
            + '<path d="M364 -344 H560" stroke="#fff" stroke-opacity="0.6" stroke-width="5" stroke-linecap="round"/>'
            + '<path d="M690 -226 H846" stroke="#fff" stroke-opacity="0.6" stroke-width="4" stroke-linecap="round"/>')
    if spin:
        body = bob(body, 4, 0.45)
    return (shadow(450, 4, 470, 20, 0.8) + chassis() + '<rect x="70" y="-150" width="204" height="84" fill="#0c0d10"/>'
            '<rect x="634" y="-150" width="204" height="84" fill="#0c0d10"/>' + body + wheel(172, spin) + wheel(735, spin))


# --- the truck, front view: 600 wide, 580 tall, (0,0) = ground centre ---------------------------
def face(fill: str = "url(#slate)") -> str:
    lamps = "".join(
        f'<circle cx="{x}" cy="-262" r="50" fill="#24272d"/><circle cx="{x}" cy="-262" r="40" fill="#fff6d8" filter="url(#glow)"/>'
        f'<circle cx="{x}" cy="-262" r="24" fill="#fff"/>' for x in (-205, 205))
    grille = "".join(f'<rect x="{-128 + k * 38}" y="-296" width="22" height="66" rx="9" fill="#14161a"/>' for k in range(7))
    return f"""{shadow(0, 4, 320, 24, 0.8)}
<rect x="-282" y="-130" width="92" height="130" rx="20" fill="#17181c" stroke="#5d626c" stroke-width="4"/>
<rect x="190" y="-130" width="92" height="130" rx="20" fill="#17181c" stroke="#5d626c" stroke-width="4"/>
<path d="M-240 -380 L-196 -560 Q-190 -580 -168 -580 H168 Q190 -580 196 -560 L240 -380 Z" fill="{fill}" stroke="#2b2f35" stroke-width="4"/>
<path d="M-206 -388 L-170 -544 Q-168 -552 -158 -552 H158 Q168 -552 170 -544 L206 -388 Z" fill="url(#glass)"/>
<path d="M-90 -400 L-20 -544 M-50 -400 L20 -544" stroke="#fff" stroke-opacity="0.2" stroke-width="14"/>
<rect x="-300" y="-420" width="52" height="46" rx="12" fill="{TRIM}" stroke="#666d78" stroke-width="3"/>
<rect x="248" y="-420" width="52" height="46" rx="12" fill="{TRIM}" stroke="#666d78" stroke-width="3"/>
<path d="M-262 -330 Q-258 -388 -214 -390 H214 Q258 -388 262 -330 Z" fill="{fill}" stroke="#2b2f35" stroke-width="4"/>
<path d="M-200 -378 H200" stroke="#fff" stroke-opacity="0.55" stroke-width="6" stroke-linecap="round"/>
<rect x="-286" y="-334" width="572" height="190" rx="22" fill="{fill}" stroke="#2b2f35" stroke-width="4"/>
<rect x="-150" y="-312" width="300" height="98" rx="16" fill="{TRIM}"/>{grille}{lamps}
<rect x="-296" y="-168" width="592" height="100" rx="24" fill="{TRIM}" stroke="#666d78" stroke-width="4"/>
<rect x="-90" y="-146" width="180" height="52" rx="8" fill="url(#paper)"/>
<text x="0" y="-108" font-size="38" font-weight="700" text-anchor="middle" style="fill:#16161c">SLATE</text>"""


# --- other objects ----------------------------------------------------------------------------
def paint_can() -> str:
    """An open can of red paint dripping, about 200x230, centred on (0,0)."""
    return f"""<path d="M-84 -66 A84 96 0 0 1 84 -66" fill="none" stroke="#aeb4be" stroke-width="8"/>
<path d="M-86 -60 V84 Q-86 108 0 108 Q86 108 86 84 V-60 Z" fill="url(#tube)"/>
<rect x="-86" y="0" width="172" height="70" fill="#f7f7fa"/><rect x="-60" y="18" width="120" height="34" rx="8" fill="{BLUE}"/>
<ellipse cx="0" cy="-60" rx="86" ry="24" fill="#d9dde3"/><ellipse cx="0" cy="-60" rx="74" ry="18" fill="{BLUE}"/>
<path d="M-60 -50 Q-62 20 -50 22 Q-38 20 -38 -44 Z M-20 -42 Q-22 -2 -12 0 Q-2 -2 -2 -42 Z" fill="{BLUE}"/>"""


def banned(r: float, width: float = 20) -> str:
    k = r * 0.707
    return (f'<circle r="{r}" fill="none" stroke="{RED}" stroke-width="{width}"/>'
            f'<line x1="{-k}" y1="{-k}" x2="{k}" y2="{k}" stroke="{RED}" stroke-width="{width}"/>')


CROSS = f'<circle r="46" fill="{RED}"/><path d="M-19 -19 L19 19 M19 -19 L-19 19" stroke="#fff" stroke-width="12" stroke-linecap="round"/>'


def robot(a1: tuple, a2: tuple, dur: float, tool: str, s: float = 1) -> str:
    """Yellow factory robot; base at (0,0). a1/a2 = the angles each arm swings between."""
    def swing(a):
        return (f'<animateTransform attributeName="transform" type="rotate" values="{a[0]};{a[1]};{a[0]}" calcMode="spline" '
                f'keySplines="0.4 0 0.6 1;0.4 0 0.6 1" keyTimes="0;0.5;1" dur="{dur}s" repeatCount="indefinite"/>')
    joint = '<circle r="30" fill="#2b2e35" stroke="#8b919c" stroke-width="5"/><circle r="10" fill="#aeb4be"/>'
    return place(0, 0, s, f"""<rect x="-70" y="-26" width="140" height="26" rx="6" fill="#3a3e46"/>
<path d="M-46 -26 L-34 -88 H34 L46 -26 Z" fill="url(#yellow)"/>
<g transform="translate(0 -96)"><g transform="rotate({a1[0]})">{swing(a1)}
<rect x="-24" y="-200" width="48" height="205" rx="22" fill="url(#yellow)"/>
<g transform="translate(0 -196)"><g transform="rotate({a2[0]})">{swing(a2)}
<rect x="-18" y="-170" width="36" height="175" rx="16" fill="url(#yellow)"/><g transform="translate(0 -172)">{tool}</g></g>{joint}</g></g>{joint}</g>""")


def loose_door(fill: str) -> str:
    """One door skin on its own, centred on (0,0), 214x150."""
    return f'<g transform="translate(-455 137)">{door_panel(fill)}</g>'


def scene(name: str, body: str) -> None:
    save(SLUG, name, EXTRA_DEFS + body)


# 1 + 12. The Slate truck, no paint (also the last scene: everything is there from frame one and only loops)
speed = "".join(
    f'<line x1="0" y1="{y}" x2="{w}" y2="{y}" stroke="#fff" stroke-width="6" stroke-linecap="round" opacity="0.35">'
    f'<animateTransform attributeName="transform" type="translate" from="{1050 - k * 90} 0" to="{-500 - k * 90} 0" dur="{0.7 + k * 0.13:.2f}s" repeatCount="indefinite"/></line>'
    for k, (y, w) in enumerate(((330, 190), (420, 120), (510, 240))))
scene("hook", f"""
{spot(500, 600, 620, 420)}
<text x="500" y="222" font-size="236" text-anchor="middle" class="display fa">NO PAINT</text>
{speed}{floor(800, True)}
{place(22, 800, 1.06, truck())}
<g transform="translate(835 420)"><g><animateTransform attributeName="transform" type="rotate" values="-7;7;-7" dur="1.2s" repeatCount="indefinite"/>
{place(0, 0, 0.82, paint_can())}{banned(124, 20)}</g></g>
<text x="500" y="980" font-size="96" text-anchor="middle" class="display fw">SLATE TRUCK</text>
""")

# 2. No radio, no touchscreen, wind the windows by hand --------------------------------------------------
radio = """<rect x="-190" y="-80" width="380" height="160" rx="18" fill="url(#metal)" stroke="#fff" stroke-opacity="0.35" stroke-width="4"/>
<rect x="-90" y="-54" width="180" height="62" rx="8" fill="#0a0a0d"/><text x="0" y="-8" font-size="46" font-weight="700" text-anchor="middle" class="fa">98.5</text>
<circle cx="-140" cy="0" r="34" fill="url(#steel)"/><line x1="-140" y1="-28" x2="-140" y2="-10" stroke="#333" stroke-width="7"/>
<circle cx="140" cy="0" r="34" fill="url(#steel)"/><line x1="140" y1="-28" x2="140" y2="-10" stroke="#333" stroke-width="7"/>
""" + "".join(f'<rect x="{-88 + k * 46}" y="28" width="38" height="28" rx="6" fill="#6b707c"/>' for k in range(4))
tablet = """<rect x="-175" y="-110" width="350" height="220" rx="22" fill="url(#metal)" stroke="#fff" stroke-opacity="0.4" stroke-width="4"/>
<rect x="-159" y="-94" width="318" height="188" rx="12" fill="#143247"/>
<path d="M-159 40 L-60 -10 L20 50 L159 -50 M-40 -94 L-60 -10 L-30 94" fill="none" stroke="#7fa6bd" stroke-width="12"/>
<path d="M-60 -10 L20 50 L90 0" fill="none" class="sa" stroke-width="12"/><circle cx="90" cy="0" r="14" class="fa2"/>"""
scene("missing", f"""
{place(250, 130, 1, radio)}{place(752, 130, 1, tablet)}
{pop(250, 130, place(0, 0, 1.7, CROSS), 0.45)}{pop(752, 130, place(0, 0, 1.7, CROSS), 1.15)}
<clipPath id="winclip"><path d="M150 310 H700 L850 560 H150 Z"/></clipPath>
<path d="M120 1010 V300 Q120 280 140 280 H706 Q722 280 730 294 L880 550 V1010 Z" fill="url(#slate)" stroke="#2b2f35" stroke-width="5"/>
<path d="M150 310 H700 L850 560 H150 Z" fill="#0d141a"/>
<g clip-path="url(#winclip)"><g><animateTransform attributeName="transform" type="translate" values="0 210;0 210;0 10" keyTimes="0;0.35;1" dur="3.6s" fill="freeze"/>
<path d="M150 310 H700 L850 560 H150 Z" fill="#7ba7c2" opacity="0.75"/><path d="M150 310 H700" stroke="#fff" stroke-width="8"/>
<path d="M250 560 L400 310 M320 560 L470 310" stroke="#fff" stroke-opacity="0.4" stroke-width="18"/></g></g>
<path d="M150 600 H850 V980 H150 Z" fill="{TRIM}"/><rect x="190" y="640" width="230" height="60" rx="26" fill="#59616c"/>
<path d="M190 900 H440" stroke="#59616c" stroke-width="16" stroke-linecap="round"/>
<g transform="translate(630 790)"><circle r="62" fill="#1b1d22" stroke="#8b919c" stroke-width="6"/>
<g><animateTransform attributeName="transform" type="rotate" from="0" to="-360" dur="1.1s" repeatCount="indefinite"/>
<rect x="-24" y="-24" width="190" height="48" rx="24" fill="url(#tube)" stroke="#30343b" stroke-width="3"/>
<circle cx="142" cy="0" r="40" class="fa" stroke="#30343b" stroke-width="5"/><circle cx="130" cy="-12" r="11" fill="#fff" opacity="0.7"/></g><circle r="17" fill="#30343b"/></g>
""")

# 3. So why is Jeff Bezos backing it? A stylised investor throwing notes into the truck bed -------------------
note = ('<rect x="-52" y="-27" width="104" height="54" rx="7" fill="#7fd08c" stroke="#22643a" stroke-width="5"/>'
        '<circle r="17" fill="#22643a"/><text y="10" font-size="28" font-weight="700" text-anchor="middle" style="fill:#d9ffe0">$</text>')
notes = "".join(
    f'<g opacity="0"><animateMotion path="M330 500 Q 440 {150 + k % 2 * 60} {610 + k * 14} 640" begin="{k * 0.28:.2f}s" dur="1.4s" repeatCount="indefinite"/>'
    f'<animate attributeName="opacity" values="0;1;1;0" keyTimes="0;0.08;0.85;1" begin="{k * 0.28:.2f}s" dur="1.4s" repeatCount="indefinite"/>'
    f'<g transform="rotate({-20 + k * 13})">{note}</g></g>' for k in range(5))
investor = f"""{shadow(0, 4, 150, 20)}
<path d="M-62 -260 L-72 0 H-14 L0 -200 L14 0 H72 L62 -260 Z" fill="#2f4666"/>
<rect x="-86" y="-18" width="76" height="22" rx="10" fill="#d8d8e0"/><rect x="10" y="-18" width="76" height="22" rx="10" fill="#d8d8e0"/>
<path d="M-84 -470 Q-86 -500 -52 -506 H52 Q86 -500 84 -470 L74 -240 H-74 Z" fill="#46536b"/>
<path d="M-26 -506 L0 -460 L26 -506 Z" fill="#f4f4f8"/><path d="M0 -460 V-242" stroke="#2c3546" stroke-width="6"/>
<path d="M-72 -480 Q-120 -400 -96 -300" fill="none" stroke="#3b475c" stroke-width="40" stroke-linecap="round"/>
<circle cx="-95" cy="-288" r="21" fill="#e2ae88"/>
<g transform="translate(70 -478)"><g><animateTransform attributeName="transform" type="rotate" values="0;-24;0" dur="0.7s" repeatCount="indefinite"/>
<path d="M0 0 L78 26 L128 -52" fill="none" stroke="#46536b" stroke-width="40" stroke-linecap="round" stroke-linejoin="round"/><circle cx="136" cy="-66" r="23" fill="#e2ae88"/></g></g>
<rect x="-20" y="-540" width="40" height="44" fill="#cf9a75"/><ellipse cx="0" cy="-592" rx="56" ry="66" fill="#e2ae88"/>"""
scene("bezos", f"""
{spot(500, 600, 600, 420)}{floor(880)}
{place(400, 880, 0.64, truck(spin=False))}
{place(150, 880, 0.98, investor)}
{notes}
<text x="640" y="150" font-size="124" text-anchor="middle" class="display fa">JEFF BEZOS</text>
{pop(830, 420, '<circle r="86" class="fa2"/><text y="50" font-size="150" font-weight="700" text-anchor="middle" style="fill:#0a0a0a">?</text>', 0.5)}
""")

# 4. Everything missing makes it cheaper: a receipt with the costs struck out ----------------------------------
items = [("PAINT SHOP", 612), ("STEEL STAMPING", 764), ("RADIO", 432), ("TOUCHSCREEN", 696), ("POWER WINDOWS", 782)]  # text, end of its strike
rows = "".join(
    f'<text x="215" y="{330 + k * 104}" font-size="58" font-weight="700" style="fill:#1a1a20">{t}</text>'
    + draw(f"M200 {314 + k * 104} L{end} {306 + k * 104}", 0.2 + k * 0.22, 0.2, "nf", 10, f'stroke="{RED}"')
    for k, (t, end) in enumerate(items))
zig = " ".join(f"L{840 - k * 40} {900 if k % 2 else 930}" for k in range(18))
scene("receipt", f"""{shadow(500, 945, 350, 24)}
<g><animateTransform attributeName="transform" type="rotate" values="-1.5 500 60;1.5 500 60;-1.5 500 60" dur="3s" repeatCount="indefinite"/>
<path d="M160 60 H840 V900 {zig} Z" fill="url(#paper)"/>
<text x="500" y="180" font-size="100" text-anchor="middle" class="display" style="fill:#1a1a20">SLATE TRUCK</text>
<line x1="200" y1="220" x2="800" y2="220" stroke="#1a1a20" stroke-width="6" stroke-dasharray="18 12"/>
{rows}<line x1="200" y1="790" x2="800" y2="790" stroke="#1a1a20" stroke-width="6" stroke-dasharray="18 12"/>
<text x="215" y="865" font-size="60" font-weight="700" style="fill:#1a1a20">COST</text>
<g><animateTransform attributeName="transform" type="translate" values="0 -10;0 12;0 -10" dur="0.8s" repeatCount="indefinite"/>
<path d="M735 805 V850 M705 834 L735 868 L765 834" fill="none" stroke="#1f9d55" stroke-width="18" stroke-linecap="round" stroke-linejoin="round"/></g></g>
""")

# 5. Most cars: stamped from steel, then painted -----------------------------------------------------------
mist = "".join(
    f'<circle r="{7 + k % 3 * 5}" fill="{RED}" opacity="0"><animateMotion path="M720 440 L{640 + k * 26} {600 + k % 2 * 40}" begin="{k * 0.07:.2f}s" dur="0.5s" repeatCount="indefinite"/>'
    f'<animate attributeName="opacity" values="0.9;0.5;0" begin="{k * 0.07:.2f}s" dur="0.5s" repeatCount="indefinite"/></circle>' for k in range(9))
gun = '<path d="M-20 0 H20 V-34 H-20 Z" fill="#aeb4be"/><path d="M-13 -34 H13 L7 -62 H-7 Z" fill="#555b66"/>'
scene("stamped", f"""
{shadow(240, 900, 260, 22)}
<rect x="30" y="80" width="420" height="90" rx="14" fill="url(#metal)" stroke="#fff" stroke-opacity="0.35" stroke-width="4"/>
<rect x="44" y="160" width="46" height="740" fill="url(#steel)"/><rect x="390" y="160" width="46" height="740" fill="url(#steel)"/>
<rect x="20" y="790" width="440" height="110" rx="12" fill="url(#metal)" stroke="#fff" stroke-opacity="0.35" stroke-width="4"/>
<path d="M110 790 V735 H175 L195 755 H285 L305 735 H370 V790 Z" fill="#666d78"/>
<path d="M90 722 H390" stroke="#e8ecf2" stroke-width="16" stroke-linecap="round"><animate attributeName="d" values="M90 722 H190 H290 H390;M90 722 H190 H290 H390;M96 724 H182 L202 742 H278 L298 724 H384;M96 724 H182 L202 742 H278 L298 724 H384" keyTimes="0;0.3;0.36;1" dur="1.6s" repeatCount="indefinite"/></path>
<g><animateTransform attributeName="transform" type="translate" values="0 0;0 270;0 270;0 0;0 0" keyTimes="0;0.35;0.5;0.85;1" dur="1.6s" repeatCount="indefinite"/>
<rect x="190" y="-90" width="100" height="380" fill="url(#tube)"/><rect x="92" y="280" width="296" height="120" rx="10" fill="url(#yellow)"/>
<path d="M92 330 H388" stroke="#1a1a20" stroke-width="26" stroke-dasharray="30 30" opacity="0.7"/>
<path d="M110 400 V432 H178 L198 452 H282 L302 432 H370 V400 Z" fill="#8b919c"/></g>
<rect x="30" y="80" width="420" height="90" rx="14" fill="url(#metal)" stroke="#fff" stroke-opacity="0.35" stroke-width="4"/>
<text x="240" y="144" font-size="54" font-weight="700" text-anchor="middle">STAMP</text>
{shadow(745, 900, 250, 22)}
<rect x="520" y="80" width="450" height="90" rx="14" fill="url(#metal)" stroke="#fff" stroke-opacity="0.35" stroke-width="4"/>
<text x="745" y="144" font-size="54" font-weight="700" text-anchor="middle" fill="{RED}" style="fill:{RED}">PAINT</text>
<rect x="520" y="170" width="450" height="730" fill="#fff" opacity="0.05"/>
<line x1="745" y1="740" x2="745" y2="900" stroke="#8b919c" stroke-width="16"/>
{place(745, 670, 1.75, loose_door("url(#steel)"))}
<clipPath id="pc"><rect x="540" y="520" width="0" height="300"><animate attributeName="width" values="0;420" begin="0.7s" dur="1.6s" fill="freeze"/></rect></clipPath>
<g clip-path="url(#pc)">{place(745, 670, 1.75, loose_door("url(#redwrap)"))}</g>
<g><animateTransform attributeName="transform" type="translate" values="-150 0;150 0" begin="0.7s" dur="1.6s" fill="freeze"/>
<g transform="translate(745 170)"><rect x="-50" y="0" width="100" height="40" rx="8" fill="#3a3e46"/><rect x="-22" y="40" width="44" height="170" rx="18" fill="url(#yellow)"/>
<g transform="translate(0 225) rotate(180)">{gun}</g></g><g transform="translate(25 10)">{mist}</g></g>
""")

# 6. Slate molds grey plastic with the colour already inside -----------------------------------------------
pellets = "".join(
    f'<circle cx="{150 + (k * 47) % 170}" cy="{205 + (k * 31) % 90}" r="13" fill="{"#aab2bd" if k % 3 else "#7d8692"}" stroke="#4a515b" stroke-width="3"/>' for k in range(26))
falling = "".join(
    f'<circle cx="{215 + k * 16}" cy="300" r="12" fill="#aab2bd" stroke="#4a515b" stroke-width="3"><animate attributeName="cy" from="300" to="455" begin="{k * 0.13:.2f}s" dur="0.5s" repeatCount="indefinite"/></circle>' for k in range(4))
blades = "".join(f'<path d="M{70 + k * 52} 440 L{96 + k * 52} 520" stroke="#e8ecf2" stroke-width="16" stroke-linecap="round"/>' for k in range(-1, 10))
scene("mold", f"""
{spot(700, 480, 420, 420)}
<path d="M110 150 H360 L280 330 V440 H190 V330 Z" fill="#fff" fill-opacity="0.1" stroke="#c8ced6" stroke-width="7" stroke-linejoin="round"/>
<clipPath id="hop"><path d="M110 150 H360 L280 330 V440 H190 V330 Z"/></clipPath><g clip-path="url(#hop)">{pellets}{falling}</g>
<clipPath id="bar"><rect x="40" y="430" width="500" height="100" rx="20"/></clipPath>
<path d="M90 530 H150 L170 900 H70 Z M400 530 H460 L480 900 H380 Z" fill="url(#metal)" stroke="#6b707c" stroke-width="4"/>
<rect x="40" y="890" width="470" height="34" rx="8" fill="#3a3e46"/>
<rect x="30" y="420" width="520" height="120" rx="26" fill="url(#metal)" stroke="#c8ced6" stroke-width="6"/>
<g clip-path="url(#bar)"><rect x="40" y="430" width="500" height="100" fill="#7d8692"/><g><animateTransform attributeName="transform" type="translate" from="0 0" to="52 0" dur="0.45s" repeatCount="indefinite"/>{blades}</g></g>
<path d="M550 450 H590 L610 468 V492 L590 510 H550 Z" fill="#aeb4be"/>
<rect x="608" y="250" width="110" height="460" rx="12" fill="url(#steel)" stroke="#555b66" stroke-width="5"/>
<path d="M718 330 h26 v300 h-26 z" fill="#98a1ac"/>
<g><animateTransform attributeName="transform" type="translate" values="0 0;0 0;130 0" keyTimes="0;0.45;1" dur="1.8s" fill="freeze" calcMode="spline" keySplines="0 0 1 1;0.3 0 0.2 1"/>
<path d="M722 250 H838 V710 H722 V640 H748 V320 H722 Z" fill="url(#steel)" stroke="#555b66" stroke-width="5"/></g>
{shadow(745, 965, 230, 20)}
<g opacity="0">{fade(1.3, 0.2)}<g transform="translate(745 850)"><g><animateTransform attributeName="transform" type="translate" values="40 -330;0 0" begin="1.3s" dur="0.7s" fill="freeze" calcMode="spline" keyTimes="0;1" keySplines="0.5 0 0.3 1"/>
{place(0, 0, 1.55, loose_door("url(#slate)"))}</g></g></g>
<text x="30" y="40" font-size="58" font-weight="700" class="fa">COLOR GOES IN HERE</text>
<g><animateTransform attributeName="transform" type="translate" values="0 -8;0 8;0 -8" dur="0.7s" repeatCount="indefinite"/>
<path d="M235 72 V130 M205 104 L235 134 L265 104" fill="none" class="sa" stroke-width="13" stroke-linecap="round" stroke-linejoin="round"/></g>
""")

# 7. No paint to chip: a key dragged over painted steel and over Slate's solid plastic ----------------------------
key = """<g transform="rotate(-52)"><circle cx="150" cy="0" r="66" fill="url(#yellow)" stroke="#7a5418" stroke-width="5"/><circle cx="172" cy="0" r="20" fill="#0b0a08"/>
<path d="M0 0 L16 -18 H92 V18 H70 V32 H54 V18 H40 V28 H26 V18 H14 Z" fill="url(#steel)" stroke="#555b66" stroke-width="4"/></g>"""


def slab(x: float, body: str, clip: str) -> str:
    return f'<clipPath id="{clip}"><rect x="{x}" y="430" width="460" height="390" rx="22"/></clipPath><g clip-path="url(#{clip})">{body}</g>'


def drag(x: float) -> str:
    return (f'<g transform="translate({x + 50} 440)"><g><animateTransform attributeName="transform" type="translate" values="0 0;230 0;230 0;0 0" '
            f'keyTimes="0;0.55;0.8;1" dur="2.2s" repeatCount="indefinite"/>{key}</g></g>')


chips = "".join(f'<rect width="26" height="16" rx="3" fill="{RED}" opacity="0"><animateMotion path="M{150 + k * 70} 430 q{-30 + k * 12} -130 {-60 + k * 25} 40" begin="{0.25 + k * 0.25:.2f}s" dur="0.7s" repeatCount="indefinite" rotate="auto"/>'
                f'<animate attributeName="opacity" values="1;1;0" begin="{0.25 + k * 0.25:.2f}s" dur="0.7s" repeatCount="indefinite"/></rect>' for k in range(4))
scene("scratch", f"""
{slab(20, f'<rect x="20" y="430" width="460" height="390" fill="url(#steel)"/><rect x="20" y="430" width="460" height="74" fill="{RED}"/><rect x="20" y="504" width="460" height="30" fill="#f1f1f1"/>'
      f'<path d="M70 420 H70 Z" fill="#dfe3e9"><animate attributeName="d" values="M70 420 H72 L72 424 L70 424 Z;M70 420 H320 L294 548 L96 540 Z" dur="1.2s" fill="freeze"/></path>'
      + "".join(f'<path d="M20 {600 + k * 55} h460" stroke="#8b919c" stroke-opacity="0.45" stroke-width="4"/>' for k in range(4)), "sa1")}
{slab(520, '<rect x="520" y="430" width="460" height="390" fill="#98a1ac"/>'
      + "".join(f'<circle cx="{535 + (k * 89) % 440}" cy="{450 + (k * 53) % 360}" r="{3 + k % 3}" fill="{"#c9d0d9" if k % 2 else "#737c88"}"/>' for k in range(70))
      + '<path d="M570 420 Z" fill="#0b0a08"><animate attributeName="d" values="M570 420 H572 L572 424 L570 424 Z;M570 420 H820 L796 446 L600 444 Z" dur="1.2s" fill="freeze"/></path>', "sa2")}
{chips}{drag(20)}{drag(520)}
<text x="250" y="910" font-size="56" font-weight="700" text-anchor="middle">Painted steel</text>
<text x="750" y="910" font-size="56" font-weight="700" text-anchor="middle" class="fa">Slate plastic</text>
""")

# 8. About 800 parts: the panels bolt onto a steel cage -----------------------------------------------------
def burst(inner: str, dx: float, dy: float) -> str:
    return (f'<g transform="translate({dx} {dy})"><animateTransform attributeName="transform" type="translate" values="{dx} {dy};{dx} {dy};0 0;0 0" '
            f'keyTimes="0;0.66;0.88;1" calcMode="spline" keySplines="0 0 1 1;0.3 0 0.2 1;0 0 1 1" dur="4.4s" fill="freeze"/>{inner}</g>')


S = "url(#slate)"
exploded = (shadow(450, 4, 470, 20, 0.8) + skeleton() + cabin() + wheel(172, False) + wheel(735, False)
            + burst(cab_panel(S), 10, -150) + burst(hood_panel(S), 30, -120) + burst(bed_panel(S), -30, 182)
            + burst(door_panel(S), 0, 182) + burst(fender_panel(S), 30, 182) + bumpers())
scene("parts", f"""
{spot(500, 520, 620, 420)}
{place(50, 595, 0.99, exploded)}
<g opacity="0">{fade(0.2)}<text x="250" y="965" font-size="190" text-anchor="middle" class="display fa">800</text>
<text x="250" y="1035" font-size="50" font-weight="700" text-anchor="middle">Slate parts</text></g>
<g opacity="0">{fade(1.9)}<text x="725" y="965" font-size="190" text-anchor="middle" class="display" opacity="0.6">4,000</text>
<text x="725" y="1035" font-size="50" font-weight="700" text-anchor="middle" opacity="0.8">some vehicles</text></g>
""")

# 9. Truck into SUV: roof, back seats --------------------------------------------------------------------
seat = ('<path d="M150 -216 L128 -316 Q126 -330 140 -330 H164 Q176 -330 178 -318 L190 -240 H256 Q270 -240 270 -226 V-206 H152 Z" class="fa" stroke="#2b2f35" stroke-width="4"/>')
scene("suv", f"""
{spot(500, 620, 620, 420)}{floor(820)}
<g transform="translate(30 820) scale(1.04)">{slide(seat, 0, -330, 1.35, 0.6)}{truck(spin=False)}
{slide(topper(), 0, -330, 2.0, 0.55)}</g>
<g stroke-width="12" class="nf sa" stroke-linecap="round" stroke-linejoin="round" opacity="0.9"><path d="M80 330 V400 M56 376 L80 402 L104 376 M330 330 V400 M306 376 L330 402 L354 376">
<animate attributeName="opacity" values="1;0.2;1" dur="0.6s" repeatCount="indefinite"/><animate attributeName="visibility" values="visible;hidden" keyTimes="0;1" begin="2.4s" dur="0.05s" fill="freeze"/></path></g>
<g><text x="500" y="180" font-size="180" text-anchor="middle" class="display fw">TRUCK<set attributeName="visibility" to="hidden" begin="2.6s"/></text></g>
{pop(500, 180, '<text font-size="210" text-anchor="middle" class="display fa">SUV</text>', 2.6)}
""")

# 10. Want it red? A vinyl wrap rolled down over the front ---------------------------------------------------
scene("wrap", f"""
{spot(500, 560, 600, 520)}{floor(960)}
{place(500, 960, 1.42, face())}
<clipPath id="wr"><rect x="0" y="100" width="1000" height="10"><animate attributeName="height" values="10;10;640" keyTimes="0;0.25;1" dur="2.2s" fill="freeze"/></rect></clipPath>
<g clip-path="url(#wr)">{place(500, 960, 1.42, face("url(#redwrap)"))}</g>
<g><animateTransform attributeName="transform" type="translate" values="0 0;0 0;0 630" keyTimes="0;0.25;1" dur="2.2s" fill="freeze"/>
<g opacity="0">{fade(0.05, 0.15)}<animate attributeName="opacity" values="1;0" begin="2.2s" dur="0.3s" fill="freeze"/>
<rect x="20" y="70" width="960" height="70" rx="34" fill="url(#redwrap)" stroke="#fff" stroke-opacity="0.5" stroke-width="4"/>
<ellipse cx="962" cy="105" rx="17" ry="34" fill="#f1f1f1"/><ellipse cx="962" cy="105" rx="7" ry="15" fill="#55555f"/></g></g>
""")

# 11. Production just started: the line in Warsaw, Indiana ---------------------------------------------------
line = "".join(
    f'<g><animateTransform attributeName="transform" type="translate" from="{-760 + k * 620} 0" to="{-140 + k * 620} 0" dur="3.2s" repeatCount="indefinite"/>'
    f'{place(0, 700, 0.6, truck(spin=False))}</g>' for k in range(3))
rollers = "".join(f'<circle cx="{20 + k * 80}" cy="738" r="20" fill="url(#steel)" stroke="#30343b" stroke-width="4"/>' for k in range(13))
grip = '<path d="M-26 0 H26 V-20 H-26 Z" fill="#555b66"/><path d="M-26 -20 V-52 M26 -20 V-52" stroke="#aeb4be" stroke-width="12" stroke-linecap="round"/>'
spark = '<circle cy="-60" r="12" fill="#fff" filter="url(#glow)"><animate attributeName="opacity" values="1;0;1;0.2;1" dur="0.3s" repeatCount="indefinite"/></circle>'
scene("factory", f"""
<rect x="-40" y="60" width="1080" height="700" fill="#fff" opacity="0.045"/>
{"".join(f'<rect x="{20 + k * 330}" y="90" width="290" height="16" rx="8" fill="#fff6d8" filter="url(#glow)"/>' for k in range(3))}
{place(230, 690, 1.0, robot((-8, 22), (50, 112), 1.6, grip + spark))}{place(790, 690, 1.0, robot((8, -22), (-50, -112), 1.9, grip + spark))}
{line}
<rect x="-60" y="704" width="1120" height="68" rx="20" fill="{TRIM}" stroke="#666d78" stroke-width="4"/>{rollers}
<g opacity="0">{fade(1.0)}<text x="500" y="985" font-size="210" text-anchor="middle" class="display fa">$24,950</text></g>
""")
