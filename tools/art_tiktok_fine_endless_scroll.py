"""Illustrations for the 'tiktok-fine-endless-scroll' video. Run:  python tools/art_tiktok_fine_endless_scroll.py

Objects (a phone with a For You feed of four looping mini-videos, a thumb, the recommender machine,
the EU fine letter, a slot machine, a signal gauge, a bedroom with someone scrolling at night, a head
in profile) are drawn once in their own coordinates and placed with place(), so every scene reuses them.
"""
import math

from artlib import appear, badge, bob, fade, label, pop, save, shadow

SLUG = "tiktok-fine-endless-scroll"
RED = "#ff3b5c"
SKIN = "#e8b48c"
SKIN2 = "#d39a72"
HAIR = "#2a1d18"

PW, PH = 340, 680            # phone body
SW, SH = PW - 24, PH - 24    # screen inside the phone (316 x 656)

EXTRA_DEFS = """<defs>
<linearGradient id="cdance" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#7b2ff7"/><stop offset="1" stop-color="#f107a3"/></linearGradient>
<linearGradient id="ccat" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ffd36b"/><stop offset="1" stop-color="#ff7a3d"/></linearGradient>
<linearGradient id="csky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#3fb4ff"/><stop offset="1" stop-color="#c9f0ff"/></linearGradient>
<linearGradient id="cwood" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#5a3620"/><stop offset="1" stop-color="#24150c"/></linearGradient>
<linearGradient id="cbreak" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#2c1a5a"/><stop offset="1" stop-color="#0c0820"/></linearGradient>
<radialGradient id="iris" cx="0.4" cy="0.35" r="0.7"><stop offset="0" stop-color="#d9c2ff"/><stop offset="0.45" stop-color="#8a4dff"/><stop offset="1" stop-color="#1c0a45"/></radialGradient>
<linearGradient id="slotred" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#8e0f22"/><stop offset="0.5" stop-color="#e0283f"/><stop offset="1" stop-color="#8e0f22"/></linearGradient>
<linearGradient id="slotgold" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ffe27a"/><stop offset="1" stop-color="#c98a1a"/></linearGradient>
<linearGradient id="eublue" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#1f4fd1"/><stop offset="1" stop-color="#0d2c8a"/></linearGradient>
<linearGradient id="brain" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#ffb3cf"/><stop offset="1" stop-color="#e0668f"/></linearGradient>
</defs>"""


def place(x: float, y: float, s: float, inner: str) -> str:
    return f'<g transform="translate({x} {y}) scale({s})">{inner}</g>'


def heart(cx: float, cy: float, s: float = 1, fill: str = "#fff", extra: str = "") -> str:
    return (f'<path transform="translate({cx} {cy}) scale({s})" d="M0 14 C-34 -8 -22 -38 0 -22 C22 -38 34 -8 0 14 Z" '
            f'fill="{fill}">{extra}</path>')


def share_arrow(cx: float, cy: float, s: float = 1, fill: str = "#fff") -> str:
    return (f'<path transform="translate({cx} {cy}) scale({s})" d="M-22 16 Q-20 -10 8 -12 V-26 L30 -4 L8 18 V4 Q-10 2 -22 16 Z" '
            f'fill="{fill}"/>')


def replay_arrow(cx: float, cy: float, s: float = 1, colour: str = "#fff") -> str:
    return (f'<g transform="translate({cx} {cy}) scale({s})"><path d="M18 -14 A22 22 0 1 0 22 6" fill="none" stroke="{colour}" '
            f'stroke-width="8" stroke-linecap="round"/><path d="M6 -24 L26 -16 L12 0 Z" fill="{colour}"/></g>')


# --- the four mini-videos of the feed (screen coordinates, 316 x 656) ----------------------------
def clip_dance() -> str:
    arm = ('<g transform="translate({x} 318)"><g><animateTransform attributeName="transform" type="rotate" '
           'values="0;{a};0" dur="0.5s" repeatCount="indefinite"/>'
           '<path d="M0 0 L{dx} -60" stroke="#ffe14d" stroke-width="22" stroke-linecap="round"/>'
           '<circle cx="{dx}" cy="-64" r="14" fill="#c98d68"/></g></g>')
    return f"""<rect width="{SW}" height="{SH}" fill="url(#cdance)"/>
<polygon points="158,0 30,540 286,540" fill="#fff" opacity="0.13"/>
<ellipse cx="158" cy="528" rx="110" ry="18" fill="#000" opacity="0.3"/>
<g><animateTransform attributeName="transform" type="translate" values="0 0;0 -18;0 0" dur="0.5s" repeatCount="indefinite"/>
<path d="M146 420 L128 520 M170 420 L188 520" stroke="#1d1d2b" stroke-width="24" stroke-linecap="round"/>
{arm.format(x=132, a=-35, dx=-50)}{arm.format(x=184, a=35, dx=50)}
<rect x="126" y="300" width="64" height="134" rx="28" fill="#ffe14d"/>
<circle cx="158" cy="260" r="36" fill="#c98d68"/>
<path d="M122 256 Q124 214 160 214 Q196 216 196 254 Q170 236 122 256 Z" fill="{HAIR}"/></g>"""


def clip_cat() -> str:
    return f"""<rect width="{SW}" height="{SH}" fill="url(#ccat)"/>
<rect x="0" y="470" width="{SW}" height="186" fill="#000" opacity="0.12"/>
<g transform="translate(255 440)"><g><animateTransform attributeName="transform" type="rotate" values="-12;18;-12" dur="1.1s" repeatCount="indefinite"/>
<path d="M0 0 Q60 -40 36 -130" fill="none" stroke="#3a3a46" stroke-width="24" stroke-linecap="round"/></g></g>
<ellipse cx="180" cy="445" rx="100" ry="66" fill="#3a3a46"/>
<polygon points="66,330 78,250 128,300" fill="#3a3a46"/><polygon points="174,300 196,250 206,330" fill="#3a3a46"/>
<circle cx="136" cy="360" r="70" fill="#3a3a46"/>
<ellipse cx="112" cy="352" rx="13" ry="16" fill="#ffe14d"><animate attributeName="ry" values="16;16;1;16" keyTimes="0;0.85;0.92;1" dur="2.4s" repeatCount="indefinite"/></ellipse>
<ellipse cx="160" cy="352" rx="13" ry="16" fill="#ffe14d"><animate attributeName="ry" values="16;16;1;16" keyTimes="0;0.85;0.92;1" dur="2.4s" repeatCount="indefinite"/></ellipse>
<rect x="109" y="342" width="6" height="20" rx="3" fill="#111"/><rect x="157" y="342" width="6" height="20" rx="3" fill="#111"/>
<polygon points="128,380 144,380 136,390" fill="#ff9db5"/>
<path d="M120 388 L70 380 M120 394 L72 400 M152 388 L202 380 M152 394 L200 400" stroke="#fff" stroke-width="3" opacity="0.8"/>"""


def clip_skate() -> str:
    return f"""<rect width="{SW}" height="{SH}" fill="url(#csky)"/>
<circle cx="250" cy="120" r="42" fill="#fff7b0"/>
<path d="M0 560 Q158 330 316 560 L316 656 L0 656 Z" fill="#2f3a56"/>
<path d="M0 560 Q158 330 316 560" fill="none" stroke="#ff4d7a" stroke-width="8"/>
<g><animateMotion path="M40 500 Q158 300 276 500" keyPoints="0;1;0" keyTimes="0;0.5;1" calcMode="linear" dur="2s" repeatCount="indefinite"/>
<rect x="-44" y="-8" width="88" height="10" rx="5" fill="#ff4d7a"/><circle cx="-28" cy="6" r="7" fill="#222"/><circle cx="28" cy="6" r="7" fill="#222"/>
<path d="M-14 -10 L-8 -60 M14 -10 L8 -60" stroke="#1d1d2b" stroke-width="14" stroke-linecap="round"/>
<rect x="-20" y="-130" width="40" height="78" rx="18" fill="#3ddc84"/>
<path d="M-18 -116 L-54 -92 M18 -116 L54 -92" stroke="#3ddc84" stroke-width="12" stroke-linecap="round"/>
<circle cx="0" cy="-152" r="24" fill="#c98d68"/><path d="M-26 -156 Q-24 -184 2 -182 Q26 -180 26 -158 Z" fill="#ff4d7a"/></g>"""


def clip_food() -> str:
    steam = "".join(
        f'<path d="M{120 + i * 40} 250 q-16 -30 0 -60 q16 -30 0 -60" fill="none" stroke="#fff" stroke-width="7" stroke-linecap="round" opacity="0">'
        f'<animate attributeName="opacity" values="0;0.7;0" begin="{i * 0.4:.1f}s" dur="1.6s" repeatCount="indefinite"/>'
        f'<animateTransform attributeName="transform" type="translate" values="0 0;0 -50" begin="{i * 0.4:.1f}s" dur="1.6s" repeatCount="indefinite"/></path>'
        for i in range(3))
    return f"""<rect width="{SW}" height="{SH}" fill="url(#cwood)"/>
<rect x="250" y="384" width="80" height="26" rx="10" fill="#15151a"/>
<circle cx="150" cy="396" r="128" fill="#1d1d22" stroke="#4a4a56" stroke-width="12"/>
<path d="M80 380 Q90 320 150 330 Q220 320 228 384 Q236 450 160 456 Q90 466 80 380 Z" fill="#fff"/>
<circle cx="156" cy="392" r="36" fill="#ffb020"/><circle cx="144" cy="380" r="10" fill="#fff" opacity="0.6"/>
{steam}"""


CLIPS = [clip_dance, clip_cat, clip_skate, clip_food]


def ui(liked_at: float | None = None, progress: float | None = None) -> str:
    """The app's buttons on top of the video (screen coordinates). `progress` = seconds for the bar to fill."""
    like = ""
    if liked_at is not None:
        like = (f'<animate attributeName="fill" from="#fff" to="{RED}" begin="{liked_at}s" dur="0.15s" fill="freeze"/>'
                f'<animateTransform attributeName="transform" type="scale" additive="sum" values="1;1.5;1" begin="{liked_at}s" dur="0.35s"/>')
    bar = ""
    if progress is not None:
        bar = (f'<rect x="0" y="646" width="0" height="6" fill="#fff"><animate attributeName="width" from="0" to="{SW}" '
               f'dur="{progress}s" repeatCount="indefinite"/></rect>')
    return f"""<rect x="0" y="0" width="{SW}" height="120" fill="#000" opacity="0.18"/>
<text x="96" y="84" font-size="24" text-anchor="middle" fill="#fff" opacity="0.65">Following</text>
<text x="206" y="84" font-size="26" font-weight="700" text-anchor="middle" fill="#fff">For You</text>
<rect x="176" y="96" width="60" height="5" rx="2.5" fill="#fff"/>
{heart(278, 336, 1.2, "#fff", like)}<rect x="262" y="364" width="32" height="8" rx="4" fill="#fff" opacity="0.7"/>
<path d="M256 412 h44 a8 8 0 0 1 8 8 v24 a8 8 0 0 1 -8 8 h-22 l-12 12 v-12 h-10 a8 8 0 0 1 -8 -8 v-24 a8 8 0 0 1 8 -8 z" fill="#fff"/>
{share_arrow(278, 500, 1.1)}
<g transform="translate(278 584)"><circle r="26" fill="#222" stroke="#555" stroke-width="6"/><circle r="9" fill="#ff4d7a"/>
<animateTransform attributeName="transform" type="rotate" additive="sum" from="0" to="360" dur="3s" repeatCount="indefinite"/></g>
<rect x="18" y="548" width="130" height="16" rx="8" fill="#fff"/>
<rect x="18" y="578" width="200" height="11" rx="5.5" fill="#fff" opacity="0.7"/>
<rect x="18" y="600" width="150" height="11" rx="5.5" fill="#fff" opacity="0.5"/>
<rect x="0" y="646" width="{SW}" height="6" fill="#fff" opacity="0.25"/>{bar}"""


def swipe_times(n: int, hold: float, swipe: float):
    total = n * (hold + swipe)
    pts, t = [], 0.0
    for k in range(n):
        pts += [(t, k, "hold"), (t + hold, k, "swipe")]
        t += hold + swipe
    return total, pts


def feed(order=(0, 1, 2, 3), hold: float = 1.3, swipe: float = 0.35, begin: float = 0, pad: int = 0,
         gap: bool = False) -> str:
    """The For You feed: videos stacked in a column that swipes up one video at a time, forever."""
    n = len(order)
    total, _ = swipe_times(n, hold, swipe)
    vals, kts, splines, t = [], [], [], 0.0
    for k in range(n):
        vals += [f"0 {-k * SH}", f"0 {-k * SH}"]
        kts += [t / total, (t + hold) / total]
        splines += ["0 0 1 1", "0.5 0 0.2 1"]
        t += hold + swipe
    vals.append(f"0 {-n * SH}")
    kts.append(1)
    cards = []
    for k in range(-pad, n + 1 + pad):
        sep = f'<rect x="0" y="{SH - 4}" width="{SW}" height="8" fill="#000"/>' if gap else ""
        cards.append(f'<g transform="translate(0 {k * SH})">{CLIPS[order[k % n]]()}{sep}</g>')
    return (f'<g><animateTransform attributeName="transform" type="translate" values="{";".join(vals)}" '
            f'keyTimes="{";".join(f"{x:.4f}" for x in kts)}" calcMode="spline" keySplines="{";".join(splines)}" '
            f'begin="{begin}s" dur="{total:.2f}s" repeatCount="indefinite"/>{"".join(cards)}</g>')


def handset(screen: str, uid: str, glow: str = "") -> str:
    """A phone body at (0,0), 340 x 680. `screen` is clipped to the screen area."""
    return f"""{shadow(PW / 2, PH + 18, PW * 0.62, 22)}{glow}
<rect x="0" y="0" width="{PW}" height="{PH}" rx="48" fill="url(#metal)" stroke="#fff" stroke-opacity="0.3" stroke-width="4"/>
<rect x="{PW}" y="150" width="7" height="80" rx="3" fill="#5a5a66"/>
<rect x="-7" y="130" width="7" height="50" rx="3" fill="#5a5a66"/><rect x="-7" y="196" width="7" height="50" rx="3" fill="#5a5a66"/>
<clipPath id="{uid}sc"><rect x="12" y="12" width="{SW}" height="{SH}" rx="36"/></clipPath>
<g clip-path="url(#{uid}sc)"><g transform="translate(12 12)">{screen}</g></g>
<rect x="{PW / 2 - 48}" y="26" width="96" height="26" rx="13" fill="#000"/>
<path d="M30 40 q-10 120 -4 300" fill="none" stroke="#fff" stroke-opacity="0.08" stroke-width="14" stroke-linecap="round"/>"""


def tiktok_phone(uid: str, order=(0, 1, 2, 3), hold: float = 1.3, swipe: float = 0.35, begin: float = 0,
                 liked_at: float | None = None) -> str:
    return handset(feed(order, hold, swipe, begin) + ui(liked_at, hold + swipe), uid)


def thumb() -> str:
    """A thumb with the hand under it; (0,0) = thumb tip, the hand reaches down-right (about 280 tall)."""
    return f"""<g transform="rotate(-20)">
<ellipse cx="70" cy="250" rx="105" ry="70" fill="{SKIN2}"/>
<rect x="-38" y="0" width="76" height="240" rx="38" fill="{SKIN}"/>
<rect x="-25" y="10" width="50" height="62" rx="22" fill="#f7dcc8"/>
<path d="M-28 140 q28 10 56 0" fill="none" stroke="#b9805c" stroke-width="4" stroke-linecap="round"/></g>"""


def thumb_swipe(n: int, hold: float, swipe: float, begin: float = 0, dy: float = -150) -> str:
    """Moves a thumb in step with feed(): back down while a video plays, then up with each swipe."""
    total, _ = swipe_times(n, hold, swipe)
    vals, kts, t = [], [], 0.0
    for k in range(n):
        vals += [f"0 {dy}", "0 0", "0 0"]
        kts += [t / total, (t + hold * 0.55) / total, (t + hold) / total]
        t += hold + swipe
    vals.append(f"0 {dy}")
    kts.append(1)
    return (f'<animateTransform attributeName="transform" type="translate" values="{";".join(vals)}" '
            f'keyTimes="{";".join(f"{x:.4f}" for x in kts)}" begin="{begin}s" dur="{total:.2f}s" repeatCount="indefinite"/>')


# --- the recommender machine ---------------------------------------------------------------------
def gear_path(r: float, teeth: int = 10, depth: float = 12) -> str:
    pts = []
    for i in range(teeth * 4):
        a = i / (teeth * 4) * 2 * math.pi
        rr = r if (i // 2) % 2 == 0 else r - depth
        pts.append(f"{rr * math.cos(a):.1f} {rr * math.sin(a):.1f}")
    return "M" + " L".join(pts) + " Z"


def engine(look: str = "0 0;-14 4;0 0;12 -6;0 0") -> str:
    """The recommender at (0,0): a 360 x 300 machine with a watching lens, turning gears and LEDs."""
    leds = "".join(
        f'<circle cx="{40 + i * 30}" cy="262" r="8" class="{"fa" if i % 2 else "fa2"}">'
        f'<animate attributeName="opacity" values="1;0.2;1" begin="{i * 0.13:.2f}s" dur="{0.7 + i % 3 * 0.2:.1f}s" repeatCount="indefinite"/></circle>'
        for i in range(6))
    return f"""{shadow(180, 318, 200, 20)}
<rect x="0" y="0" width="360" height="300" rx="28" fill="url(#metal)" stroke="#fff" stroke-opacity="0.3" stroke-width="4"/>
<rect x="16" y="10" width="328" height="10" rx="5" fill="#fff" opacity="0.1"/>
<circle cx="120" cy="130" r="92" fill="#101016" stroke="url(#steel)" stroke-width="10"/>
<circle cx="120" cy="130" r="66" fill="url(#iris)"/>
<g><animateTransform attributeName="transform" type="translate" values="{look}" dur="3s" repeatCount="indefinite"/>
<circle cx="120" cy="130" r="28" fill="#050507"/><circle cx="108" cy="118" r="10" fill="#fff" opacity="0.85"/></g>
<circle cx="120" cy="130" r="92" fill="none" class="sa" stroke-width="4" opacity="0.5">
<animate attributeName="opacity" values="0.2;0.8;0.2" dur="1.4s" repeatCount="indefinite"/></circle>
<rect x="232" y="36" width="108" height="190" rx="14" fill="#0b0b10"/>
<g transform="translate(272 92)"><path d="{gear_path(40)}" fill="url(#steel)"/><circle r="12" fill="#55555f"/>
<animateTransform attributeName="transform" type="rotate" additive="sum" from="0" to="360" dur="3s" repeatCount="indefinite"/></g>
<g transform="translate(306 168)"><path d="{gear_path(30, 8)}" class="fa"/><circle r="9" fill="#2a2a32"/>
<animateTransform attributeName="transform" type="rotate" additive="sum" from="360" to="0" dur="2.2s" repeatCount="indefinite"/></g>
{leds}
<rect x="236" y="246" width="104" height="34" rx="8" fill="#0b0b10"/>
<text x="288" y="271" font-size="22" font-weight="700" text-anchor="middle" class="fa2">FOR YOU</text>"""


def mini_card(kind: int, w: float = 70, h: float = 110) -> str:
    """A tiny video thumbnail centred on (0,0)."""
    fill = ["url(#cdance)", "url(#ccat)", "url(#csky)", "url(#cwood)"][kind % 4]
    return (f'<rect x="{-w / 2}" y="{-h / 2}" width="{w}" height="{h}" rx="12" fill="{fill}" stroke="#fff" stroke-width="4"/>'
            f'<path d="M{-w * 0.12:.0f} {-h * 0.12:.0f} L{w * 0.18:.0f} 0 L{-w * 0.12:.0f} {h * 0.12:.0f} Z" fill="#fff"/>')


def fly(inner: str, path: str, begin: float, dur: float, repeat: bool = True) -> str:
    rep = 'repeatCount="indefinite"' if repeat else 'fill="freeze"'
    return (f'<g opacity="0"><animateMotion path="{path}" begin="{begin}s" dur="{dur}s" {rep}/>'
            f'<animate attributeName="opacity" values="0;1;1;0" keyTimes="0;0.12;0.85;1" begin="{begin}s" dur="{dur}s" {rep}/>'
            f'{inner}</g>')


# --- the EU fine ---------------------------------------------------------------------------------
def fine_letter() -> str:
    """The Commission's decision: a 300 x 380 letter at (0,0) with a blue header, star ring and a stamp."""
    stars = "".join(
        f'<polygon transform="translate({150 + 38 * math.cos(i * math.pi / 6):.1f} {52 + 38 * math.sin(i * math.pi / 6):.1f}) scale(0.9)" '
        f'points="0,-8 2.4,-2.5 8,-2.5 3.5,1 5,7 0,3.5 -5,7 -3.5,1 -8,-2.5 -2.4,-2.5" fill="#ffd400"/>' for i in range(12))
    lines = "".join(f'<rect x="34" y="{262 + k * 22}" width="{200 - (k * 47) % 80}" height="9" rx="4" fill="#9a9aa8"/>' for k in range(4))
    return f"""{shadow(150, 396, 170, 18)}
<rect x="0" y="0" width="300" height="380" rx="14" fill="url(#paper)"/>
<rect x="0" y="0" width="300" height="104" rx="14" fill="url(#eublue)"/><rect x="0" y="80" width="300" height="24" fill="url(#eublue)"/>
{stars}
<text x="150" y="168" font-size="58" font-weight="800" text-anchor="middle" style="fill:#16161c">€1.91</text>
<text x="150" y="212" font-size="34" font-weight="700" text-anchor="middle" style="fill:#16161c">BILLION</text>
{lines}
<g transform="translate(222 318) rotate(-14)"><circle r="54" fill="none" stroke="{RED}" stroke-width="7"/>
<circle r="44" fill="none" stroke="{RED}" stroke-width="3"/>
<text y="11" font-size="30" font-weight="800" text-anchor="middle" style="fill:{RED}">FINED</text></g>"""


# --- a slot machine --------------------------------------------------------------------------------
def slot(cycle: float = 2.4) -> str:
    """A slot machine at (0,0), 460 x 650 plus a lever on the right; reels of tiny videos spin every pull."""
    bulbs = "".join(
        f'<circle cx="{230 + 196 * math.cos(math.pi + i * math.pi / 10):.0f}" cy="{122 + 100 * math.sin(math.pi + i * math.pi / 10):.0f}" r="9" fill="#fff6c2">'
        f'<animate attributeName="opacity" values="1;0.2;1" begin="{(i % 2) * 0.3:.1f}s" dur="0.6s" repeatCount="indefinite"/></circle>'
        for i in range(11))
    reels = []
    for r in range(3):
        x = 52 + r * 124
        stop_at = 0.32 + r * 0.1
        tiles = "".join(f'<g transform="translate(54 {50 + j * 104})">{mini_card(j * 3 + r, 76, 92)}</g>' for j in range(22))
        reels.append(
            f'<clipPath id="reel{r}"><rect x="{x}" y="200" width="108" height="208" rx="10"/></clipPath>'
            f'<rect x="{x}" y="200" width="108" height="208" rx="10" fill="#f4f0ff"/>'
            f'<g clip-path="url(#reel{r})"><g transform="translate({x} 200)"><g>'
            f'<animateTransform attributeName="transform" type="translate" values="0 -2080;0 -{(r + 1) * 104 + 52};0 -{(r + 1) * 104 + 52}" '
            f'keyTimes="0;{stop_at:.2f};1" dur="{cycle}s" repeatCount="indefinite"/>{tiles}</g></g></g>')
    return f"""{shadow(230, 660, 280, 24)}
<path d="M20 130 Q20 22 230 22 Q440 22 440 130 Z" fill="url(#slotgold)"/>
{bulbs}
<text x="230" y="112" font-size="50" font-weight="800" text-anchor="middle" style="fill:#5a0a14">FOR YOU</text>
<rect x="0" y="120" width="460" height="500" rx="30" fill="url(#slotred)" stroke="#5a0a14" stroke-width="6"/>
<rect x="30" y="184" width="400" height="240" rx="20" fill="#16080c" stroke="url(#slotgold)" stroke-width="8"/>
{"".join(reels)}
<line x1="40" y1="304" x2="420" y2="304" stroke="#ffd400" stroke-width="5" opacity="0.8"/>
<circle cx="110" cy="476" r="26" fill="#ffd400" stroke="#8a5a00" stroke-width="5"/>
<circle cx="190" cy="476" r="26" fill="#3ddc84" stroke="#136b3a" stroke-width="5"/>
<circle cx="270" cy="476" r="26" fill="#3fb4ff" stroke="#145a8a" stroke-width="5"/>
<rect x="70" y="530" width="320" height="58" rx="16" fill="#16080c"/>
<rect x="-14" y="608" width="488" height="40" rx="12" fill="url(#metal)"/>
<rect x="456" y="300" width="34" height="80" rx="10" fill="url(#metal)"/>
<g><animateTransform attributeName="transform" type="rotate" values="0 474 340;0 474 340;150 474 340;0 474 340" keyTimes="0;0.8;0.9;1" dur="{cycle}s" repeatCount="indefinite"/>
<line x1="474" y1="340" x2="474" y2="160" stroke="url(#steel)" stroke-width="16" stroke-linecap="round"/>
<circle cx="474" cy="150" r="32" fill="{RED}"/><circle cx="464" cy="140" r="10" fill="#fff" opacity="0.6"/></g>"""


# --- the signal gauge ---------------------------------------------------------------------------
def gauge(begin: float) -> str:
    """A dial at (0,0) = needle pivot, radius 200, its needle swinging from WEAK to STRONG."""
    ticks = "".join(f'<line x1="0" y1="-150" x2="0" y2="-{172 if i % 5 == 0 else 162}" stroke="#fff" stroke-width="{6 if i % 5 == 0 else 3}" '
                    f'opacity="0.7" transform="rotate({-90 + i * 9})"/>' for i in range(21))
    return f"""{shadow(0, 120, 260, 20)}
<rect x="-260" y="-260" width="520" height="360" rx="40" fill="url(#metal)" stroke="#fff" stroke-opacity="0.3" stroke-width="4"/>
<path d="M-200 0 A200 200 0 0 1 200 0" fill="none" stroke="#2a2a34" stroke-width="40"/>
<path d="M-200 0 A200 200 0 0 1 200 0" class="nf sa" stroke-width="40" pathLength="1" stroke-dasharray="1" stroke-dashoffset="1">
<animate attributeName="stroke-dashoffset" values="1;0.02" begin="{begin}s" dur="1.2s" fill="freeze"/></path>
{ticks}
<text x="-200" y="60" font-size="32" font-weight="700" text-anchor="middle" fill="#fff" opacity="0.7">WEAK</text>
<text x="200" y="60" font-size="32" font-weight="700" text-anchor="middle" class="fa">STRONG</text>
<g transform="rotate(-80)"><animateTransform attributeName="transform" type="rotate" values="-80;88;76" keyTimes="0;0.8;1" begin="{begin}s" dur="1.2s" fill="freeze"/>
<polygon points="-12,0 12,0 0,-185" fill="#fff"/></g>
<circle r="26" fill="url(#steel)"/><circle r="10" fill="#2a2a32"/>"""


# --- the bedroom: someone scrolling at night -----------------------------------------------------
def bed_person() -> str:
    """A bed with someone sitting up, scrolling; (0,0) = floor under the headboard, spans x 0..760, y -500..0."""
    return f"""{shadow(390, 4, 400, 20)}
<rect x="0" y="-380" width="44" height="380" rx="12" fill="#5b3a2a"/>
<rect x="20" y="-180" width="740" height="96" rx="26" fill="#e9e5f5"/>
<rect x="20" y="-94" width="740" height="50" rx="10" fill="#6b4432"/>
<rect x="44" y="-50" width="30" height="50" rx="6" fill="#4a2c1e"/><rect x="706" y="-50" width="30" height="50" rx="6" fill="#4a2c1e"/>
<rect x="52" y="-262" width="180" height="96" rx="44" fill="#fff"/>
<path d="M150 -172 Q138 -310 200 -372 Q262 -406 302 -356 Q332 -286 322 -172 Z" class="fa2"/>
<circle cx="268" cy="-436" r="58" fill="{SKIN}"/>
<path d="M210 -446 Q212 -508 272 -502 Q328 -496 326 -446 Q292 -476 252 -468 Q228 -462 210 -446 Z" fill="{HAIR}"/>
<circle cx="304" cy="-436" r="6" fill="#1a1a1a"/>
<path d="M300 -408 q12 4 20 -2" fill="none" stroke="#7a3a2a" stroke-width="4" stroke-linecap="round"/>
<path d="M298 -182 Q420 -320 530 -262 Q630 -214 760 -214 L760 -150 L298 -150 Z" class="fa"/>
<path d="M420 -250 q50 30 100 20 M560 -220 q60 18 140 8" fill="none" stroke="#000" stroke-opacity="0.2" stroke-width="6" stroke-linecap="round"/>
<path d="M268 -344 Q318 -262 338 -260 Q372 -300 384 -372" fill="none" stroke="{SKIN}" stroke-width="28" stroke-linecap="round"/>
<polygon points="380,-440 312,-452 312,-412" fill="#bfe6ff" opacity="0.3"><animate attributeName="opacity" values="0.15;0.4;0.2;0.35;0.15" dur="1.3s" repeatCount="indefinite"/></polygon>
<g transform="translate(372 -470) rotate(14)"><rect x="0" y="0" width="58" height="104" rx="12" fill="#1c1c24" stroke="#666" stroke-width="3"/>
<rect x="5" y="7" width="48" height="90" rx="8" fill="#8f6bff"><animate attributeName="fill" values="#8f6bff;#ff7a3d;#3fb4ff;#f107a3;#8f6bff" dur="2.6s" repeatCount="indefinite"/></rect></g>
<circle cx="380" cy="-430" r="70" fill="#bfe6ff" opacity="0.25" filter="url(#soft)"><animate attributeName="opacity" values="0.15;0.4;0.15" dur="1.3s" repeatCount="indefinite"/></circle>"""


def window_night() -> str:
    """A night window at (0,0), 240 x 260, with a moon and twinkling stars."""
    stars = "".join(f'<circle cx="{x}" cy="{y}" r="3" fill="#fff"><animate attributeName="opacity" values="1;0.2;1" begin="{x % 7 * 0.2:.1f}s" dur="1.6s" repeatCount="indefinite"/></circle>'
                    for x, y in ((40, 50), (90, 120), (60, 190), (200, 200), (130, 40), (190, 130)))
    return f"""<rect x="-14" y="-14" width="268" height="288" rx="14" fill="#d8d4e8"/>
<rect x="0" y="0" width="240" height="260" rx="6" fill="#121a44"/>
{stars}
<circle cx="168" cy="76" r="36" fill="#fff3c4"/><circle cx="186" cy="64" r="32" fill="#121a44"/>
<rect x="114" y="0" width="12" height="260" fill="#d8d4e8"/><rect x="0" y="124" width="240" height="12" fill="#d8d4e8"/>"""


def wall_clock(r: float = 100, spin: bool = True, hours: float = 0, begin: float = 0.4, dur: float = 2.2) -> str:
    """A clock at (0,0). spin=True: hands race round. hours>0: a wedge sweeps out that many hours."""
    ticks = "".join(f'<line x1="0" y1="{-r + 12}" x2="0" y2="{-r + (30 if i % 3 == 0 else 22)}" stroke="#333" stroke-width="{7 if i % 3 == 0 else 3}" transform="rotate({i * 30})"/>'
                    for i in range(12))
    wedge = ""
    if hours:
        rr = r * 0.42
        circ = 2 * math.pi * rr
        frac = hours / 12
        wedge = (f'<circle r="{rr:.1f}" fill="none" class="sa2" stroke-width="{2 * rr - 4:.1f}" opacity="0.55" stroke-dasharray="{circ:.1f}" '
                 f'stroke-dashoffset="{circ:.1f}" transform="rotate(-90)"><animate attributeName="stroke-dashoffset" from="{circ:.1f}" '
                 f'to="{circ * (1 - frac):.1f}" begin="{begin}s" dur="{dur}s" fill="freeze"/></circle>')
    if spin:
        hand_h = f'<animateTransform attributeName="transform" type="rotate" from="0" to="360" dur="6s" repeatCount="indefinite"/>'
        hand_m = f'<animateTransform attributeName="transform" type="rotate" from="0" to="360" dur="0.5s" repeatCount="indefinite"/>'
    else:
        hand_h = f'<animateTransform attributeName="transform" type="rotate" from="0" to="{hours * 30}" begin="{begin}s" dur="{dur}s" fill="freeze"/>'
        hand_m = f'<animateTransform attributeName="transform" type="rotate" from="0" to="{hours * 360}" begin="{begin}s" dur="{dur}s" fill="freeze"/>'
    return (f'{shadow(0, r + 30, r * 0.8, 14, 0.4)}<circle r="{r + 14}" fill="url(#metal)"/><circle r="{r}" fill="url(#paper)"/>{wedge}{ticks}'
            f'<g>{hand_h}<line x1="0" y1="0" x2="0" y2="{-r * 0.5:.0f}" stroke="#222" stroke-width="{r * 0.08:.0f}" stroke-linecap="round"/></g>'
            f'<g>{hand_m}<line x1="0" y1="0" x2="0" y2="{-r * 0.78:.0f}" stroke="{RED}" stroke-width="{r * 0.05:.0f}" stroke-linecap="round"/></g>'
            f'<circle r="{r * 0.08:.0f}" fill="#222"/>')


# --- a head in profile ----------------------------------------------------------------------------
def head_profile() -> str:
    """A head facing right, with the brain showing; (0,0) = top-left of a 560 x 640 box. Eye at (440, 210)."""
    folds = ("M150 170 q30 -30 60 0 q30 -30 60 0 M120 230 q40 -20 70 10 q40 -30 80 0 q30 -20 50 10 "
             "M140 290 q40 -20 80 0 q40 -20 70 10")
    return f"""<path d="M100 640 L100 500 Q20 460 10 340 Q0 160 130 70 Q240 0 370 40 Q480 80 500 200 L540 300 Q552 322 522 328 L502 332
Q512 362 500 382 Q512 402 492 420 Q502 470 440 482 L370 486 L370 640 Z" fill="{SKIN}"/>
<path d="M130 70 Q240 0 370 40 Q450 66 480 130 Q380 70 250 90 Q150 110 110 200 Q90 120 130 70 Z" fill="{HAIR}"/>
<path d="M62 130 Q110 70 200 78 Q300 70 350 130 Q390 200 340 300 Q290 350 190 340 Q90 340 60 270 Q30 200 62 130 Z" fill="url(#brain)" stroke="#b8406a" stroke-width="6"/>
<path d="{folds}" fill="none" stroke="#b8406a" stroke-width="7" stroke-linecap="round"/>
<ellipse cx="440" cy="210" rx="26" ry="16" fill="#fff"/><circle cx="450" cy="210" r="11" fill="#2a1d18"/>
<circle cx="450" cy="210" r="11" class="fa" opacity="0.6"><animate attributeName="opacity" values="0.2;0.8;0.2" dur="0.8s" repeatCount="indefinite"/></circle>
<path d="M414 192 q26 -14 52 0" fill="none" stroke="#a46a48" stroke-width="7" stroke-linecap="round"/>"""


def scene(name: str, body: str) -> None:
    save(SLUG, name, EXTRA_DEFS + body)


# 1. Hook (and the last scene): TikTok was just fined two billion dollars over its endless scroll ---------
# The last scene (3.254 s long) reuses this drawing, so one full feed cycle lasts exactly that long:
# the last frame then shows the same video, thumb and letter position as the first frame.
LOOP_S = 3.254
HOOK_N, HOOK_SW = 4, 0.3
HOOK_HOLD = round(LOOP_S / HOOK_N - HOOK_SW, 4)
scene("hook", f"""
{place(60, 100, 1.2, tiktok_phone("h", hold=HOOK_HOLD, swipe=HOOK_SW))}
<g>{thumb_swipe(HOOK_N, HOOK_HOLD, HOOK_SW, dy=-130)}{place(360, 700, 0.75, thumb())}</g>
<text x="755" y="215" font-size="124" text-anchor="middle" class="display fw">TikTok</text>
{bob(f'<g transform="translate(610 290) rotate(4 150 190)">{fine_letter()}</g>', 8, LOOP_S)}
<text x="765" y="810" font-size="76" text-anchor="middle" class="display fa">$2 BILLION</text>
<text x="765" y="868" font-size="40" text-anchor="middle" class="fw">EU fine</text>
""")

# 2. So what makes that feed so hard to put down? ----------------------------------------------------------
scene("question", f"""
{place(100, 110, 1.0, window_night())}
{place(830, 230, 1.0, wall_clock(100))}
{place(110, 880, 1.0, bed_person())}
{pop(560, 220, '<circle r="84" class="fa"/><text y="54" font-size="150" font-weight="700" text-anchor="middle" style="fill:#0a0a0a">?</text>', 1.0)}
""")

# 3. Three tricks, and your own thumb powers all of them ---------------------------------------------------
strip = "".join(f'<g transform="translate(0 {k * 150})">{mini_card(k, 120, 136)}</g>' for k in range(-1, 9))
scene("three", f"""
<defs><clipPath id="s3c"><rect x="60" y="150" width="240" height="640" rx="20"/></clipPath></defs>
<g clip-path="url(#s3c)"><g transform="translate(180 190)"><g>
<animateTransform attributeName="transform" type="translate" from="0 0" to="0 -600" dur="3s" repeatCount="indefinite"/>{strip}</g></g></g>
{place(340, 200, 0.95, tiktok_phone("t3", hold=1.2))}
<g>{thumb_swipe(4, 1.2, 0.35, dy=-110)}{place(600, 720, 0.6, thumb())}</g>
<g transform="translate(700 190)">{shadow(120, 175, 130, 14)}<rect x="0" y="0" width="240" height="160" rx="22" fill="url(#metal)" stroke="#fff" stroke-opacity="0.3" stroke-width="4"/>
<rect x="12" y="12" width="216" height="136" rx="14" fill="url(#csky)"/>
<g transform="translate(120 80)"><polygon points="-26,-34 38,0 -26,34" fill="#fff"><animateTransform attributeName="transform" type="scale" values="1;1.2;1" dur="0.9s" repeatCount="indefinite"/></polygon></g></g>
{place(700, 470, 0.66, engine())}
<path d="M640 650 Q690 520 760 380" class="nf sa" stroke-width="6" stroke-dasharray="6 14" opacity="0.8"><animate attributeName="stroke-dashoffset" from="0" to="-40" dur="0.6s" repeatCount="indefinite"/></path>
<path d="M650 690 Q700 680 760 640" class="nf sa" stroke-width="6" stroke-dasharray="6 14" opacity="0.8"><animate attributeName="stroke-dashoffset" from="0" to="-40" dur="0.6s" repeatCount="indefinite"/></path>
<path d="M560 760 Q420 900 290 760" class="nf sa" stroke-width="6" stroke-dasharray="6 14" opacity="0.8"><animate attributeName="stroke-dashoffset" from="0" to="-40" dur="0.6s" repeatCount="indefinite"/></path>
{badge(500, 100, "3 TRICKS", 0.6)}
""")

# 4. First, infinite scroll: the feed has no bottom ---------------------------------------------------------
S4_HOLD, S4_SW = 0.45, 0.25
counter = "".join(
    f'<text x="190" y="520" font-size="170" text-anchor="middle" class="display fa" visibility="hidden">'
    f'<set attributeName="visibility" to="visible" begin="{k * (S4_HOLD + S4_SW):.2f}s"/>'
    f'<set attributeName="visibility" to="hidden" begin="{(k + 1) * (S4_HOLD + S4_SW):.2f}s"/>{k + 1}</text>' for k in range(14))
scene("scroll", f"""
<defs><linearGradient id="s4f" gradientUnits="userSpaceOnUse" x1="0" y1="40" x2="0" y2="960"><stop offset="0" stop-color="#000"/><stop offset="0.12" stop-color="#555"/>
<stop offset="0.2" stop-color="#fff"/><stop offset="0.8" stop-color="#fff"/><stop offset="0.88" stop-color="#555"/><stop offset="1" stop-color="#000"/></linearGradient>
<mask id="s4m" maskUnits="userSpaceOnUse" x="0" y="0" width="1000" height="1000"><rect x="0" y="0" width="1000" height="1000" fill="url(#s4f)"/></mask></defs>
<g mask="url(#s4m)" opacity="0.4"><g transform="translate(352 172)">{feed(hold=S4_HOLD, swipe=S4_SW, pad=2, gap=True)}</g></g>
{place(340, 160, 1.0, handset(feed(hold=S4_HOLD, swipe=S4_SW) + ui(), "s4"))}
{counter}
{label(190, 590, "videos", 46)}
{label(830, 470, "No bottom", 50, "fa2")}
<g transform="translate(830 540)"><path d="M0 0 v90 M-26 66 L0 96 L26 66" class="nf sa2" stroke-width="10" stroke-linecap="round" stroke-linejoin="round">
<animateTransform attributeName="transform" type="translate" values="0 0;0 26;0 0" dur="0.8s" repeatCount="indefinite"/></path></g>
""")

# 5. Second, autoplay: the next video starts before you decide anything ------------------------------------
S5_HOLD = 2.0
circ5 = 2 * math.pi * 110
scene("autoplay", f"""
{place(60, 90, 1.2, handset(feed((2, 0, 1, 3), hold=S5_HOLD, swipe=0.35) + ui(progress=S5_HOLD + 0.35), "s5"))}
<g transform="translate(740 300)">
<circle r="140" fill="url(#metal)" stroke="#fff" stroke-opacity="0.3" stroke-width="4"/>
<circle r="110" fill="none" stroke="#2a2a34" stroke-width="18"/>
<circle r="110" class="nf sa" stroke-width="18" stroke-dasharray="{circ5:.1f}" stroke-dashoffset="{circ5:.1f}" transform="rotate(-90)" stroke-linecap="round">
<animate attributeName="stroke-dashoffset" from="{circ5:.1f}" to="0" dur="{S5_HOLD + 0.35}s" repeatCount="indefinite"/></circle>
<polygon points="-34,-50 56,0 -34,50" fill="#fff"><animateTransform attributeName="transform" type="scale" values="1;1;1.25;1" keyTimes="0;0.8;0.9;1" dur="{S5_HOLD + 0.35}s" repeatCount="indefinite"/></polygon></g>
{bob(place(770, 560, 0.62, thumb()), 10, 2.4)}
<ellipse cx="760" cy="575" rx="60" ry="16" class="nf sw" stroke-width="4" stroke-dasharray="8 10" opacity="0.5"/>
{appear(label(740, 905, "Starts on its own", 48, "fa2"), 0.6)}
""")

# 6. Europe says together they put your brain on autopilot -------------------------------------------------
rays = "".join(
    f'<line x1="700" y1="{470 + i * 50}" x2="560" y2="{450 + i * 8}" class="sa" stroke-width="5" stroke-dasharray="10 14" opacity="0.6">'
    f'<animate attributeName="stroke-dashoffset" from="0" to="48" dur="0.6s" repeatCount="indefinite"/></line>' for i in range(3))
scene("autopilot", f"""
{place(90, 250, 1.0, head_profile())}
{rays}
{place(700, 300, 0.75, tiktok_phone("s6", hold=0.7, swipe=0.3))}
<g transform="translate(300 400)"><g><animateTransform attributeName="transform" type="rotate" from="0" to="360" dur="2.4s" repeatCount="indefinite"/>
<path d="M-170 0 A170 130 0 0 1 120 -92" class="nf sa2" stroke-width="10" stroke-linecap="round" stroke-dasharray="14 18"/>
<polygon points="120,-92 92,-110 104,-70" class="fa2"/></g></g>
{badge(330, 140, "AUTOPILOT", 0.8, "fa2")}
""")

# 7. But the real engine is the third trick: it watches how you watch --------------------------------------
scene("engine", f"""
{place(60, 300, 0.62, tiktok_phone("s7", hold=1.1))}
<polygon points="612,442 300,420 300,620" class="fa" opacity="0.12"><animate attributeName="opacity" values="0.06;0.2;0.06" dur="1.4s" repeatCount="indefinite"/></polygon>
{''.join(fly('<circle r="12" class="fa" filter="url(#glow)"/>', "M290 520 Q450 560 600 450", 0.3 + i * 0.35, 1.4) for i in range(4))}
{place(440, 260, 1.4, engine("-22 8;-18 12;-24 6;-22 8"))}
{appear(label(690, 800, "The recommender", 52, "fa2"), 0.7)}
""")

# 8. TikTok says finishing a longer video is a strong signal you like it ------------------------------------
check = '<circle r="40" fill="#3ddc84"/><path d="M-18 0 l12 14 l24 -28" fill="none" stroke="#fff" stroke-width="10" stroke-linecap="round" stroke-linejoin="round"/>'
s8_screen = (clip_skate() + ui()
             + f'<rect x="0" y="640" width="0" height="12" class="fa"><animate attributeName="width" from="0" to="{SW}" begin="0.2s" dur="2.2s" fill="freeze"/></rect>'
             + f'<text x="296" y="626" font-size="26" font-weight="700" text-anchor="end" fill="#fff" opacity="0">{fade(2.3, 0.2)}100%</text>')
scene("signal", f"""
{place(60, 160, 1.0, handset(s8_screen, "s8"))}
{pop(230, 500, check, 2.4)}
{place(700, 520, 0.95, gauge(2.4))}
{badge(700, 760, "STRONG SIGNAL", 3.0)}
{appear(label(220, 900, "Watched to the end", 46), 2.4)}
""")

# 9. Every like, share and replay teaches it more, then it picks your next video ----------------------------
up_path = "M330 470 Q470 260 640 300"
down_path = "M760 500 Q560 700 250 560"
tokens = [heart(0, 0, 1.4, RED), share_arrow(0, 0, 1.3, "#fff"), replay_arrow(0, 0, 1.2, "#3ddc84")]
scene("learn", f"""
{place(70, 230, 0.85, tiktok_phone("s9", hold=1.1, liked_at=0.4))}
{place(560, 170, 1.0, engine("-14 6;-10 10;-16 4;-14 6"))}
{''.join(fly(tokens[i % 3], up_path, 0.3 + i * 0.4, 1.3) for i in range(6))}
{''.join(fly(mini_card(i, 80, 120), down_path, 1.2 + i * 0.9, 1.5) for i in range(3))}
<path d="{up_path}" class="nf sw" stroke-width="4" stroke-dasharray="6 14" opacity="0.35"/>
<path d="{down_path}" class="nf sw" stroke-width="4" stroke-dasharray="6 14" opacity="0.35"/>
{appear(label(740, 120, "Likes, shares, replays", 44, "fa2"), 0.5)}
{appear(label(560, 860, "Your next video", 44), 1.4)}
""")

# 10. Europe's tech chief called the app a slot machine: every swipe pulls the lever ------------------------
S10 = 2.4
scene("slot", f"""
{place(300, 120, 1.08, slot(S10))}
{place(40, 380, 0.5, tiktok_phone("s10", hold=S10 * 0.8, swipe=S10 * 0.2))}
<g>{thumb_swipe(1, S10 * 0.8, S10 * 0.2, dy=-90)}{place(180, 640, 0.45, thumb())}</g>
{appear(label(560, 950, "A slot machine in your pocket", 46, "fa2"), 0.6)}
""")

# 11. About fifteen percent of minors on TikTok spend over four hours a day there --------------------------
scene("hours", f"""
{place(290, 300, 1.0, wall_clock(180, spin=False, hours=4, begin=0.3, dur=2.0))}
{appear('<text x="730" y="290" font-size="104" text-anchor="middle" class="display fa2">4+ HOURS</text>', 1.0)}
{appear(label(730, 360, "a day, for 15% of minors", 40), 1.5)}
{place(250, 930, 0.62, bed_person())}
""")

# 12. Now TikTok must plan to limit the scroll, add real breaks, and keep kids off at night -----------------
circ12 = 2 * math.pi * 80
break_screen = f"""<rect width="{SW}" height="{SH}" fill="url(#cbreak)"/>
<g transform="translate(158 250)"><circle r="80" fill="none" stroke="#fff" stroke-opacity="0.2" stroke-width="14"/>
<circle r="80" class="nf sa" stroke-width="14" stroke-linecap="round" stroke-dasharray="{circ12:.1f}" stroke-dashoffset="{circ12:.1f}" transform="rotate(-90)">
<animate attributeName="stroke-dashoffset" from="{circ12:.1f}" to="0" begin="0.4s" dur="3s" fill="freeze"/></circle>
<rect x="-26" y="-34" width="18" height="68" rx="6" fill="#fff"/><rect x="8" y="-34" width="18" height="68" rx="6" fill="#fff"/></g>
<text x="158" y="410" font-size="32" font-weight="700" text-anchor="middle" fill="#fff">Time for a break</text>
<rect x="68" y="440" width="180" height="11" rx="5.5" fill="#fff" opacity="0.5"/>
<rect x="88" y="462" width="140" height="11" rx="5.5" fill="#fff" opacity="0.35"/>
<rect x="68" y="520" width="180" height="58" rx="29" class="fa"/>"""
lock = ('<path d="M-30 -8 v-24 a30 30 0 0 1 60 0 v24" fill="none" stroke="#ffd400" stroke-width="13"/>'
        '<rect x="-46" y="-12" width="92" height="72" rx="14" fill="#ffd400"/><circle cx="0" cy="18" r="10" fill="#7a5a00"/>')
scene("changes", f"""
{place(120, 150, 1.0, handset(break_screen, "s12"))}
{place(640, 190, 1.05, window_night())}
{pop(890, 470, lock, 1.4)}
{appear(label(770, 580, "No kids at night", 46, "fa2"), 1.4)}
{badge(500, 920, "PLAN DUE MAY 31", 2.2)}
""")

# 13. Payoff: the feed isn't endless by accident; it learns from every second you watch -------------------
def person_phone() -> str:
    """A standing person holding a phone up; (0,0) = feet centre, about 520 tall, facing right."""
    return f"""{shadow(0, 8, 120, 16)}
<rect x="-52" y="-230" width="42" height="236" rx="20" fill="#2b3550"/>
<rect x="10" y="-230" width="42" height="236" rx="20" fill="#2b3550"/>
<path d="M-82 -230 q0 -150 82 -158 q82 8 82 158 z" class="fa2"/>
<path d="M-60 -350 q-40 60 -40 130" fill="none" stroke="{SKIN}" stroke-width="30" stroke-linecap="round"/>
<path d="M58 -350 q66 30 66 -60" fill="none" stroke="{SKIN}" stroke-width="30" stroke-linecap="round"/>
<rect x="-16" y="-410" width="32" height="34" rx="10" fill="{SKIN2}"/>
<circle cx="0" cy="-458" r="64" fill="{SKIN}"/>
<path d="M-64 -470 q4 -66 70 -64 q56 2 62 56 q-38 -26 -132 8 z" fill="{HAIR}"/>
<circle cx="34" cy="-458" r="8" fill="#1a1a1a"/>
<g transform="translate(98 -520) rotate(10)"><rect x="0" y="0" width="60" height="110" rx="12" fill="#1c1c24" stroke="#666" stroke-width="3"/>
<rect x="5" y="7" width="50" height="96" rx="8" fill="#8f6bff"><animate attributeName="fill" values="#8f6bff;#ff7a3d;#3fb4ff;#f107a3;#8f6bff" dur="2.4s" repeatCount="indefinite"/></rect></g>"""


loop_up = "M330 380 Q470 160 640 290"
loop_down = "M720 600 Q560 760 340 470"
scene("payoff", f"""
{place(220, 880, 1.0, person_phone())}
{place(570, 290, 1.0, engine("-24 4;-20 8;-26 2;-24 4"))}
<path d="{loop_up}" class="nf sa" stroke-width="8" stroke-dasharray="12 16" opacity="0.7"><animate attributeName="stroke-dashoffset" from="0" to="-56" dur="0.7s" repeatCount="indefinite"/></path>
<path d="{loop_down}" class="nf sa2" stroke-width="8" stroke-dasharray="12 16" opacity="0.7"><animate attributeName="stroke-dashoffset" from="0" to="-56" dur="0.7s" repeatCount="indefinite"/></path>
{''.join(fly(heart(0, 0, 1.1, RED), loop_up, i * 0.45, 1.3) for i in range(5))}
{''.join(fly(mini_card(i, 60, 90), loop_down, 0.2 + i * 0.6, 1.6) for i in range(4))}
{appear(label(500, 960, "Learning every second", 50, "fa2"), 1.0)}
""")
