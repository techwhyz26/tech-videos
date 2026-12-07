"""Illustrations for the 'fortnite-first-person-gun' video. Run:  python tools/art_fortnite_first_person_gun.py

Objects (rifle, first-person screen, monitor, side-view player, eye, wall, camera) are drawn once in
their own coordinates and placed with translate+scale, so every scene reuses the same world.
"""
from artlib import appear, badge, bob, fade, label, pop, save, shadow

SLUG = "fortnite-first-person-gun"
RED = "#ff4d4d"
GREEN = "#3ddc84"
SKIN = "#e8b48c"
GLOVE = "#2b2f45"


def place(x: float, y: float, s: float, inner: str) -> str:
    return f'<g transform="translate({x} {y}) scale({s})">{inner}</g>'


# --- Objects -------------------------------------------------------------------------------------

def rifle(glow: bool = False) -> str:
    """An assault rifle pointing right, origin at the grip. Spans x -200..275, y -88..115."""
    g = ' filter="url(#glow)"' if glow else ""
    return f"""<g{g}>
<path d="M-200 -32 L-112 -40 L-112 26 L-200 46 Q-212 8 -200 -32 z" fill="url(#metal)" stroke="#fff" stroke-opacity="0.25" stroke-width="3"/>
<path d="M-70 22 L-32 22 L-46 104 Q-66 112 -86 100 z" fill="#20202a"/>
<path d="M22 22 L66 22 L82 108 L38 115 z" fill="#2a2a34" stroke="#fff" stroke-opacity="0.2" stroke-width="3"/>
<rect x="-122" y="-48" width="262" height="74" rx="16" fill="url(#metal)" stroke="#fff" stroke-opacity="0.3" stroke-width="3"/>
<rect x="-104" y="-42" width="210" height="12" rx="6" class="fa"/>
<rect x="120" y="-44" width="86" height="52" rx="12" fill="#30303c" stroke="#fff" stroke-opacity="0.2" stroke-width="3"/>
{''.join(f'<rect x="{132 + i * 18}" y="-34" width="8" height="32" rx="4" fill="#000" opacity="0.45"/>' for i in range(4))}
<rect x="200" y="-30" width="75" height="20" rx="7" fill="url(#steel)"/>
<rect x="268" y="-34" width="10" height="28" rx="4" fill="#8f8f9a"/>
<rect x="-46" y="-88" width="134" height="36" rx="15" fill="#23232c" stroke="#fff" stroke-opacity="0.25" stroke-width="3"/>
<circle cx="90" cy="-70" r="15" class="fa2"/><circle cx="85" cy="-75" r="5" fill="#fff" opacity="0.7"/>
<rect x="-14" y="-56" width="14" height="10" fill="#23232c"/><rect x="50" y="-56" width="14" height="10" fill="#23232c"/>
<path d="M-40 22 q8 32 40 30" fill="none" stroke="#55555f" stroke-width="7"/>
<rect x="-110" y="-20" width="230" height="5" rx="2" fill="#fff" opacity="0.12"/>
</g>"""


def fpview(uid: str, w: float, h: float, wall: bool = False, zoom_wall: bool = False, shadow_body: bool = False,
           gun_glow: bool = False) -> str:
    """A first-person game screen, w x h, origin top-left: island, lake, sky, crosshair, arms holding the rifle."""
    sky = (f'<linearGradient id="{uid}sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#5b8cff"/>'
           f'<stop offset="1" stop-color="#bfe3ff"/></linearGradient>')
    world = (f'<rect width="{w}" height="{h}" fill="url(#{uid}sky)"/>'
             f'<circle cx="{w * .82}" cy="{h * .16}" r="{h * .07}" fill="#fff6c8"/>'
             f'<path d="M0 {h * .5} L{w * .18} {h * .3} L{w * .34} {h * .46} L{w * .52} {h * .26} L{w * .74} {h * .48} L{w} {h * .34} V{h * .6} H0 z" fill="#7c86b8"/>'
             f'<rect y="{h * .5}" width="{w}" height="{h * .5}" fill="#58b85a"/>'
             f'<ellipse cx="{w * .4}" cy="{h * .6}" rx="{w * .3}" ry="{h * .06}" fill="#3aa0e8"/>'
             f'<ellipse cx="{w * .4}" cy="{h * .59}" rx="{w * .2}" ry="{h * .02}" fill="#fff" opacity="0.3"/>'
             f'<rect x="{w * .06}" y="{h * .4}" width="{w * .12}" height="{h * .14}" fill="#e8d8b8"/>'
             f'<path d="M{w * .045} {h * .41} l{w * .075} {-h * .09} l{w * .075} {h * .09} z" fill="#c0392b"/>'
             f'<rect x="{w * .105}" y="{h * .46}" width="{w * .03}" height="{h * .08}" fill="#6b4a32"/>'
             f'<rect y="{h * .7}" width="{w}" height="{h * .3}" fill="#4aa64c"/>')
    if shadow_body:
        world += (f'<ellipse cx="{w * .3}" cy="{h * .8}" rx="{w * .06}" ry="{h * .03}" fill="#0d2a10" opacity="0.7"/>'
                  f'<path d="M{w * .25} {h * .8} Q{w * .18} {h * .9} {w * .12} {h * 1.02} L{w * .34} {h * 1.02} Q{w * .34} {h * .9} {w * .35} {h * .8} z" fill="#0d2a10" opacity="0.6">'
                  f'<animate attributeName="opacity" values="0.45;0.75;0.45" dur="1.6s" repeatCount="indefinite"/></path>')
    if wall:
        bricks = "".join(
            f'<rect x="{(c * 120 + (60 if r % 2 else 0)) - 60}" y="{r * 52}" width="114" height="46" rx="4" fill="#b5653f"/>'
            for r in range(int(h / 52) + 2) for c in range(int(w / 120) + 3))
        wall_g = f'<rect width="{w}" height="{h}" fill="#7a3f27"/>{bricks}<rect width="{w}" height="{h}" fill="#000" opacity="0.15"/>'
        if zoom_wall:
            wall_g = (f'<g><animateTransform attributeName="transform" type="scale" values="0.35;1" dur="1.6s" fill="freeze"/>'
                      f'<g transform="translate({w * 0.32} {h * 0.18})"><animateTransform attributeName="transform" type="translate" '
                      f'values="{w * .32} {h * .18};0 0" dur="1.6s" fill="freeze"/>{wall_g}</g></g>')
        world += wall_g
    cross = (f'<g transform="translate({w / 2} {h / 2})" stroke="#fff" stroke-width="{w * .006:.1f}" stroke-linecap="round">'
             f'<line x1="-{w * .03}" x2="-{w * .012}"/><line x1="{w * .012}" x2="{w * .03}"/>'
             f'<line y1="-{w * .03}" y2="-{w * .012}"/><line y1="{w * .012}" y2="{w * .03}"/></g>')
    s = w / 900
    gun = (f'<g transform="translate({w * .74} {h * .86}) scale({-1.05 * s} {1.05 * s}) rotate(-16)">'
           f'<animateTransform attributeName="transform" type="translate" values="0 0;0 -5;0 0" dur="1.2s" repeatCount="indefinite" additive="sum"/>'
           f'{rifle(gun_glow)}</g>')
    arms = (f'<path d="M{w * .96} {h * 1.02} L{w * .8} {h * .9}" stroke="{GLOVE}" stroke-width="{w * .07:.0f}" stroke-linecap="round"/>'
            f'<circle cx="{w * .8}" cy="{h * .9}" r="{w * .037:.0f}" class="fa2"/>'
            f'<path d="M{w * .66} {h * 1.04} L{w * .6} {h * .84}" stroke="{GLOVE}" stroke-width="{w * .065:.0f}" stroke-linecap="round"/>'
            f'<circle cx="{w * .6}" cy="{h * .83}" r="{w * .035:.0f}" class="fa2"/>')
    return (f'<defs>{sky}<clipPath id="{uid}c"><rect width="{w}" height="{h}" rx="{w * .02}"/></clipPath></defs>'
            f'<g clip-path="url(#{uid}c)">{world}{cross}{gun}{arms}</g>')


def monitor(uid: str, screen: str, W: float = 820, H: float = 470) -> str:
    """A gaming monitor at (0,0): screen W x H plus bezel and stand. `screen` uses screen coordinates."""
    return f"""{shadow(W / 2, H + 150, W * 0.45, 22)}
<rect x="{W / 2 - 30}" y="{H + 20}" width="60" height="110" fill="url(#metal)"/>
<rect x="{W / 2 - 170}" y="{H + 120}" width="340" height="30" rx="14" fill="url(#metal)" stroke="#fff" stroke-opacity="0.25" stroke-width="3"/>
<rect x="-24" y="-24" width="{W + 48}" height="{H + 58}" rx="26" fill="url(#metal)" stroke="#fff" stroke-opacity="0.3" stroke-width="4"/>
<rect x="0" y="0" width="{W}" height="{H}" rx="12" fill="#000"/>
<g>{screen}</g>
<rect x="0" y="0" width="{W}" height="{H}" rx="12" fill="#fff" opacity="0.05"/>
<path d="M0 0 L{W * .35} 0 L{W * .15} {H} L0 {H} z" fill="#fff" opacity="0.05"/>
<circle cx="{W / 2}" cy="{H + 18}" r="6" class="fa"><animate attributeName="opacity" values="1;0.3;1" dur="1.4s" repeatCount="indefinite"/></circle>"""


def player_side(gun: str = "full", ghost: bool = False, glow_arms: bool = False) -> str:
    """A player seen from the side facing right, feet centre at (0,0), about 520 tall. Eye at (34, -440).
    gun: 'full' (normal rifle at chest), 'tiny' (shrunk rifle at the eye), 'none'."""
    op = ' opacity="0.25" stroke-dasharray="14 10"' if ghost else ""
    fill_body = "none" if ghost else "#3a3f63"
    vest = "none" if ghost else "url(#metal)"
    st = ' stroke="#fff" stroke-width="5"' if ghost else ""
    body = f"""<g{op}>
<rect x="-34" y="-230" width="40" height="236" rx="18" fill="{fill_body}"{st}/>
<rect x="-6" y="-230" width="40" height="236" rx="18" fill="{fill_body}"{st}/>
<rect x="-44" y="-8" width="70" height="20" rx="8" fill="{"none" if ghost else "#1a1a22"}"{st}/>
<rect x="-14" y="-8" width="70" height="20" rx="8" fill="{"none" if ghost else "#1a1a22"}"{st}/>
<path d="M-62 -230 q-6 -150 60 -160 q66 10 62 160 z" fill="{vest}"{st}/>
<rect x="-50" y="-330" width="104" height="22" rx="8" fill="{"none" if ghost else "#000"}" opacity="0.25"/>
<rect x="-14" y="-410" width="28" height="30" rx="8" fill="{"none" if ghost else SKIN}"{st}/>
<circle cx="4" cy="-452" r="58" fill="{"none" if ghost else "#f2c6a0"}"{st}/>
<path d="M-56 -470 q6 -62 66 -60 q54 4 58 40 l18 4 q-6 8 -20 8 q-70 -6 -122 18 z" fill="{"none" if ghost else GLOVE}"{st}/>
</g>"""
    eye = '' if ghost else '<circle cx="36" cy="-448" r="7" fill="#1a1a1a"/>'
    arms_cls = 'filter="url(#glow)"' if glow_arms else ""
    if gun == "full":
        g = (f'<g {arms_cls}><path d="M-10 -330 L40 -250 L120 -262" fill="none" stroke="{GLOVE}" stroke-width="30" stroke-linecap="round" stroke-linejoin="round"/>'
             f'{place(60, -268, 0.62, rifle())}<circle cx="120" cy="-262" r="18" class="fa2"/><circle cx="62" cy="-256" r="18" class="fa2"/></g>')
    elif gun == "tiny":
        g = (f'<g {arms_cls}><path d="M54 -420 L84 -414" stroke="{GLOVE}" stroke-width="9" stroke-linecap="round"/>'
             f'{place(80, -420, 0.16, rifle(glow_arms))}<circle cx="84" cy="-414" r="6" class="fa2"/></g>')
    else:
        g = ""
    return f'{"" if ghost else shadow(0, 8, 110, 16)}{body}{eye}{g}'


def wall(x: float, y: float, w: float, h: float) -> str:
    """A brick wall seen from the side/front: rectangle of bricks with its top at y."""
    rows = int(h // 46)
    bricks = "".join(
        f'<rect x="{x + (4 if r % 2 else -20) + c * 58}" y="{y + r * 46}" width="54" height="40" rx="4" fill="#b5653f"/>'
        for r in range(rows) for c in range(int(w // 58) + 2))
    return (f'<defs><clipPath id="wl{x:.0f}{y:.0f}"><rect x="{x}" y="{y}" width="{w}" height="{rows * 46}"/></clipPath></defs>'
            f'{shadow(x + w / 2, y + rows * 46 + 6, w * 0.8, 14)}'
            f'<rect x="{x}" y="{y}" width="{w}" height="{rows * 46}" fill="#7a3f27"/>'
            f'<g clip-path="url(#wl{x:.0f}{y:.0f})">{bricks}</g>'
            f'<rect x="{x}" y="{y}" width="12" height="{rows * 46}" fill="#fff" opacity="0.12"/>')


def camera() -> str:
    """A film/game camera at (0,0), lens pointing right. About 200 x 130."""
    return (f'<rect x="-100" y="-60" width="150" height="120" rx="20" fill="url(#metal)" stroke="#fff" stroke-opacity="0.3" stroke-width="4"/>'
            f'<path d="M50 -30 L110 -55 L110 55 L50 30 z" fill="url(#steel)"/>'
            f'<circle cx="-70" cy="-80" r="34" fill="url(#metal)" stroke="#fff" stroke-opacity="0.3" stroke-width="4"/>'
            f'<circle cx="0" cy="-80" r="34" fill="url(#metal)" stroke="#fff" stroke-opacity="0.3" stroke-width="4"/>'
            f'<circle cx="-70" cy="-30" r="9" fill="{RED}"><animate attributeName="opacity" values="1;0.2;1" dur="0.9s" repeatCount="indefinite"/></circle>')


def big_eye(cx: float, cy: float, r: float = 70) -> str:
    """A big eye seen from the side, looking right, with a blink."""
    return (f'<g transform="translate({cx} {cy})">'
            f'<path d="M{-r} 0 Q0 {-r * 1.1} {r * 1.1} 0 Q0 {r * 1.1} {-r} 0 z" fill="#fff"/>'
            f'<circle cx="{r * .35}" cy="0" r="{r * .45}" class="fa"/><circle cx="{r * .45}" cy="0" r="{r * .2}" fill="#000"/>'
            f'<circle cx="{r * .25}" cy="{-r * .15}" r="{r * .1}" fill="#fff"/>'
            f'<rect x="{-r - 10}" y="{-r}" width="{r * 2.3}" height="{r}" class="fb">'
            f'<animate attributeName="height" values="0;0;{r};0" keyTimes="0;0.9;0.95;1" dur="3.5s" repeatCount="indefinite"/></rect>'
            f'</g>')


def head_side(cx: float, cy: float, s: float = 1) -> str:
    """Close-up head in profile (facing right), eye at (cx, cy)."""
    return (f'<g transform="translate({cx} {cy}) scale({s})">'
            f'<path d="M-240 -40 Q-250 -200 -80 -210 Q40 -210 60 -100 L70 -40 L100 20 L70 30 L74 90 Q60 130 0 130 L-20 220 L-180 220 L-170 120 Q-240 60 -240 -40 z" fill="#f2c6a0"/>'
            f'<path d="M-250 -60 Q-260 -230 -70 -230 Q60 -226 70 -120 L100 -110 Q90 -96 60 -96 Q-80 -110 -140 -60 z" fill="{GLOVE}"/>'
            f'<circle cx="20" cy="-30" r="12" fill="#1a1a1a"/>'
            f'<path d="M-130 0 q-26 30 6 50" fill="none" stroke="#c98d68" stroke-width="10" stroke-linecap="round"/>'
            f'</g>')


def cone(ex: float, ey: float, x1: float, top: float, bot: float, cls: str = "sa", op: float = 0.5, w: float = 5) -> str:
    return (f'<path d="M{ex} {ey} L{x1} {top} M{ex} {ey} L{x1} {bot}" class="nf {cls}" stroke-width="{w}" '
            f'stroke-dasharray="16 12" opacity="{op}"><animate attributeName="stroke-dashoffset" from="0" to="-28" dur="0.6s" repeatCount="indefinite"/></path>'
            f'<path d="M{ex} {ey} L{x1} {top} L{x1} {bot} z" class="{cls.replace("s", "f", 1)}" opacity="0.08"/>')


GROUND = '<rect x="20" y="800" width="960" height="6" rx="3" fill="#fff" opacity="0.18"/>'


# 1. Fortnite just went first-person: a monitor with a first-person battle royale view -------------
save(SLUG, "launch", f"""
{place(90, 150, 1.0, monitor("m1", fpview("v1", 820, 470)))}
{badge(500, 900, "FIRST-PERSON", 1.0)}
""")

# 2. So why doesn't your gun poke through every wall you walk up to? -------------------------------
save(SLUG, "question", f"""
{place(90, 150, 1.0, monitor("m2", fpview("v2", 820, 470, wall=True, zoom_wall=True)))}
{pop(830, 160, '<circle r="80" class="fa2"/><text y="50" font-size="150" font-weight="700" text-anchor="middle" style="fill:#0a0a0a">?</text>', 1.7)}
""")

# 3. Because the gun you see is tiny, floating right in front of your eyes --------------------------
save(SLUG, "tiny", f"""
{head_side(330, 430, 1.0)}
{cone(352, 400, 960, 130, 660, "sa", 0.6)}
<g opacity="0">{fade(0.6)}{place(480, 410, 0.3, rifle(True))}</g>
{pop(485, 420, '<circle r="120" fill="none" stroke="#fff" stroke-width="6" stroke-dasharray="12 10"/>', 1.0)}
{appear(label(500, 900, "A tiny gun, right at your eye", 50, "fa2"), 1.4)}
""")

# 4. In third-person, the camera floats behind your character ------------------------------------
save(SLUG, "third", f"""
{GROUND}
{place(560, 800, 1.1, player_side("full"))}
{bob(place(185, 300, 1.0, f'<g transform="rotate(22)">{camera()}</g>'), 14, 3)}
{cone(265, 340, 820, 180, 820, "sa", 0.55)}
{appear(label(200, 150, "The camera", 46, "fa"), 0.6)}
{appear(label(500, 900, "Third-person", 52), 1.0)}
""")

# 5. Switch to first-person: the camera moves into your head, right behind your weapon -------------
save(SLUG, "inside", f"""
{GROUND}
{place(420, 800, 1.1, player_side("full", glow_arms=True))}
<g><animateTransform attributeName="transform" type="translate" values="0 0;390 247" keyTimes="0;1" begin="0.3s" dur="1.1s" fill="freeze"/>
<g><animateTransform attributeName="transform" type="scale" values="1;0.35" begin="0.3s" dur="1.1s" fill="freeze" additive="sum"/>
{place(170, 150, 1.0, camera())}</g></g>
<circle cx="466" cy="316" r="90" class="nf sa" stroke-width="8" opacity="0" filter="url(#glow)">
<animate attributeName="opacity" values="0;1;0.4;1" begin="1.4s" dur="1s" fill="freeze"/></circle>
{badge(500, 900, "CAMERA IN YOUR HEAD", 1.6)}
""")

# 6. Walk up to a wall, and a full-size rifle would stick straight through it -----------------------
save(SLUG, "clip", f"""
{GROUND}
<g><animateTransform attributeName="transform" type="translate" values="-140 0;0 0" dur="1.2s" fill="freeze"/>
{place(400, 800, 1.1, player_side("full"))}</g>
{wall(600, 350, 120, 460)}
<g opacity="0">{fade(1.2, 0.2)}
<rect x="720" y="482" width="70" height="20" rx="7" fill="url(#steel)"/><rect x="786" y="480" width="8" height="24" rx="3" fill="#8f8f9a"/></g>
{pop(760, 400, f'<circle r="56" fill="{RED}"/><text y="26" font-size="78" font-weight="700" text-anchor="middle">!</text>', 1.4)}
<rect x="600" y="470" width="120" height="44" fill="{RED}" opacity="0" filter="url(#glow)">
<animate attributeName="opacity" values="0;0.7;0.2;0.7" begin="1.3s" dur="1.2s" repeatCount="indefinite"/></rect>
{appear(label(500, 900, "Full-size gun: straight through", 48), 1.6)}
""")

# 7. Unreal Engine draws your hands and weapon separately: two layers -----------------------------
def panel(uid: str, content: str, glass: bool = False) -> str:
    base = ('<rect width="560" height="330" rx="18" fill="#fff" fill-opacity="0.06" stroke="#fff" stroke-opacity="0.5" stroke-width="5" stroke-dasharray="18 12"/>'
            if glass else "")
    return f'{base}{content}'


hands_only = ('<defs><clipPath id="ho"><rect width="560" height="330" rx="18"/></clipPath></defs><g clip-path="url(#ho)">'
              f'<g transform="translate(400 285) scale(-0.65 0.65) rotate(14)">{rifle(True)}</g>'
              f'<path d="M545 345 L448 284" stroke="{GLOVE}" stroke-width="40" stroke-linecap="round"/><circle cx="448" cy="284" r="22" class="fa2"/>'
              f'<path d="M370 350 L336 270" stroke="{GLOVE}" stroke-width="38" stroke-linecap="round"/><circle cx="336" cy="268" r="21" class="fa2"/></g>')
world_only = ('<defs><linearGradient id="wosky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#5b8cff"/><stop offset="1" stop-color="#bfe3ff"/></linearGradient>'
              '<clipPath id="wo"><rect width="560" height="330" rx="18"/></clipPath></defs><g clip-path="url(#wo)">'
              '<rect width="560" height="330" fill="url(#wosky)"/>'
              '<path d="M0 165 L100 100 L190 150 L290 86 L410 160 L560 110 V200 H0 z" fill="#7c86b8"/>'
              '<rect y="165" width="560" height="165" fill="#58b85a"/><ellipse cx="220" cy="198" rx="170" ry="20" fill="#3aa0e8"/>'
              '<rect y="230" width="560" height="100" fill="#4aa64c"/></g>')
save(SLUG, "layers", f"""
<g transform="translate(150 110) skewY(-8)">
  <g><animateTransform attributeName="transform" type="translate" values="0 0;-60 -30" begin="0.4s" dur="1s" fill="freeze"/>{panel("w", world_only)}</g>
</g>
<g transform="translate(290 430) skewY(-8)">
  <g><animateTransform attributeName="transform" type="translate" values="-140 -320;60 30" begin="0.4s" dur="1s" fill="freeze"/>{panel("h", hands_only, True)}</g>
</g>
{appear(label(820, 330, "The world", 46), 1.4)}
{appear(label(760, 860, "Hands + gun", 46, "fa2"), 1.6)}
""")

# 8. It shrinks them toward the camera: same view, just smaller ------------------------------------
EX, EY = 150, 460
shrink = (f'<g transform="translate({EX} {EY})"><g>'
          f'<animateTransform attributeName="transform" type="scale" values="1;1;0.32" keyTimes="0;0.25;1" begin="0.4s" dur="2s" fill="freeze"/>'
          f'<g transform="translate({-EX} {-EY})">{place(640, 470, 0.95, rifle(True))}</g></g></g>')
ghost_big = (f'<g opacity="0">{fade(1.6, 0.4, 0.35)}<g transform="translate(640 470) scale(0.95)">'
             f'<rect x="-210" y="-95" width="495" height="215" rx="30" fill="none" stroke="#fff" stroke-width="6" stroke-dasharray="16 12"/></g></g>')
save(SLUG, "shrink", f"""
{big_eye(EX, EY, 75)}
{cone(EX + 60, EY, 980, 220, 720, "sa", 0.6)}
{ghost_big}
{shrink}
{appear(label(560, 880, "Smaller and closer, looks the same", 46, "fa2"), 2.2)}
""")

# 9. Now they fit inside your body, so they stay out of the wall ----------------------------------
save(SLUG, "fits", f"""
{GROUND}
{place(500, 800, 1.1, player_side("tiny", glow_arms=True))}
<rect x="415" y="215" width="190" height="595" rx="95" class="nf sa" stroke-width="7" stroke-dasharray="18 12" opacity="0">
{fade(0.5, 0.4, 0.9)}<animate attributeName="stroke-dashoffset" from="0" to="-60" dur="1.2s" repeatCount="indefinite"/></rect>
{wall(612, 300, 130, 510)}
{pop(830, 300, f'<circle r="56" fill="{GREEN}"/><path d="M-24 0 l16 18 l32 -36" fill="none" stroke="#fff" stroke-width="13" stroke-linecap="round" stroke-linejoin="round"/>', 1.3)}
{appear(label(500, 900, "Inside your body, out of the wall", 48), 1.5)}
""")

# 10. They even get their own field of view -------------------------------------------------------
save(SLUG, "fov", f"""
{big_eye(140, 470, 75)}
<g opacity="0">{fade(0.2, 0.5)}{cone(200, 470, 980, 110, 830, "sa", 0.6, 6)}</g>
<g opacity="0">{fade(0.5, 0.4)}{cone(200, 470, 560, 360, 580, "sa2", 0.9, 7)}</g>
<g opacity="0">{fade(0.6, 0.3)}{place(390, 470, 0.4, rifle(True))}</g>
{appear(label(790, 485, "World view", 46, "fa"), 0.3)}
{appear(label(380, 770, "Gun's own view", 46, "fa2"), 0.7)}
""")

# 11. But here's the part most people miss. There are two of you ----------------------------------
floating = (f'<path d="M-10 -330 L40 -250 L120 -262" fill="none" stroke="{GLOVE}" stroke-width="30" stroke-linecap="round" stroke-linejoin="round"/>'
            f'{place(60, -268, 0.62, rifle(True))}<circle cx="120" cy="-262" r="18" class="fa2"/><circle cx="62" cy="-256" r="18" class="fa2"/>')
save(SLUG, "two", f"""
{GROUND}
<g opacity="0">{fade(0.3)}{place(230, 800, 1.1, bob(floating, 12, 2.6))}</g>
<g opacity="0">{fade(0.9)}{place(690, 800, 1.1, player_side("full"))}</g>
{pop(500, 180, '<text y="40" font-size="140" text-anchor="middle" class="display fa2">x2</text>', 1.4)}
{appear(label(280, 900, "What you see", 46, "fa"), 0.6)}
{appear(label(720, 900, "What others see", 46), 1.2)}
""")

# 12. The arms you see cast no shadow; an invisible full body casts it ------------------------------
sun = (f'<g transform="translate(130 140)"><circle r="56" fill="#ffd23f" filter="url(#glow)"/>'
       f'<g><animateTransform attributeName="transform" type="rotate" from="0" to="360" dur="12s" repeatCount="indefinite"/>'
       + "".join(f'<line x1="0" y1="-80" x2="0" y2="-110" stroke="#ffd23f" stroke-width="10" stroke-linecap="round" transform="rotate({a})"/>' for a in range(0, 360, 45))
       + '</g></g>')
save(SLUG, "shadow", f"""
<path d="M120 792 H880 L970 880 H30 z" fill="#58b85a"/><rect x="120" y="792" width="760" height="8" fill="#fff" opacity="0.2"/>
{sun}
<g fill="#0d2a10" opacity="0">{fade(0.6, 0.6, 0.85)}
<animate attributeName="opacity" values="0.85;0.6;0.85" begin="1.2s" dur="1.6s" repeatCount="indefinite"/>
<path d="M440 800 L520 800 L800 846 L780 866 z"/><path d="M470 802 L540 806 L760 876 L720 878 z"/>
<ellipse cx="830" cy="858" rx="62" ry="22"/></g>
{place(480, 800, 1.1, player_side("none", ghost=True))}
<g>{place(480, 800, 1.1, floating)}</g>
{appear(label(220, 640, "Invisible to you", 44), 1.0)}
{appear(label(500, 940, "Casts your shadow", 48, "fa2"), 1.4)}
""")

# 13. Shrink them too far, and they disappear ----------------------------------------------------
NX = 330
vanish = (f'<g transform="translate({EX} {EY})"><g>'
          f'<animateTransform attributeName="transform" type="scale" values="0.6;0.6;0.08" keyTimes="0;0.2;1" begin="0.3s" dur="2s" fill="freeze"/>'
          f'<animate attributeName="opacity" values="1;1;0" keyTimes="0;0.85;1" begin="0.3s" dur="2s" fill="freeze"/>'
          f'<g transform="translate({-EX} {-EY})">{place(640, 470, 0.95, rifle(True))}</g></g></g>')
save(SLUG, "vanish", f"""
{big_eye(EX, EY, 75)}
{cone(EX + 60, EY, 980, 220, 720, "sa", 0.45)}
<line x1="{NX}" y1="250" x2="{NX}" y2="680" stroke="{RED}" stroke-width="8" stroke-dasharray="20 12"/>
{vanish}
{pop(NX, 200, f'<circle r="48" fill="{RED}"/><path d="M-20 -20 L20 20 M20 -20 L-20 20" stroke="#fff" stroke-width="12" stroke-linecap="round"/>', 2.2)}
{appear(label(500, 880, "Too small: gone", 54, "fa2"), 2.3)}
""")

# 14. So the gun is a tiny model at your eyes, and your shadow comes from a body you can't see -----
save(SLUG, "payoff", f"""
{place(90, 120, 1.0, monitor("m3", fpview("v3", 820, 470, shadow_body=True, gun_glow=True)))}
{badge(500, 900, "A BODY YOU CAN'T SEE", 1.2)}
""")
