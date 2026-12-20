"""Illustrations for the 'openai-astra-hidden-pin' video. Run:  python tools/art_openai_astra_hidden_pin.py

Objects (the back of a phone held in a hand while the other thumb types, a keypad, a laptop with its
webcam, clip cards, a film strip, a shredded page, a video player with its sound track) are drawn once in
their own coordinates and placed with place(), so every scene can reuse them at any size.
"""
import random

from artlib import appear, badge, bob, draw, fade, label, pop, save, shadow

SLUG = "openai-astra-hidden-pin"
RED = "#ff4d4d"
GREEN = "#3ddc84"
SKIN = "#f2c6a0"
SKIN_LINE = "#c98f66"
SLEEVE = "#3a3f5c"
SLEEVE2 = "#5a2a3a"

EXTRA_DEFS = """<defs>
<linearGradient id="backglass" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#5a5f70"/><stop offset="0.55" stop-color="#2c2f3a"/><stop offset="1" stop-color="#16171d"/></linearGradient>
<linearGradient id="room" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#3a2a30"/><stop offset="1" stop-color="#140c10"/></linearGradient>
<linearGradient id="lid" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#d9dbe3"/><stop offset="1" stop-color="#9a9cab"/></linearGradient>
<linearGradient id="fur" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#d9a066"/><stop offset="1" stop-color="#9c6a3a"/></linearGradient>
<radialGradient id="lens" cx="0.4" cy="0.35" r="0.7"><stop offset="0" stop-color="#5a6a9a"/><stop offset="0.5" stop-color="#151827"/><stop offset="1" stop-color="#05060a"/></radialGradient>
</defs>"""

PW, PH = 280, 560          # phone size in its own coordinates
CYCLE = 3.2                # one PIN typed per cycle
PIN = (1, 9, 7, 3)


def place(x: float, y: float, s: float, inner: str) -> str:
    return f'<g transform="translate({x} {y}) scale({s})">{inner}</g>'


def key_pos(d: int) -> tuple[int, int]:
    """(column, row) of a digit on a phone keypad."""
    if d == 0:
        return 1, 3
    return (d - 1) % 3, (d - 1) // 3


def thumb_offset(d: int) -> tuple[float, float]:
    """Where the typing hand sits (dx, dy) when its thumb presses digit d (the thumb is behind the phone)."""
    c, r = key_pos(d)
    return -46 + c * 30, -150 + r * 80


def tap_anim(digits=PIN, begin: float = 0) -> str:
    """animateTransform that moves the typing hand from key to key, one PIN per CYCLE."""
    vals, times = [], []
    n = len(digits)
    for i, d in enumerate(digits):
        dx, dy = thumb_offset(d)
        t0 = i / n
        vals += [f"{dx} {dy}", f"{dx} {dy}"]
        times += [t0, t0 + 0.7 / n]
    vals.append(vals[0])
    times.append(1)
    return (f'<animateTransform attributeName="transform" type="translate" values="{";".join(vals)}" '
            f'keyTimes="{";".join(f"{t:.3f}" for t in times)}" calcMode="spline" '
            f'keySplines="{";".join(["0.4 0 0.2 1"] * (len(vals) - 1))}" begin="{begin}s" dur="{CYCLE}s" repeatCount="indefinite"/>')


def flash_times(i: int, n: int = 4) -> str:
    """opacity animation that flashes at the moment key i of n is pressed in every cycle."""
    t = i / n + 0.08 / n
    return (f'<animate attributeName="opacity" values="0;0;1;0;0" keyTimes="0;{t:.3f};{t + 0.03:.3f};{t + 0.16:.3f};1" '
            f'dur="{CYCLE}s" repeatCount="indefinite"/>')


# --- objects ------------------------------------------------------------------------------------

def phone_back(w: float = PW, h: float = PH) -> str:
    """The back of a phone at (0,0) top-left: glass back, camera bump, flash, a highlight."""
    r = w * 0.14
    return (f'<rect x="0" y="0" width="{w}" height="{h}" rx="{r}" fill="#1a1b22" stroke="#fff" stroke-opacity="0.35" stroke-width="4"/>'
            f'<rect x="7" y="7" width="{w - 14}" height="{h - 14}" rx="{r - 6}" fill="url(#backglass)"/>'
            f'<rect x="22" y="22" width="{w * 0.46:.0f}" height="{w * 0.46:.0f}" rx="{w * 0.1:.0f}" fill="#20222b" stroke="#fff" stroke-opacity="0.25" stroke-width="3"/>'
            f'<circle cx="{22 + w * 0.13:.0f}" cy="{22 + w * 0.13:.0f}" r="{w * 0.085:.0f}" fill="url(#lens)" stroke="#8c8c9a" stroke-width="4"/>'
            f'<circle cx="{22 + w * 0.13:.0f}" cy="{22 + w * 0.33:.0f}" r="{w * 0.085:.0f}" fill="url(#lens)" stroke="#8c8c9a" stroke-width="4"/>'
            f'<circle cx="{22 + w * 0.34:.0f}" cy="{22 + w * 0.13:.0f}" r="{w * 0.04:.0f}" fill="#fff6d0"/>'
            f'<path d="M{w * 0.62:.0f} 30 L{w - 30:.0f} 30 L{w * 0.3:.0f} {h - 40:.0f} L{w * 0.12:.0f} {h - 40:.0f} Z" fill="#fff" opacity="0.06"/>')


def held_phone(uid: str, tapping: bool = True, track: bool = False, still: int | None = None, w: float = PW, h: float = PH) -> str:
    """The phone seen from behind, held by a left hand while a right thumb types on the hidden screen.
    (0,0) = phone top-left. Extents about x -130..390, y 0..700. `still` freezes the typing hand on a digit."""
    # right hand: mostly behind the phone; the thumb's knuckle and the fist peek out on the right
    fist = (f'<rect x="{w - 70}" y="250" width="170" height="190" rx="70" fill="{SKIN}" stroke="{SKIN_LINE}" stroke-width="4"/>'
            + "".join(f'<path d="M{w + 40} {290 + k * 42} q50 0 52 20" fill="none" stroke="{SKIN_LINE}" stroke-width="4" stroke-linecap="round"/>' for k in range(3))
            + f'<path d="M{w + 20} 300 Q{w + 10} 220 {w - 40} 190" fill="none" stroke="{SKIN_LINE}" stroke-width="66" stroke-linecap="round"/>'
            f'<path d="M{w + 20} 300 Q{w + 10} 220 {w - 40} 190" fill="none" stroke="{SKIN}" stroke-width="58" stroke-linecap="round"/>'
            f'<rect x="{w - 60}" y="420" width="190" height="130" rx="26" fill="{SLEEVE2}"/>'
            f'<rect x="{w - 60}" y="420" width="190" height="30" rx="12" fill="#3e1c28"/>')
    sound = (f'<g transform="translate({w + 40} 190)">'
             + "".join(f'<path d="M{18 + k * 18} -30 q16 30 0 60" fill="none" class="sa2" stroke-width="6" stroke-linecap="round" opacity="{1 - k * 0.25}"/>' for k in range(3))
             + '</g>')
    dots = ""
    if track:
        pts = [(w - 40, 190), (w + 10, 250), (w + 60, 290), (w + 60, 360), (w + 20, 420)]
        dots = (f'<polyline points="{" ".join(f"{x},{y}" for x, y in pts)}" fill="none" class="sa" stroke-width="5" stroke-dasharray="10 8"/>'
                + "".join(f'<circle cx="{x}" cy="{y}" r="13" class="fa" stroke="#fff" stroke-width="4"/>' for x, y in pts))
    if still is not None:
        dx, dy = thumb_offset(still)
        right = f'<g transform="translate({dx} {dy})">{fist}{dots}</g>'
    else:
        anim = tap_anim() if tapping else ""
        flash = "".join(f'<g opacity="0">{flash_times(i)}{sound}</g>' for i in range(4)) if tapping else ""
        right = f'<g>{anim}{fist}{dots}{flash}</g>'
    # left hand: palm on the left, four fingers wrapped onto the back
    fingers = "".join(
        f'<rect x="-34" y="{300 + k * 56}" width="{118 - abs(k - 1.5) * 18:.0f}" height="48" rx="24" fill="{SKIN}" stroke="{SKIN_LINE}" stroke-width="4"/>'
        f'<rect x="{62 - abs(k - 1.5) * 18:.0f}" y="{310 + k * 56}" width="16" height="28" rx="7" fill="#f8dcc4"/>'
        for k in range(4))
    left = (f'<rect x="-130" y="270" width="150" height="300" rx="66" fill="{SKIN}" stroke="{SKIN_LINE}" stroke-width="4"/>'
            f'<rect x="-136" y="540" width="160" height="160" rx="24" fill="{SLEEVE}"/>'
            f'<rect x="-136" y="540" width="160" height="34" rx="12" fill="#2b2f45"/>'
            f'{fingers}')
    return (f'{shadow(w / 2 + 20, 720, 300, 24, 0.45)}<g>{right}</g>{phone_back(w, h)}{left}')


def keypad(uid: str, ghost: bool = False, lit: tuple = ()) -> str:
    """A phone keypad at (0,0) top-left, 3x4 keys, 330 x 440."""
    out = []
    for d in (1, 2, 3, 4, 5, 6, 7, 8, 9, 0):
        c, r = key_pos(d)
        x, y = 55 + c * 110, 55 + r * 110
        if ghost:
            out.append(f'<circle cx="{x}" cy="{y}" r="44" fill="none" stroke="#fff" stroke-width="4" stroke-dasharray="8 8" opacity="0.7"/>'
                       f'<text x="{x}" y="{y + 18}" font-size="50" text-anchor="middle" opacity="0.7">{d}</text>')
        else:
            out.append(f'<circle cx="{x}" cy="{y}" r="44" fill="#fff" fill-opacity="0.12" stroke="#fff" stroke-opacity="0.35" stroke-width="3"/>'
                       f'<text x="{x}" y="{y + 18}" font-size="50" text-anchor="middle">{d}</text>')
    return "".join(out)


def key_xy(d: int) -> tuple[int, int]:
    c, r = key_pos(d)
    return 55 + c * 110, 55 + r * 110


def laptop(screen: str, w: float = 640, h: float = 400) -> str:
    """A laptop at (0,0) = lid top-left; `screen` drawn in screen coordinates (w-40 x h-40). The webcam glows."""
    return (f'{shadow(w / 2, h + 70, w * 0.6, 22)}'
            f'<rect x="0" y="0" width="{w}" height="{h}" rx="24" fill="url(#lid)"/>'
            f'<rect x="20" y="20" width="{w - 40}" height="{h - 40}" rx="10" fill="#050507"/>'
            f'<clipPath id="lap"><rect x="20" y="20" width="{w - 40}" height="{h - 40}" rx="10"/></clipPath>'
            f'<g clip-path="url(#lap)"><g transform="translate(20 20)">{screen}</g></g>'
            f'<circle cx="{w / 2}" cy="10" r="6" fill="#0a0a10"/>'
            f'<circle cx="{w / 2 + 16}" cy="10" r="4" fill="{GREEN}"><animate attributeName="opacity" values="1;0.3;1" dur="1.2s" repeatCount="indefinite"/></circle>'
            f'<path d="M-50 {h} L{w + 50} {h} L{w + 80} {h + 44} L-80 {h + 44} Z" fill="url(#steel)"/>'
            f'<rect x="{w / 2 - 70}" y="{h + 4}" width="140" height="12" rx="6" fill="#9a9cab"/>')


def rec_pill(x: float, y: float, s: float = 1.0) -> str:
    return (f'<g transform="translate({x} {y}) scale({s})"><rect x="0" y="0" width="120" height="48" rx="24" fill="{RED}"/>'
            f'<circle cx="26" cy="24" r="10" fill="#fff"><animate attributeName="opacity" values="1;0.2;1" dur="1s" repeatCount="indefinite"/></circle>'
            f'<text x="48" y="36" font-size="30" font-weight="700" style="fill:#fff">REC</text></g>')


def room_view(uid: str, w: float, h: float, s: float, still: int | None = None, track: bool = False) -> str:
    """What the webcam sees: a dark room and the held phone (back facing the camera), w x h."""
    pw = 520 * s
    x = (w - pw) / 2 + 130 * s
    y = h * 0.5 - 360 * s
    return (f'<rect x="0" y="0" width="{w}" height="{h}" fill="url(#room)"/>'
            f'<circle cx="{w * 0.5}" cy="{h * 0.45}" r="{w * 0.4}" class="fa" opacity="0.08" filter="url(#soft)"/>'
            + place(x, y, s, held_phone(uid, still=still, track=track)))


def clip_card(uid: str, w: float = 160, h: float = 220, still: int = 1) -> str:
    """One recorded clip: a little video frame with the held phone and a play mark, (0,0) top-left."""
    return (f'<rect x="-6" y="-6" width="{w + 12}" height="{h + 12}" rx="20" fill="#fff" fill-opacity="0.15"/>'
            f'<clipPath id="{uid}"><rect x="0" y="0" width="{w}" height="{h}" rx="14"/></clipPath>'
            f'<g clip-path="url(#{uid})">{room_view(uid, w, h, 0.27, still=still)}</g>'
            f'<rect x="0" y="0" width="{w}" height="{h}" rx="14" fill="none" stroke="#fff" stroke-opacity="0.4" stroke-width="3"/>')


def page(uid: str) -> str:
    """A printed page with a dog photo, 360 x 480 at (0,0)."""
    rows = "".join(f'<rect x="34" y="{300 + k * 30}" width="{290 - (k * 61) % 120}" height="12" rx="5" fill="#3a3122" opacity="0.65"/>'
                   for k in range(6))
    dog = ('<rect x="34" y="34" width="292" height="230" rx="10" fill="#8fc6e8"/>'
           '<rect x="34" y="200" width="292" height="64" fill="#6aa85a"/>'
           '<ellipse cx="180" cy="160" rx="78" ry="70" fill="url(#fur)"/>'
           '<ellipse cx="112" cy="140" rx="26" ry="52" fill="#7a4e26" transform="rotate(18 112 140)"/>'
           '<ellipse cx="248" cy="140" rx="26" ry="52" fill="#7a4e26" transform="rotate(-18 248 140)"/>'
           '<ellipse cx="180" cy="196" rx="40" ry="28" fill="#f2dcc0"/>'
           '<circle cx="152" cy="146" r="9" fill="#1a1010"/><circle cx="208" cy="146" r="9" fill="#1a1010"/>'
           '<ellipse cx="180" cy="184" rx="14" ry="10" fill="#1a1010"/>'
           '<path d="M180 194 v12 M166 210 q14 10 28 0" stroke="#1a1010" stroke-width="5" fill="none" stroke-linecap="round"/>')
    return f'<rect x="0" y="0" width="360" height="480" rx="8" fill="url(#paper)"/>{dog}{rows}'


def scene(name: str, body: str) -> None:
    save(SLUG, name, EXTRA_DEFS + body)


CHECK = f'<circle r="34" fill="{GREEN}"/><path d="M-15 0 l10 12 l20 -24" fill="none" stroke="#fff" stroke-width="9" stroke-linecap="round" stroke-linejoin="round"/>'
CROSS = f'<circle r="34" fill="{RED}"/><path d="M-14 -14 L14 14 M14 -14 L-14 14" stroke="#fff" stroke-width="9" stroke-linecap="round"/>'


def scan_bar(x: float, y0: float, y1: float, w: float, dur: float = 2.2) -> str:
    return (f'<rect x="{x}" y="{y0}" width="{w}" height="10" rx="5" class="fa" opacity="0.85" filter="url(#glow)">'
            f'<animate attributeName="y" values="{y0};{y1};{y0}" dur="{dur}s" repeatCount="indefinite"/></rect>')


def corners(x0: float, y0: float, x1: float, y1: float, arm: float = 60, cls: str = "sa", width: float = 10) -> str:
    d = (f"M{x0} {y0 + arm} V{y0} H{x0 + arm} M{x1 - arm} {y0} H{x1} V{y0 + arm} "
         f"M{x1} {y1 - arm} V{y1} H{x1 - arm} M{x0 + arm} {y1} H{x0} V{y1 - arm}")
    return f'<path d="{d}" fill="none" class="{cls}" stroke-width="{width}" stroke-linecap="round" stroke-linejoin="round"/>'


# 1. Hook: OpenAI's new AI guessed phone PINs it never saw ----------------------------------------
def pin_boxes() -> str:
    out = []
    for i, d in enumerate(PIN):
        x, y = 600 + (i % 2) * 185, 300 + (i // 2) * 185
        out.append(f'<rect x="{x}" y="{y}" width="160" height="160" rx="26" fill="#fff" fill-opacity="0.1" stroke="#fff" stroke-opacity="0.4" stroke-width="4"/>'
                   f'<rect x="{x}" y="{y}" width="160" height="160" rx="26" fill="none" class="sa2" stroke-width="10" opacity="0">{flash_times(i)}</rect>'
                   f'<text x="{x + 80}" y="{y + 118}" font-size="120" text-anchor="middle" class="display fa2">{d}</text>')
    return "".join(out)


scene("hook", f"""
{place(175, 195, 0.88, held_phone("hk"))}
{corners(40, 190, 560, 850, 70, "sa", 9)}
<defs><clipPath id="hkc"><rect x="40" y="190" width="520" height="660"/></clipPath></defs>
<g clip-path="url(#hkc)">{scan_bar(40, 200, 830, 520, 2.4)}</g>
{pin_boxes()}
<text x="500" y="130" font-size="120" text-anchor="middle" class="display fw">OPENAI'S AI</text>
<g transform="translate(500 935)"><rect x="-320" y="-52" width="640" height="104" rx="22" class="fa"/>
  <text x="0" y="19" font-size="54" font-weight="700" text-anchor="middle" style="fill:#0a0a0a">GUESSED A HIDDEN PIN</text></g>
""")


def waves_up(cx: float, cy: float) -> str:
    return "".join(
        f'<path d="M{cx - 30 - k * 30} {cy - 20 - k * 22} q{30 + k * 30} {-24 - k * 10} {60 + k * 60} 0" fill="none" class="sa" stroke-width="6" stroke-linecap="round" opacity="0">'
        f'<animate attributeName="opacity" values="0;0.9;0" begin="{k * 0.35:.2f}s" dur="1.2s" repeatCount="indefinite"/></path>' for k in range(3))


scene("webcam", f"""
{place(180, 300, 1.0, laptop(room_view("wc", 600, 360, 0.42)))}
{rec_pill(228, 346, 1.0)}
{waves_up(500, 300)}
{appear(label(500, 140, "Screen facing away", 60, "fa2"), 0.5)}
{appear(label(500, 860, "Only the back and a hand", 52), 1.1)}
""")

# 3. Four times out of five, the right code was in its top ten ------------------------------------
ranks = ["#1", "#3", None, "#4", "#8"]
cards = []
for i, rk in enumerate(ranks):
    x = 40 + i * 188
    cards.append(f'<g transform="translate({x} 280)">{clip_card(f"cc{i}", 160, 230, PIN[i % 4])}</g>')
    mark = CHECK if rk else CROSS
    cards.append(pop(x + 80, 600, mark, 0.4 + i * 0.3))
    if rk:
        cards.append(appear(label(x + 80, 690, rk, 50, "fa2"), 0.5 + i * 0.3))
scene("score", f"""
{''.join(cards)}
{appear(label(500, 190, "Right code in the top 10", 54), 0.2)}
{badge(500, 840, "4 OUT OF 5", 2.0)}
""")

# 4. So how do you read a hidden screen? ---------------------------------------------------------
scene("question", f"""
<g transform="translate(500 520)"><g>
  <animateTransform attributeName="transform" type="rotate" values="-4;4;-4" dur="3s" repeatCount="indefinite"/>
  {shadow(0, 360, 200, 22)}
  <g transform="translate({-PW * 0.6} {-PH * 0.6}) scale(1.2)">{phone_back()}
    <g transform="translate(-25 70)" opacity="0.0"><animate attributeName="opacity" values="0;0.45;0.1;0.5;0" dur="2.2s" repeatCount="indefinite"/>{keypad("q", ghost=True)}</g>
  </g>
</g></g>
{pop(800, 230, '<circle r="95" class="fa"/><text y="58" font-size="170" font-weight="700" text-anchor="middle" style="fill:#0a0a0a">?</text>', 0.6)}
{appear(label(220, 200, "Hidden", 64, "fa2"), 0.3)}
""")

# 5. Watch the hand instead ------------------------------------------------------------------------
scene("hand", f"""
<defs><clipPath id="hz"><rect x="80" y="110" width="840" height="760" rx="40"/></clipPath></defs>
<rect x="80" y="110" width="840" height="760" rx="40" fill="url(#room)"/>
<g clip-path="url(#hz)">{place(150, 150, 1.45, held_phone("hz", track=True))}</g>
<rect x="80" y="110" width="840" height="760" rx="40" fill="none" stroke="#fff" stroke-opacity="0.35" stroke-width="5"/>
{corners(430, 240, 860, 720, 60, "sa2", 8)}
{appear(label(500, 945, "Watch the hand", 64, "fa2"), 0.4)}
""")

# 6. Each digit sits somewhere else, so every code moves your hand differently --------------------
def code_path(code: tuple, x0: float, y0: float, cls: str, begin: float, uid: str) -> str:
    pts = [key_xy(d) for d in code]
    d = "M" + " L".join(f"{x0 + x} {y0 + y}" for x, y in pts)
    lit = "".join(
        f'<circle cx="{x0 + x}" cy="{y0 + y}" r="44" class="{cls.replace("s", "f", 1)}" opacity="0">{fade(begin + k * 0.35, 0.2, 0.55)}</circle>'
        for k, (x, y) in enumerate(pts))
    tip = (f'<circle r="22" fill="{SKIN}" stroke="{SKIN_LINE}" stroke-width="5" opacity="0">'
           f'<set attributeName="opacity" to="1" begin="{begin}s"/>'
           f'<animateMotion path="{d}" begin="{begin}s" dur="2.4s" repeatCount="indefinite"/></circle>')
    return lit + draw(d, begin, 1.1, f"nf {cls}", 12) + tip


scene("paths", f"""
<g transform="translate(90 220)">{keypad("pa")}</g>
<g transform="translate(580 220)">{keypad("pb")}</g>
{code_path((1, 9, 7, 3), 90, 220, "sa", 0.3, "a")}
{code_path((2, 5, 8, 0), 580, 220, "sa2", 1.0, "b")}
{appear('<text x="255" y="790" font-size="80" text-anchor="middle" class="display fa">1 9 7 3</text>', 0.3)}
{appear('<text x="745" y="790" font-size="80" text-anchor="middle" class="display fa2">2 5 8 0</text>', 1.0)}
""")

# 7. The model, GPT-6.3 Astra, tracks motion frame by frame --------------------------------------
frames = []
tips = []
for i, d in enumerate(PIN):
    x = 50 + i * 230
    frames.append(f'<g transform="translate({x} 330)">{clip_card(f"fr{i}", 210, 280, d)}</g>')
    dx, dy = thumb_offset(d)
    # thumb knuckle in the card: room_view puts the phone at ((w-520s)/2+130s, h/2-360s), s=0.27
    s = 0.27
    px, py = (210 - 520 * s) / 2 + 130 * s, 280 / 2 - 360 * s
    tips.append((x + px + (PW + 20 + dx) * s, 330 + py + (300 + dy) * s))
holes = "".join(f'<rect x="{40 + k * 52}" y="{y}" width="26" height="18" rx="4" fill="#000" opacity="0.7"/>'
                for k in range(18) for y in (292, 628))
track_d = "M" + " L".join(f"{x:.0f} {y:.0f}" for x, y in tips)
scene("frames", f"""
<rect x="30" y="280" width="940" height="380" rx="16" fill="#1d1d24" stroke="#fff" stroke-opacity="0.2" stroke-width="3"/>
{holes}
{''.join(frames)}
{draw(track_d, 0.6, 1.6, "nf sa", 8)}
{''.join(pop(x, y, '<circle r="16" class="fa" stroke="#fff" stroke-width="4"/>', 0.6 + k * 0.45) for k, (x, y) in enumerate(tips))}
<rect x="44" y="318" width="232" height="304" rx="18" fill="none" class="sa2" stroke-width="8">
  <animate attributeName="x" values="44;274;504;734;44" keyTimes="0;0.25;0.5;0.75;1" calcMode="discrete" dur="2.4s" repeatCount="indefinite"/></rect>
<text x="500" y="180" font-size="104" text-anchor="middle" class="display fw">GPT-6.3 ASTRA</text>
{appear(label(500, 790, "Frame by frame", 56, "fa2"), 0.8)}
""")

# 8. It even rebuilt four shredded documents from a single photo ----------------------------------
random.seed(4)
strips = []
for k in range(8):
    sx = k * 45
    ox, oy, rot = random.randint(-150, 150), random.randint(-180, 200), random.randint(-35, 35)
    b = 0.5 + k * 0.14
    strips.append(
        f'<clipPath id="st{k}"><rect x="{sx}" y="0" width="45" height="480"/></clipPath>'
        f'<g transform="translate({ox} {oy}) rotate({rot} {sx + 22} 240)">'
        f'<animateTransform attributeName="transform" type="translate" from="{ox} {oy}" to="0 0" begin="{b:.2f}s" dur="0.6s" fill="freeze"/>'
        f'<g><animateTransform attributeName="transform" type="rotate" from="{rot} {sx + 22} 240" to="0 {sx + 22} 240" begin="{b:.2f}s" dur="0.6s" fill="freeze"/>'
        f'<g clip-path="url(#st{k})">{page("pg")}</g>'
        f'<rect x="{sx}" y="0" width="45" height="480" fill="none" stroke="#000" stroke-opacity="0.25" stroke-width="2"/></g></g>')
cam = ('<rect x="-70" y="-44" width="140" height="96" rx="18" fill="url(#metal)" stroke="#fff" stroke-opacity="0.35" stroke-width="3"/>'
       '<rect x="-30" y="-60" width="60" height="22" rx="6" fill="url(#metal)"/>'
       '<circle cx="0" cy="4" r="32" fill="url(#lens)" stroke="#8c8c9a" stroke-width="5"/>'
       '<circle cx="44" cy="-26" r="7" fill="#fff6d0"/>')
scene("shred", f"""
{shadow(500, 760, 230, 22)}
<g transform="translate(320 250)">{''.join(strips)}</g>
{pop(150, 170, cam, 0.2)}
<circle cx="150" cy="174" r="40" fill="#fff" opacity="0"><animate attributeName="opacity" values="0;0.9;0" begin="0.35s" dur="0.35s" fill="freeze"/></circle>
{appear(label(500, 870, "4 documents, 1 photo", 58, "fa2"), 1.8)}
""")

# 9. It was a tiny test, just five clips, all with sound -------------------------------------------
random.seed(9)
bars = []
for k in range(60):
    x = 230 + k * 11
    t = (k / 60)
    spike = any(abs(t - (i / 4 + 0.02)) < 0.012 for i in range(4))
    h = random.randint(70, 95) if spike else random.randint(6, 26)
    bars.append(f'<rect x="{x}" y="{720 - h / 2:.0f}" width="7" height="{h}" rx="3" class="{"fa2" if spike else "fa"}" opacity="{1 if spike else 0.6}"/>')
speaker = ('<path d="M-40 -22 H-14 L18 -50 V50 L-14 22 H-40 Z" fill="#fff"/>'
           + "".join(f'<path d="M{34 + k * 20} -28 q18 28 0 56" fill="none" stroke="#fff" stroke-width="6" stroke-linecap="round">'
                     f'<animate attributeName="opacity" values="0.2;1;0.2" begin="{k * 0.2:.1f}s" dur="0.8s" repeatCount="indefinite"/></path>' for k in range(2)))
scene("sound", f"""
<defs><clipPath id="vp"><rect x="150" y="120" width="700" height="440" rx="28"/></clipPath></defs>
{shadow(500, 600, 380, 20)}
<rect x="138" y="108" width="724" height="464" rx="36" fill="#26262e"/>
<g clip-path="url(#vp)"><g transform="translate(150 120)">{room_view("sv", 700, 440, 0.55)}</g></g>
<rect x="150" y="530" width="700" height="10" fill="#fff" opacity="0.2"/>
<rect x="150" y="530" width="0" height="10" class="fa"><animate attributeName="width" from="0" to="700" dur="{CYCLE}s" repeatCount="indefinite"/></rect>
<rect x="210" y="650" width="680" height="140" rx="20" fill="#fff" fill-opacity="0.07"/>
{''.join(bars)}
<rect x="226" y="656" width="5" height="128" fill="#fff"><animate attributeName="x" from="226" to="890" dur="{CYCLE}s" repeatCount="indefinite"/></rect>
{place(120, 720, 0.9, speaker)}
{badge(500, 900, "ONLY 5 CLIPS", 1.0, "fa2")}
""")

# 10. So hiding your screen isn't enough. Pause the camera before you unlock -----------------------
pause_icon = ('<circle r="120" fill="#0a0a0a" fill-opacity="0.7" stroke="#fff" stroke-width="8"/>'
              '<rect x="-48" y="-60" width="34" height="120" rx="10" fill="#fff"/><rect x="14" y="-60" width="34" height="120" rx="10" fill="#fff"/>')
scene("pause", f"""
<defs><clipPath id="pz"><rect x="120" y="140" width="760" height="700" rx="30"/></clipPath></defs>
<g clip-path="url(#pz)"><g transform="translate(120 140)">{room_view("pz", 760, 700, 0.74)}</g></g>
{corners(150, 170, 850, 810, 70, "sw", 8)}
<g>{rec_pill(180, 200, 1.1)}<set attributeName="opacity" to="0" begin="1.2s"/></g>
<text x="820" y="240" font-size="40" text-anchor="end" class="fw">00:07</text>
<rect x="120" y="140" width="760" height="700" rx="30" fill="#000" opacity="0">{fade(1.2, 0.3, 0.45)}</rect>
{pop(500, 490, pause_icon, 1.2)}
{badge(500, 925, "PAUSE BEFORE YOU UNLOCK", 1.5)}
""")
