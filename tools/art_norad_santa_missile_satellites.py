"""Illustrations for the 'norad-santa-missile-satellites' video.
Run:  python tools/art_norad_santa_missile_satellites.py

Objects (missile-warning satellite, sleigh team, Rudolph's head, missile, radar dome, fighter jet) are drawn
once in their own coordinates and placed with place(). Rudolph's head and the missile take a palette, so the
same drawing exists in normal light and as the satellite's infrared picture.
"""
import math
import random

from artlib import appear, badge, bob, fade, label, pop, save, shadow, waves

SLUG = "norad-santa-missile-satellites"
RED = "#ff2f2f"

EXTRA_DEFS = """<defs>
<linearGradient id="night" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#120c08"/><stop offset="0.35" stop-color="#101a38"/><stop offset="1" stop-color="#2b3f74"/></linearGradient>
<linearGradient id="space" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#120c08"/><stop offset="0.5" stop-color="#0b1024"/><stop offset="1" stop-color="#070a18"/></linearGradient>
<linearGradient id="dusk" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#120c08"/><stop offset="0.5" stop-color="#3a2030"/><stop offset="1" stop-color="#b3573a"/></linearGradient>
<linearGradient id="thermal" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#0c0524"/><stop offset="1" stop-color="#32106a"/></linearGradient>
<radialGradient id="ocean" cx="0.35" cy="0.3" r="0.85"><stop offset="0" stop-color="#5fb8ff"/><stop offset="0.6" stop-color="#1f5fb8"/><stop offset="1" stop-color="#0a2350"/></radialGradient>
<radialGradient id="nose" cx="0.35" cy="0.3" r="0.8"><stop offset="0" stop-color="#ffb3a0"/><stop offset="0.4" stop-color="#ff3b2f"/><stop offset="1" stop-color="#b30d12"/></radialGradient>
<radialGradient id="heat"><stop offset="0" stop-color="#fff"/><stop offset="0.3" stop-color="#ffe45a"/><stop offset="0.6" stop-color="#ff6a1f"/><stop offset="0.82" stop-color="#c4187c" stop-opacity="0.7"/><stop offset="1" stop-color="#5a1aa0" stop-opacity="0"/></radialGradient>
<radialGradient id="redglow"><stop offset="0" stop-color="#ff5a3a" stop-opacity="0.95"/><stop offset="1" stop-color="#ff2f2f" stop-opacity="0"/></radialGradient>
<linearGradient id="fur" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#b9824f"/><stop offset="1" stop-color="#7b4d28"/></linearGradient>
<linearGradient id="fur2" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#8a5c34"/><stop offset="1" stop-color="#523118"/></linearGradient>
<linearGradient id="sleighred" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ff5148"/><stop offset="1" stop-color="#9c1219"/></linearGradient>
<linearGradient id="gold" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#ffe9a0"/><stop offset="0.5" stop-color="#e0a93a"/><stop offset="1" stop-color="#8a5c14"/></linearGradient>
<linearGradient id="panel" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#4b7bd8"/><stop offset="1" stop-color="#14265c"/></linearGradient>
<linearGradient id="tube" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#8f93a3"/><stop offset="0.4" stop-color="#f4f5fa"/><stop offset="1" stop-color="#6c7080"/></linearGradient>
<linearGradient id="flame" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fffbe0"/><stop offset="0.35" stop-color="#ffd23a"/><stop offset="0.75" stop-color="#ff6a1f"/><stop offset="1" stop-color="#ff3b1f" stop-opacity="0"/></linearGradient>
<linearGradient id="irflame" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fff"/><stop offset="0.6" stop-color="#ffe45a"/><stop offset="1" stop-color="#ff6a1f"/></linearGradient>
<linearGradient id="beam" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#ff8a3d" stop-opacity="0.7"/><stop offset="1" stop-color="#ff8a3d" stop-opacity="0.18"/></linearGradient>
<linearGradient id="snow" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#f4f9ff"/><stop offset="1" stop-color="#8fa9d6"/></linearGradient>
<radialGradient id="dome" cx="0.35" cy="0.3" r="0.8"><stop offset="0" stop-color="#fff"/><stop offset="0.65" stop-color="#d3dbea"/><stop offset="1" stop-color="#8391b0"/></radialGradient>
<linearGradient id="jet" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#b9c3d2"/><stop offset="1" stop-color="#5c6779"/></linearGradient>
<radialGradient id="lens" cx="0.4" cy="0.35" r="0.75"><stop offset="0" stop-color="#5a2a6e"/><stop offset="0.5" stop-color="#1c0f33"/><stop offset="1" stop-color="#05030a"/></radialGradient>
</defs>"""


def scene(name: str, body: str) -> None:
    save(SLUG, name, EXTRA_DEFS + body)


def place(x: float, y: float, s: float, inner: str, rot: float = 0) -> str:
    return f'<g transform="translate({x} {y}) rotate({rot}) scale({s})">{inner}</g>'


def sky(fill: str = "night", stars: int = 60, seed: int = 3, y1: int = 800) -> str:
    """Full-bleed backdrop: the drawing fills the whole phone screen, not just the 1000x1000 square."""
    rnd = random.Random(seed)
    dots = "".join(
        f'<circle cx="{rnd.randint(-40, 1040)}" cy="{rnd.randint(-500, y1)}" r="{rnd.choice((1.5, 2, 3))}" fill="#fff" opacity="0.6">'
        f'<animate attributeName="opacity" values="0.2;0.9;0.2" dur="{rnd.uniform(1.5, 3.5):.1f}s" repeatCount="indefinite"/></circle>'
        for _ in range(stars))
    return f'<rect x="-120" y="-600" width="1240" height="2100" fill="url(#{fill})"/>{dots}'


# ---------------------------------------------------------------------------------------------
def satellite(aim: float = 0) -> str:
    """Missile-warning satellite; (0,0) = body centre. x -300..300, y -100..190. `aim` turns the telescope
    (0 = straight down, negative = towards the right)."""
    def wing(sx: int) -> str:
        cells = "".join(f'<line x1="{100 + k * 48}" y1="-52" x2="{100 + k * 48}" y2="52" stroke="#a9c4ff" stroke-width="3" opacity="0.7"/>' for k in range(1, 4))
        return (f'<g transform="scale({sx} 1)"><rect x="60" y="-7" width="44" height="14" fill="#aab0c0"/>'
                f'<rect x="100" y="-54" width="196" height="108" rx="6" fill="url(#panel)" stroke="#dfe6f7" stroke-width="5"/>'
                f'{cells}<line x1="100" y1="0" x2="296" y2="0" stroke="#a9c4ff" stroke-width="3" opacity="0.7"/></g>')
    return f"""{wing(-1)}{wing(1)}
<line x1="-20" y1="-60" x2="-20" y2="-96" stroke="#cfd3df" stroke-width="7"/><path d="M-62 -118 Q-20 -76 22 -118 z" fill="url(#steel)"/>
<rect x="-66" y="-66" width="132" height="126" rx="12" fill="url(#gold)" stroke="#6d480e" stroke-width="4"/>
<path d="M-66 -24 L66 -36 M-66 20 L66 8 M-20 -66 L-8 60" stroke="#fff3c4" stroke-width="3" opacity="0.45"/>
<circle cx="44" cy="-46" r="8" fill="{RED}"><animate attributeName="opacity" values="1;0.15;1" dur="1s" repeatCount="indefinite"/></circle>
<g transform="translate(0 30) rotate({aim})">
  <circle r="46" fill="#3b3f4d"/>
  <rect x="-40" y="-10" width="80" height="116" rx="8" fill="url(#tube)" stroke="#555a6b" stroke-width="3"/>
  <rect x="-40" y="30" width="80" height="14" class="fa"/>
  <path d="M-40 100 L-56 150 L56 150 L40 100 z" fill="url(#tube)" stroke="#555a6b" stroke-width="3"/>
  <ellipse cx="0" cy="150" rx="56" ry="17" fill="#12060a" stroke="#d9dce6" stroke-width="5"/>
  <ellipse cx="0" cy="150" rx="34" ry="10" class="fa" filter="url(#glow)"><animate attributeName="opacity" values="1;0.5;1" dur="1.1s" repeatCount="indefinite"/></ellipse>
</g>"""


def nose_glow(r: float) -> str:
    return (f'<circle r="{r * 4}" fill="url(#redglow)"><animate attributeName="opacity" values="1;0.55;1" dur="1s" repeatCount="indefinite"/></circle>'
            f'<circle r="{r}" fill="url(#nose)"/><circle cx="{-r * .3}" cy="{-r * .35}" r="{r * .25}" fill="#fff" opacity="0.9"/>')


def reindeer(rudolph: bool = False, back: bool = False, phase: float = 0) -> str:
    """Galloping reindeer facing right, (0,0) = body centre. x -110..165, y -215..125. Nose at (152,-84)."""
    fur = "fur2" if back else "fur"
    dark = "#3d230f" if back else "#54321a"

    def leg(x: float, a: float, b: float) -> str:
        return (f'<g transform="translate({x} 22)"><g><animateTransform attributeName="transform" type="rotate" values="{a};{b};{a}" '
                f'begin="-{phase}s" dur="0.7s" repeatCount="indefinite"/><path d="M0 0 L4 48 L-8 90" fill="none" stroke="{dark}" stroke-width="17" '
                f'stroke-linecap="round" stroke-linejoin="round"/><path d="M-8 82 L-10 98" stroke="#1d1008" stroke-width="19" stroke-linecap="round"/></g></g>')
    antler = ('<path d="M0 0 C-14 -28 -34 -40 -30 -78 M-17 -34 L-48 -42 M-29 -56 L-56 -74 M-24 -46 L4 -66" fill="none" '
              'stroke="#e9d3a6" stroke-width="10" stroke-linecap="round" stroke-linejoin="round"/>')
    nose = nose_glow(17) if rudolph else '<ellipse rx="11" ry="10" fill="#1d1008"/>'
    return f"""{leg(-52, 45, -25)}{leg(54, -50, 20)}
<path d="M-74 -14 q-26 -12 -30 -34 q24 2 38 16 z" fill="#f2e6d2"/>
<path d="M-80 0 C-80 -40 -40 -44 0 -40 C30 -40 48 -56 66 -106 L112 -92 C104 -50 96 -10 74 18 C40 44 -30 40 -56 34 C-74 28 -80 16 -80 0 z" fill="url(#{fur})"/>
{leg(-46, -30, 40)}{leg(60, 25, -45)}
<g transform="translate(88 -128)"><g transform="translate(16 2)" opacity="0.7">{antler}</g>{antler}</g>
<path d="M72 -118 l-34 -10 q8 24 32 28 z" fill="url(#{fur})"/>
<path d="M66 -112 C72 -142 108 -140 122 -118 C138 -108 154 -102 154 -86 C152 -68 128 -68 112 -74 C88 -76 66 -88 66 -112 z" fill="url(#{fur})"/>
<circle cx="107" cy="-113" r="7" fill="#1a0d06"/><circle cx="109" cy="-115" r="2.5" fill="#fff"/>
<path d="M58 -74 Q86 -58 108 -72" fill="none" stroke="{RED}" stroke-width="13"/><circle cx="84" cy="-54" r="10" fill="url(#gold)"/>
<path d="M-8 -41 Q-2 0 -10 38" fill="none" stroke="{RED}" stroke-width="12"/>
<g transform="translate(152 -86)">{nose}</g>"""


def sleigh() -> str:
    """Santa in his sleigh facing right; (0,0) = centre. x -190..190, y -210..125."""
    return f"""
<path d="M-60 -40 C-150 -60 -190 -120 -150 -170 C-110 -205 -50 -180 -44 -110 z" fill="#9b6a3a"/><path d="M-132 -168 q30 -14 60 4" stroke="#5a3a1a" stroke-width="10" fill="none"/>
<rect x="-128" y="-206" width="46" height="46" rx="5" fill="#3ddc84" transform="rotate(-12 -105 -183)"/><path d="M-110 -208 l10 44" stroke="#fff" stroke-width="8"/>
<path d="M-28 -30 C-36 -110 0 -132 26 -130 C64 -128 84 -92 80 -30 z" fill="url(#sleighred)"/>
<rect x="-28" y="-52" width="108" height="16" fill="#1d1008"/><rect x="26" y="-56" width="26" height="24" rx="4" fill="url(#gold)"/>
<path d="M36 -104 L104 -80" stroke="#d2222a" stroke-width="30" stroke-linecap="round"/><circle cx="116" cy="-76" r="16" fill="#1d1008"/><circle cx="98" cy="-82" r="16" fill="#fff"/>
<circle cx="36" cy="-154" r="33" fill="#f0b48e"/>
<path d="M4 -150 C2 -96 40 -82 62 -104 C78 -120 74 -140 68 -146 C54 -132 28 -136 18 -158 z" fill="#fff"/>
<circle cx="70" cy="-156" r="9" fill="#e58f74"/><circle cx="50" cy="-164" r="5" fill="#1a0d06"/>
<path d="M2 -172 C6 -216 40 -222 58 -206 C30 -214 -12 -196 -30 -160 z" fill="#d2222a"/><circle cx="-32" cy="-156" r="14" fill="#fff"/>
<rect x="-2" y="-186" width="70" height="19" rx="9" fill="#fff" transform="rotate(4 33 -176)"/>
<path d="M-176 -76 C-150 -76 -138 -40 -100 -40 L96 -40 C134 -40 128 -86 162 -92 C188 -92 182 -62 168 -58 C156 20 124 62 60 62 L-96 62 C-160 62 -178 -10 -176 -76 z" fill="url(#sleighred)" stroke="#ffd98a" stroke-width="7"/>
<path d="M-130 -4 Q-40 34 110 -8" fill="none" stroke="#ffd98a" stroke-width="6"/>
<path d="M-80 62 v34 M60 62 v34" stroke="#c98f2c" stroke-width="12"/><path d="M-172 98 H120 C178 98 194 54 170 40" fill="none" stroke="url(#steel)" stroke-width="14" stroke-linecap="round"/>"""


def team() -> str:
    """Santa, two pairs of reindeer, Rudolph in front. (0,0) = middle; x -500..500. Rudolph's nose at (482,-66)."""
    reins = '<path d="M-220 -62 Q-60 -70 -20 -34 Q150 -60 330 -28" fill="none" stroke="#ffd98a" stroke-width="6"/>'
    return (place(-60, -14, .82, reindeer(back=True, phase=.2)) + place(150, -14, .82, reindeer(back=True, phase=.45))
            + place(-335, 0, .95, sleigh()) + reins
            + place(-90, 14, .85, reindeer(phase=.05)) + place(130, 14, .85, reindeer(phase=.3))
            + place(346, 10, .9, reindeer(rudolph=True, phase=.15)))


def head(ir: bool = False) -> str:
    """Rudolph's head from the front; (0,0) = nose. x -300..300, y -520..150."""
    if ir:
        a, f, m, e, inn = "#4a1d8f", "#8a1d8f", "#c4306e", "#2a0d5a", "#e0503f"
        eye = lambda x: f'<ellipse cx="{x}" cy="-150" rx="24" ry="30" fill="#ffb03a"/>'
        nose = ('<circle r="190" fill="url(#heat)"><animate attributeName="r" values="180;215;180" dur="0.9s" repeatCount="indefinite"/></circle>'
                '<circle r="66" fill="#fff"/>')
    else:
        a, f, m, e, inn = "#e9d3a6", "url(#fur)", "#d9ae7e", "url(#fur2)", "#d99a86"
        eye = lambda x: (f'<ellipse cx="{x}" cy="-150" rx="31" ry="38" fill="#fff"/><circle cx="{x * .93}" cy="-140" r="22" fill="#1a0d06"/>'
                         f'<circle cx="{x * .93 - 7}" cy="-150" r="8" fill="#fff"/>')
        nose = nose_glow(66)
    side = lambda s: (f'<g transform="scale({s} 1)"><path d="M52 -262 C70 -340 170 -350 176 -470 M112 -346 C120 -400 90 -430 92 -468 M158 -392 C200 -396 232 -420 244 -456" '
                      f'fill="none" stroke="{a}" stroke-width="30" stroke-linecap="round" stroke-linejoin="round"/>'
                      f'<path d="M108 -226 C170 -290 250 -280 276 -240 C240 -190 170 -170 118 -178 z" fill="{e}"/>'
                      f'<path d="M132 -218 C176 -254 220 -254 244 -238 C214 -206 176 -198 132 -200 z" fill="{inn}"/></g>')
    mouth = "" if ir else '<path d="M-62 82 Q0 124 62 82" fill="none" stroke="#54321a" stroke-width="10" stroke-linecap="round"/>'
    return f"""{side(1)}{side(-1)}
<path d="M0 -290 C96 -290 146 -226 138 -140 C134 -90 126 -60 128 -10 C130 84 70 130 0 130 C-70 130 -130 84 -128 -10 C-126 -60 -134 -90 -138 -140 C-146 -226 -96 -290 0 -290 z" fill="{f}"/>
<ellipse cx="0" cy="26" rx="118" ry="98" fill="{m}"/>
{eye(-66)}{eye(66)}{mouth}{nose}"""


def missile(ir: bool = False) -> str:
    """Missile climbing; (0,0) = nozzle. y -430..0, flame to +430."""
    if ir:
        body, fin, tip = "#4a1d8f", "#6a1d9f", "#3a1480"
        glow = '<ellipse cx="0" cy="170" rx="270" ry="330" fill="url(#heat)"/>'
        fl = "irflame"
    else:
        body, fin, tip = "url(#tube)", "#5d6273", "#c93a2e"
        glow = '<ellipse cx="0" cy="150" rx="180" ry="260" fill="#ff8a3d" opacity="0.5" filter="url(#soft)"/>'
        fl = "flame"
    f1 = "M-44 0 C-110 120 -70 260 0 430 C70 260 110 120 44 0 z"
    f2 = "M-44 0 C-130 140 -50 250 14 390 C50 260 130 140 44 0 z"
    return f"""{glow}
<path d="{f1}" fill="url(#{fl})"><animate attributeName="d" values="{f1};{f2};{f1}" dur="0.28s" repeatCount="indefinite"/></path>
<path d="M-24 0 C-50 80 -20 150 0 220 C20 150 50 80 24 0 z" fill="#fff" opacity="0.9"/>
<path d="M-56 -120 L-112 -6 L-50 -24 z M56 -120 L112 -6 L50 -24 z" fill="{fin}"/>
<path d="M-56 -10 V-290 C-56 -360 -24 -410 0 -440 C24 -410 56 -360 56 -290 V-10 z" fill="{body}"/>
<path d="M-54 -306 C-50 -364 -22 -412 0 -440 C22 -412 50 -364 54 -306 z" fill="{tip}"/>
<rect x="-56" y="-200" width="112" height="16" fill="{fin}"/><path d="M-40 0 L-52 18 H52 L40 0 z" fill="#2a2d38"/>"""


LAND = ("M-40 -60 q30 -20 50 0 q10 25 -10 40 q-25 10 -30 35 q-20 -10 -25 -35 q-5 -25 15 -40 z "
        "M30 10 q25 -5 40 15 q5 30 -20 45 q-25 0 -30 -25 z M-90 20 q15 -10 25 5 q-5 20 -25 15 z M40 -70 q30 -6 36 16 q-14 20 -34 8 z")


def earth(r: float, uid: str, dur: float = 14) -> str:
    return f"""<circle r="{r * 1.08:.0f}" fill="#5fb8ff" opacity="0.35" filter="url(#soft)"/>
<clipPath id="e{uid}"><circle r="{r}"/></clipPath><circle r="{r}" fill="url(#ocean)"/>
<g clip-path="url(#e{uid})"><g transform="scale({r / 100})"><g><animateTransform attributeName="transform" type="translate" values="-40 0;40 0" dur="{dur}s" repeatCount="indefinite"/>
<path d="{LAND}" fill="#3fae6a"/><path d="{LAND}" fill="#3fae6a" transform="translate(-190 6)"/><path d="{LAND}" fill="#3fae6a" transform="translate(190 -6)"/></g>
<path d="M-70 -34 q40 -12 80 0 M-30 56 q40 -10 90 2 M-86 6 q24 -8 50 0" stroke="#fff" stroke-width="7" fill="none" opacity="0.5" stroke-linecap="round"/></g></g>
<circle r="{r}" fill="none" stroke="#bfe6ff" stroke-width="5" opacity="0.6"/>"""


def horizon(y: float = 900) -> str:
    """Curved night Earth along the bottom with city lights."""
    rnd = random.Random(9)
    lights = "".join(f'<circle cx="{x}" cy="{y + 50 + (x - 500) ** 2 / 5200 + rnd.randint(0, 260):.0f}" r="{rnd.choice((3, 4, 6))}" fill="#ffd98a" opacity="{rnd.uniform(.4, .95):.2f}"/>'
                     for x in (rnd.randint(-40, 1040) for _ in range(70)))
    return (f'<circle cx="500" cy="{y + 2600}" r="2612" fill="#6fc3ff" opacity="0.55" filter="url(#soft)"/>'
            f'<circle cx="500" cy="{y + 2600}" r="2600" fill="#0d2148"/>'
            f'<path d="M80 {y + 90} q120 -50 260 -20 q60 70 -40 130 q-160 30 -220 -110 z M600 {y + 60} q160 -40 330 60 q20 120 -160 130 q-170 -30 -170 -190 z" fill="#1c4a4a"/>'
            f'{lights}<path d="M-60 {y + 62} Q500 {y - 62} 1060 {y + 62}" fill="none" stroke="#a9dcff" stroke-width="6" opacity="0.8"/>')


def reticle(r: float = 80, cls: str = "sa") -> str:
    k = r * .45
    corners = "".join(f'<path d="M{-r} {-r + k} V{-r} H{-r + k}" transform="rotate({a})" class="nf {cls}" stroke-width="9" stroke-linecap="round"/>' for a in (0, 90, 180, 270))
    return f'<g><animateTransform attributeName="transform" type="scale" values="1;1.12;1" dur="1s" repeatCount="indefinite"/>{corners}</g>'


# 1 + last. NORAD tracks Santa with satellites built to spot missiles. ----------------------------------
scene("hook", f"""{sky("night")}
{horizon(900)}
<polygon points="395,478 870,590 870,730" fill="url(#beam)"><animate attributeName="opacity" values="1;0.55;1" dur="1s" repeatCount="indefinite"/></polygon>
{place(285, 392, .8, satellite(-62), -6)}
{bob(place(484, 748, .88, team(), -5) + '<g transform="translate(901 653)">' + reticle(76) + '</g>', 10, 2.4)}
<text x="500" y="92" font-size="122" text-anchor="middle" class="display fw">NORAD TRACKS SANTA</text>
<text x="500" y="205" font-size="104" text-anchor="middle" class="display fa">WITH MISSILE SATELLITES</text>
""")

# 2. So how does a missile detector find a sleigh? The sensor's eye, with the sleigh mirrored in it. ------
blades = "".join(f'<path d="M0 -330 L70 -300 L40 -250 L-20 -262 z" fill="#2c2f3b" transform="rotate({a})"/>' for a in range(0, 360, 30))
scene("question", f"""{sky("space", 40, 5)}
<circle cx="500" cy="520" r="470" fill="url(#tube)" stroke="#40434f" stroke-width="8"/>
<circle cx="500" cy="520" r="425" fill="#1b1d26"/><circle cx="500" cy="520" r="425" class="nf sa" stroke-width="12"/>
<g transform="translate(500 520)"><g><animateTransform attributeName="transform" type="rotate" from="0" to="60" dur="8s" repeatCount="indefinite"/>{blades}</g></g>
<clipPath id="lensc"><circle cx="500" cy="520" r="325"/></clipPath>
<circle cx="500" cy="520" r="325" fill="url(#lens)" stroke="#6c7080" stroke-width="8"/>
<g clip-path="url(#lensc)"><circle cx="500" cy="960" r="330" fill="#1f5fb8" opacity="0.55"/>
  <g><animateTransform attributeName="transform" type="translate" values="-230 50;150 -40" dur="4s" fill="freeze"/>{place(500, 560, .46, team(), -8)}</g>
  <circle cx="500" cy="520" r="230" class="nf sa" stroke-width="3" opacity="0.5"/>
  <path d="M500 200 V330 M500 710 V840 M180 520 H310 M690 520 H820" class="sa" stroke-width="5" opacity="0.8"/></g>
<path d="M255 390 A280 280 0 0 1 420 252" fill="none" stroke="#fff" stroke-width="26" stroke-linecap="round" opacity="0.35"/>
<circle cx="690" cy="705" r="20" fill="#fff" opacity="0.2"/>
""")

# 3. It follows the heat of Rudolph's nose. ---------------------------------------------------------------
scene("rudolph", f"""{sky("night", 50, 8)}
<circle cx="500" cy="640" r="560" fill="url(#redglow)" opacity="0.45"/>
{bob(place(500, 640, 1.22, head()), 12, 2.6)}
{waves(500, 640, "sa", 4, 90, 520, 1.8, 12)}
""")

# 4. A missile launch is one giant flame, glowing in infrared: normal light wiped into infrared. ------------
def launch(ir: bool) -> str:
    puff = "#c4306e" if ir else "#c9b7ae"
    clouds = "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{puff}"><animate attributeName="r" values="{r};{r + 24};{r}" dur="1.3s" begin="-{i * .2:.1f}s" repeatCount="indefinite"/></circle>'
                     for i, (x, y, r) in enumerate([(120, 1010, 100), (270, 980, 120), (420, 1000, 130), (580, 1000, 130), (730, 980, 120), (880, 1010, 100)]))
    ground = "#25093f" if ir else "#2c1a1c"
    lift = '<animateTransform attributeName="transform" type="translate" values="0 60;0 -70" dur="5s" fill="freeze"/>'
    return (sky("thermal" if ir else "dusk", 0) + f'<rect x="-120" y="990" width="1240" height="600" fill="{ground}"/>'
            f'<g>{lift}{place(500, 500, 1.05, missile(ir))}</g>{clouds}')


scene("launch", f"""{launch(False)}
<clipPath id="wipe"><rect x="-120" y="-600" width="0" height="2100"><animate attributeName="width" from="0" to="1240" begin="1.1s" dur="1.1s" fill="freeze"/></rect></clipPath>
<g clip-path="url(#wipe)">{launch(True)}</g>
<rect x="-120" y="-600" width="12" height="2100" fill="#fff" opacity="0"><animate attributeName="x" from="-120" to="1120" begin="1.1s" dur="1.1s" fill="freeze"/><set attributeName="opacity" to="0.9" begin="1.1s"/></rect>
{badge(215, 160, "INFRARED", 2.1)}
""")

# 5. From twenty-two thousand miles up, they scan the whole Earth every ten seconds. ------------------------
scene("scan", f"""{sky("space", 70, 11, 1300)}
{place(400, 730, 1, earth(280, "g"))}
<clipPath id="gl"><circle cx="400" cy="730" r="280"/></clipPath>
<g clip-path="url(#gl)"><rect x="100" y="380" width="640" height="60" class="fa" opacity="0.55"><animate attributeName="y" values="420;980;420" dur="2.6s" repeatCount="indefinite"/></rect></g>
<polygon points="358,262 442,262 580,455 220,455" class="fa" opacity="0.35"><animate attributeName="points" values="358,262 442,262 580,455 220,455;358,262 442,262 620,980 180,980;358,262 442,262 580,455 220,455" dur="2.6s" repeatCount="indefinite"/></polygon>
{bob(place(400, 130, .9, satellite(0)), 8, 3)}
<path d="M845 110 V430 M815 110 H875 M815 430 H875" class="nf sw" stroke-width="8" stroke-linecap="round"/>
<text x="845" y="545" font-size="112" text-anchor="middle" class="display fw">22,000</text><text x="845" y="622" font-size="78" text-anchor="middle" class="display fw">MILES</text>
<g transform="translate(845 830)"><circle r="116" fill="#0b1024" stroke="#fff" stroke-opacity="0.25" stroke-width="18"/>
<circle r="116" class="nf sa" stroke-width="18" pathLength="1" stroke-dasharray="1" stroke-dashoffset="1" transform="rotate(-90)"><animate attributeName="stroke-dashoffset" from="1" to="0" dur="3.6s" fill="freeze"/></circle>
<text y="20" font-size="104" text-anchor="middle" class="display fa">10</text><text y="66" font-size="44" text-anchor="middle" class="display fa">SECONDS</text></g>
""")

# 6. In 2020 they caught a dozen missiles fired at American troops. -----------------------------------------
def streak(i: int) -> str:
    """One launch: a hot flash on the ground, then a missile climbing over on a curved trail."""
    x = [30, 195, 360, 105, 285, 440, 60, 235, 400, 140, 325, 15][i]
    y = [520, 505, 530, 580, 590, 600, 650, 660, 655, 545, 555, 600][i]
    b = .1 + i * .12
    p = f"M{x} {y} Q{x + 190} {150 + (i * 53) % 210} {700 + (i * 67) % 260} {560 + (i * 31) % 90}"
    return (f'<path d="{p}" class="nf sa" stroke-width="7" pathLength="1" stroke-dasharray="1" stroke-dashoffset="1" stroke-linecap="round" opacity="0.7">'
            f'<animate attributeName="stroke-dashoffset" from="1" to="0.4" begin="{b:.2f}s" dur="3.4s" fill="freeze"/></path>'
            f'<g transform="translate({x} {y})" opacity="0">{fade(b, .15)}<circle r="34" fill="url(#heat)"><animate attributeName="r" values="28;40;28" dur="0.6s" repeatCount="indefinite"/></circle></g>'
            f'<g opacity="0"><set attributeName="opacity" to="1" begin="{b:.2f}s"/><animateMotion path="{p}" keyPoints="0;0.6" keyTimes="0;1" calcMode="linear" rotate="auto" begin="{b:.2f}s" dur="3.4s" fill="freeze"/>'
            f'<circle cx="-14" r="20" fill="url(#heat)"/><path d="M-10 -8 H22 L42 0 L22 8 H-10 L-20 18 V-18 z" fill="#f4f5fa"/></g>')


def tent(x: float, y: float, s: float) -> str:
    return place(x, y, s, f'{shadow(0, 4, 110, 12)}<path d="M-110 0 L-80 -90 Q0 -130 80 -90 L110 0 z" fill="#b59a68"/><path d="M-26 0 L0 -84 L26 0 z" fill="#4a3a22"/>'
                 '<path d="M-80 -90 Q0 -130 80 -90" fill="none" stroke="#e0c890" stroke-width="7"/>')


def soldier(x: float, y: float, s: float) -> str:
    return place(x, y, s, f'{shadow(0, 2, 60, 9)}<path d="M-16 0 V-80 M16 0 V-80" stroke="#5a5136" stroke-width="24" stroke-linecap="round"/>'
                 '<rect x="-36" y="-182" width="72" height="112" rx="22" fill="#7d7148"/><path d="M-34 -160 L-54 -90 M34 -160 L70 -196" stroke="#7d7148" stroke-width="20" stroke-linecap="round"/>'
                 '<circle cx="0" cy="-208" r="28" fill="#d29b74"/><path d="M-36 -210 C-36 -258 36 -258 36 -210 z" fill="#5a5136"/>')


scene("attack", f"""{sky("dusk", 30, 4, 200)}
<path d="M-120 480 Q200 420 460 500 T1120 480 V1500 H-120 z" fill="#5a3226"/><path d="M-120 700 Q300 620 620 700 T1120 690 V1500 H-120 z" fill="#8a5a38"/>
{''.join(streak(i) for i in range(12))}
{tent(640, 800, 1.1)}{tent(900, 790, 1.0)}
{soldier(560, 935, 1.05)}{soldier(720, 960, 1.15)}{soldier(880, 940, 1.05)}
{bob(place(240, 95, .68, satellite(-15), 6), 8, 3)}
{badge(230, 890, "JAN 2020", .2)}
{pop(800, 150, f'<g><animate attributeName="opacity" values="1;0.45;1" dur="0.6s" repeatCount="indefinite"/><path d="M0 -92 L104 84 H-104 z" fill="{RED}" stroke="#fff" stroke-width="9" stroke-linejoin="round"/><rect x="-9" y="-38" width="18" height="66" rx="8" fill="#fff"/><circle cy="54" r="12" fill="#fff"/></g>', 1.6)}
""")

# 7. NORAD says Rudolph's nose glows the same way. ----------------------------------------------------------
def ir_view(x: float, w: float, uid: str, inner: str, name: str) -> str:
    grid = "".join(f'<line x1="{x}" y1="{y}" x2="{x + w}" y2="{y}" stroke="#fff" stroke-width="2" opacity="0.07"/>' for y in range(130, 860, 24))
    return (f'<rect x="{x - 14}" y="86" width="{w + 28}" height="790" rx="34" fill="url(#metal)" stroke="#fff" stroke-opacity="0.35" stroke-width="4"/>'
            f'<clipPath id="iv{uid}"><rect x="{x}" y="100" width="{w}" height="762" rx="22"/></clipPath>'
            f'<g clip-path="url(#iv{uid})"><rect x="{x}" y="100" width="{w}" height="762" fill="url(#thermal)"/>{inner}{grid}</g>'
            f'<text x="{x + w / 2}" y="968" font-size="92" text-anchor="middle" class="display fw">{name}</text>')


scene("same", f"""{sky("space", 40, 6)}
{ir_view(24, 456, "a", place(252, 500, .8, missile(True)), "MISSILE")}
{ir_view(520, 456, "b", place(748, 570, .78, head(True)), "RUDOLPH")}
<g opacity="0">{fade(.9, .2)}{place(252, 590, 1, reticle(130, "sw"))}{place(748, 570, 1, reticle(130, "sw"))}</g>
""")

# 8. Forty-seven radar stations watch him leave the North Pole. ----------------------------------------------
def radome(uid: str) -> str:
    """Arctic radar station: a white dome on a building. (0,0) = ground centre; y -430..0."""
    tri = "".join(f'<path d="M{-170 + k * 57} -420 L{-113 + k * 57} -120 M{-113 + k * 57} -420 L{-170 + k * 57} -120" stroke="#7c8aa8" stroke-width="4" opacity="0.6"/>' for k in range(-1, 7))
    rows = "".join(f'<path d="M-170 {y} H170" stroke="#7c8aa8" stroke-width="4" opacity="0.6"/>' for y in (-350, -290, -230, -170))
    return f"""{shadow(0, 4, 220, 18, .35)}
<rect x="-190" y="-120" width="380" height="120" rx="8" fill="#a8432e"/><rect x="-200" y="-132" width="400" height="22" rx="8" fill="#f4f9ff"/>
<rect x="-160" y="-84" width="54" height="40" fill="#ffe08a"/><rect x="-80" y="-84" width="54" height="40" fill="#ffe08a"/><rect x="70" y="-90" width="60" height="90" fill="#5a2318"/>
<clipPath id="rd{uid}"><circle cx="0" cy="-262" r="156"/></clipPath><circle cx="0" cy="-262" r="156" fill="url(#dome)"/>
<g clip-path="url(#rd{uid})">{tri}{rows}</g><circle cx="0" cy="-262" r="156" fill="none" stroke="#6d7b99" stroke-width="5"/>
<rect x="-200" y="-132" width="400" height="22" rx="8" fill="#f4f9ff"/>"""


flakes = "".join(f'<circle cx="{(i * 137) % 1080 - 40}" cy="-60" r="{4 + i % 4}" fill="#fff" opacity="0.8"><animateTransform attributeName="transform" type="translate" from="0 0" to="-60 1160" begin="-{i * .37:.2f}s" dur="{4 + i % 3}s" repeatCount="indefinite"/></circle>' for i in range(26))
aurora = ('<path d="M-120 40 Q180 -160 460 20 T1120 -60 L1120 160 Q760 100 460 220 T-120 240 z" fill="#3ddc84" opacity="0.32" filter="url(#soft)">'
          '<animate attributeName="opacity" values="0.2;0.42;0.2" dur="3s" repeatCount="indefinite"/></path>')
scene("radar", f"""{sky("night", 60, 12, 500)}{aurora}
<path d="M-120 700 L120 560 L300 680 L520 540 L760 690 L930 590 L1120 700 V1500 H-120 z" fill="#5f7bb0"/>
<path d="M-120 790 Q240 700 560 780 T1120 760 V1500 H-120 z" fill="url(#snow)"/>
{waves(290, 610, "sa", 4, 170, 760, 2.4, 10)}
{place(860, 790, .42, radome("s"))}
{place(290, 910, 1.12, radome("b"))}
<g><animateTransform attributeName="transform" type="translate" values="-60 40;50 -40" dur="4s" fill="freeze"/>{place(590, 270, .68, team(), -14)}</g>
{badge(640, 1010,"47 RADAR STATIONS", .3)}
{flakes}
""")

# 9. Then fighter jets pull alongside, to check it's really him. -----------------------------------------------
def jet() -> str:
    """Twin-tail fighter from the side, facing right; (0,0) = centre. x -400..400, y -170..90."""
    f1, f2 = "M-330 -22 L-520 -4 L-330 22 z", "M-330 -22 L-600 0 L-330 22 z"
    return f"""<path d="{f1}" fill="#ff8a3d" filter="url(#glow)"><animate attributeName="d" values="{f1};{f2};{f1}" dur="0.2s" repeatCount="indefinite"/></path>
<path d="M-250 -40 L-330 -170 L-250 -170 L-130 -44 z" fill="#4a5466"/>
<path d="M-340 -34 L-200 -48 L60 -52 C90 -100 180 -106 220 -56 C300 -44 360 -18 410 8 C340 30 240 40 100 42 L-200 38 L-340 26 z" fill="url(#jet)" stroke="#3d4656" stroke-width="4"/>
<path d="M72 -52 C100 -92 172 -98 208 -56 z" fill="#ffd98a" opacity="0.55" stroke="#3d4656" stroke-width="4"/>
<circle cx="140" cy="-66" r="19" fill="#eef2f8"/><path d="M140 -76 h20 v12 h-18 z" fill="#1a1d26"/>
<path d="M-220 -30 L-290 -150 L-214 -150 L-90 -34 z" fill="#8d98aa" stroke="#3d4656" stroke-width="4"/><circle cx="-226" cy="-104" r="16" class="fa"/>
<path d="M-40 2 L-210 86 L-110 90 L130 8 z" fill="#77839a" stroke="#3d4656" stroke-width="4"/><path d="M60 14 L10 40 H150 L170 14 z" fill="#2c3340"/>
<path d="M-300 -4 H380" stroke="#fff" stroke-width="4" opacity="0.3"/>"""


speed = "".join(f'<rect x="1100" y="{y}" width="{w}" height="6" rx="3" fill="#fff" opacity="0.35"><animate attributeName="x" from="1100" to="-420" begin="-{i * .23:.2f}s" dur="0.8s" repeatCount="indefinite"/></rect>'
                for i, (y, w) in enumerate([(60, 220), (330, 300), (480, 180), (560, 260), (860, 240), (960, 320), (150, 160)]))
scene("jets", f"""{sky("night", 40, 14)}
<circle cx="880" cy="110" r="88" fill="#fff3d0"/><circle cx="850" cy="90" r="15" fill="#e2d2a4"/><circle cx="908" cy="138" r="21" fill="#e2d2a4"/>
{speed}
<g><animateTransform attributeName="transform" type="translate" values="-700 60;30 0;0 0" keyTimes="0;0.8;1" dur="1.4s" fill="freeze"/>{bob(place(560, 370, .95, jet()), 14, 2)}</g>
{bob(place(500, 750, .92, team()), 16, 2.6)}
<g fill="#dfe9ff" opacity="0.5"><ellipse cx="120" cy="1010" rx="330" ry="70"/><ellipse cx="620" cy="1040" rx="420" ry="90"/><ellipse cx="1000" cy="1000" rx="260" ry="70"/></g>
""")

# 10. So the world's scariest alarm spends Christmas Eve following a reindeer. -----------------------------------
def operator(x: float, s: float, hat: bool) -> str:
    """Operator from behind at a desk."""
    h = ('<path d="M-46 -150 C-40 -214 30 -226 74 -170 C50 -176 44 -160 46 -150 z" fill="#d2222a"/><circle cx="76" cy="-160" r="15" fill="#fff"/><rect x="-54" y="-160" width="108" height="24" rx="12" fill="#fff"/>'
         if hat else '<path d="M-46 -118 C-50 -176 50 -176 46 -118 z" fill="#2a1a12"/>')
    return place(x, 930, s, f'<path d="M-104 80 C-104 -30 -60 -62 0 -62 C60 -62 104 -30 104 80 z" fill="#3c4d74"/><rect x="-18" y="-84" width="36" height="36" fill="#c98d68"/>'
                 f'<circle cx="0" cy="-116" r="46" fill="#5a3a26"/>{h}<path d="M-50 -110 v22" stroke="#111" stroke-width="16" stroke-linecap="round"/>')


scene("payoff", f"""<rect x="-120" y="-600" width="1240" height="2100" fill="#0d1120"/>
<path d="M-120 -600 H1120 V60 H-120 z" fill="#120c08"/>
<g transform="translate(500 30)"><ellipse cy="10" rx="260" ry="110" fill="url(#redglow)"><animate attributeName="opacity" values="0.9;0.2;0.9" dur="0.9s" repeatCount="indefinite"/></ellipse>
<path d="M-60 30 V-20 C-60 -80 60 -80 60 -20 V30 z" fill="{RED}"/><path d="M-36 -20 C-34 -46 -16 -52 -6 -54" stroke="#fff" stroke-width="9" fill="none" stroke-linecap="round" opacity="0.7"/><rect x="-86" y="28" width="172" height="26" rx="8" fill="url(#steel)"/></g>
<rect x="10" y="90" width="980" height="620" rx="26" fill="url(#metal)" stroke="#fff" stroke-opacity="0.35" stroke-width="5"/>
<clipPath id="wall"><rect x="32" y="112" width="936" height="576" rx="14"/></clipPath>
<g clip-path="url(#wall)"><rect x="32" y="112" width="936" height="576" fill="#0b2347"/>
{''.join(f'<path d="M{x} 112 V688" stroke="#5fb8ff" stroke-width="2" opacity="0.2"/>' for x in range(80, 960, 96))}{''.join(f'<path d="M32 {y} H968" stroke="#5fb8ff" stroke-width="2" opacity="0.2"/>' for y in range(170, 680, 86))}
<g fill="#3a7fa8"><path d="M90 200 L220 160 L340 190 L370 230 L300 280 L270 340 L230 350 L190 300 L120 260 z"/><path d="M270 390 L340 400 L370 460 L320 560 L296 640 L270 560 L256 460 z"/><path d="M380 140 L450 134 L440 190 L400 200 z"/>
<path d="M460 240 L520 190 L600 200 L590 270 L520 290 L470 290 z"/><path d="M470 320 L570 310 L630 380 L590 460 L560 570 L520 560 L500 440 L460 390 z"/><path d="M610 200 L740 150 L900 180 L910 240 L850 300 L800 370 L760 340 L720 400 L680 330 L610 290 z"/><path d="M790 480 L880 460 L920 520 L880 580 L800 560 z"/></g>
<path d="M900 540 Q720 180 560 340 T180 420" fill="none" class="sa" stroke-width="8" stroke-dasharray="4 20" stroke-linecap="round"/>
<g><animateTransform attributeName="transform" type="translate" values="-90 34;60 -26" dur="4.5s" fill="freeze"/>{place(500, 420, .62, team(), -6)}
<g transform="translate(796 348)">{reticle(62, "sa2")}</g></g></g>
<path d="M-120 940 H1120 V1500 H-120 z" fill="#1b2238"/>
{operator(180, 1.15, True)}{operator(500, 1.25, False)}{operator(820, 1.15, True)}
<path d="M-120 1010 H1120 V1500 H-120 z" fill="#2b3554"/><path d="M-120 1010 H1120" stroke="#8fa3d6" stroke-width="6"/>
""")
