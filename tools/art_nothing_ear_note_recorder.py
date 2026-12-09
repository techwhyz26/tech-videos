"""Illustrations for the 'nothing-ear-note-recorder' video. Run:  python tools/art_nothing_ear_note_recorder.py

Objects (the tape-recorder style charging case, earbud, seated person, meeting table, phone with a
transcript, cloud, memory chip) are drawn once in their own coordinates and placed with translate+scale,
so every scene can reuse them at any size.
"""
import math

from artlib import appear, badge, bob, draw, fade, label, phone, pop, save, shadow, waves

SLUG = "nothing-ear-note-recorder"
RED = "#ff3b3b"
GREEN = "#3ddc84"
BLUE = "#4da3ff"
WOOD = "#7a5234"

CASE_W, CASE_H = 440, 300      # charging case size in its own coordinates


def place(x: float, y: float, s: float, inner: str) -> str:
    return f'<g transform="translate({x} {y}) scale({s})">{inner}</g>'


# --- objects ------------------------------------------------------------------------------------

def earbud(led: bool = False) -> str:
    """A white earbud at (0,0) = centre of the head, about 54 wide and 96 tall."""
    dot = (f'<circle cx="0" cy="52" r="5" fill="{RED}"><animate attributeName="opacity" values="1;0.2;1" '
           f'dur="0.9s" repeatCount="indefinite"/></circle>' if led else "")
    return (f'<rect x="-10" y="6" width="20" height="70" rx="10" fill="url(#steel)" stroke="#9a9aa6" stroke-width="2"/>'
            f'<rect x="-10" y="40" width="20" height="24" rx="4" fill="#d9d9e2" opacity="0.6"/>'
            f'<ellipse cx="0" cy="0" rx="28" ry="25" fill="url(#steel)" stroke="#9a9aa6" stroke-width="2"/>'
            f'<ellipse cx="-7" cy="-2" rx="13" ry="11" fill="#2a2a33"/>'
            f'<ellipse cx="9" cy="-13" rx="8" ry="4" fill="#fff" opacity="0.85"/>{dot}')


def reel(cx: float, cy: float, spin: bool, rev: bool = False) -> str:
    """A cassette-style reel window holding one earbud; it turns while recording."""
    rot = ""
    if spin:
        a, b = ("360", "0") if rev else ("0", "360")
        rot = (f'<animateTransform attributeName="transform" type="rotate" from="{a} {cx} {cy}" to="{b} {cx} {cy}" '
               f'dur="2.4s" repeatCount="indefinite"/>')
    teeth = "".join(
        f'<rect x="{cx - 7}" y="{cy - 58}" width="14" height="16" rx="3" fill="#3a3a44" '
        f'transform="rotate({k * 60} {cx} {cy})"/>' for k in range(6))
    return (f'<circle cx="{cx}" cy="{cy}" r="60" fill="#22222b" stroke="#000" stroke-opacity="0.5" stroke-width="4"/>'
            f'<g>{rot}{teeth}<g transform="translate({cx} {cy - 14}) rotate(-20) scale(0.95)">{earbud()}</g></g>')


def case(uid: str, rec: bool = False, glow: bool = False, label_buttons: bool = False) -> str:
    """The aluminium charging case at (0,0), 440x300, styled like a little tape recorder.

    Two earbuds sit in the window like tape reels. RECORD and TALK buttons stick out of the top edge,
    two microphone grilles sit at the bottom corners and an LED lights up while recording.
    """
    W, H = CASE_W, CASE_H
    led_fill = RED if rec else "#55555f"
    led_anim = '<animate attributeName="opacity" values="1;0.25;1" dur="1s" repeatCount="indefinite"/>' if rec else ""
    led_halo = (f'<circle cx="{W - 52}" cy="{H - 44}" r="26" fill="{RED}" opacity="0.5" filter="url(#soft)">{led_anim}</circle>'
                if rec else "")
    halo = (f'<rect x="-20" y="-20" width="{W + 40}" height="{H + 40}" rx="50" class="fa" opacity="0.25" filter="url(#soft)">'
            f'<animate attributeName="opacity" values="0.15;0.45;0.15" dur="1.6s" repeatCount="indefinite"/></rect>'
            if glow else "")
    grille = "".join(
        f'<circle cx="{gx + i * 14}" cy="{H - 52 + j * 14}" r="4" fill="#2a2a33"/>'
        for gx in (40, 150) for i in range(4) for j in range(2))
    tape = (f'<path d="M110 {178} L330 {178}" stroke="#4a3a2a" stroke-width="8"/>'
            f'<rect x="196" y="166" width="48" height="22" rx="6" fill="#8d8d99"/>')
    names = ""
    if label_buttons:
        names = (f'<text x="115" y="-40" font-size="34" font-weight="700" text-anchor="middle" style="fill:{RED}">RECORD</text>'
                 f'<text x="265" y="-40" font-size="34" font-weight="700" text-anchor="middle" class="fw">TALK</text>')
    return f"""{halo}
{shadow(W / 2, H + 16, W * 0.55, 22)}
<rect x="60" y="-16" width="110" height="30" rx="10" fill="{RED}"/>
<rect x="66" y="-14" width="98" height="8" rx="4" fill="#fff" opacity="0.35"/>
<rect x="210" y="-16" width="110" height="30" rx="10" fill="#c9c9d3"/>
<rect x="216" y="-14" width="98" height="8" rx="4" fill="#fff" opacity="0.5"/>
<rect x="0" y="0" width="{W}" height="{H}" rx="34" fill="url(#steel)" stroke="#fff" stroke-opacity="0.6" stroke-width="4"/>
<rect x="14" y="10" width="{W - 28}" height="12" rx="6" fill="#fff" opacity="0.6"/>
<rect x="0" y="{H - 40}" width="{W}" height="40" rx="20" fill="#000" opacity="0.08"/>
<rect x="34" y="40" width="{W - 68}" height="170" rx="24" fill="url(#screen)" stroke="#6a6a76" stroke-width="5"/>
{reel(130, 118, rec)}{reel(310, 118, rec, True)}{tape}
<rect x="40" y="46" width="{W - 80}" height="40" rx="18" fill="#fff" opacity="0.07"/>
{grille}
{led_halo}<circle cx="{W - 52}" cy="{H - 44}" r="13" fill="{led_fill}" stroke="#000" stroke-opacity="0.3" stroke-width="3">{led_anim}</circle>
{names}"""


def sitter(shirt: str = "fa2", talking: bool = False, hair: str = "#2a1d18", skin: str = "#f2c6a0",
           look: str = "right", bud: bool = False) -> str:
    """A person seen from the front-ish, from the waist up, at (0,0) = waist centre; about 330 tall."""
    flip = "" if look == "right" else ' transform="scale(-1 1)"'
    if talking:
        mouth = (f'<ellipse cx="20" cy="-232" rx="13" ry="6" fill="#7a3f30">'
                 f'<animate attributeName="ry" values="3;11;5;12;4;9;3" dur="0.7s" repeatCount="indefinite"/></ellipse>')
    else:
        mouth = '<path d="M8 -234 q14 8 26 -2" fill="none" stroke="#7a3f30" stroke-width="5" stroke-linecap="round"/>'
    ear = '<ellipse cx="-52" cy="-262" rx="13" ry="19" fill="#e8b48c"/>'
    if bud:
        ear += place(-56, -266, 0.5, earbud())
    return f"""<g{flip}>
<path d="M-100 0 q0 -170 100 -176 q100 6 100 176 z" {f'fill="{shirt}"' if shirt.startswith("#") else f'class="{shirt}"'}/>
<path d="M-50 -170 q50 26 100 0" fill="none" stroke="#000" stroke-opacity="0.2" stroke-width="8"/>
<rect x="-18" y="-214" width="36" height="40" rx="12" fill="#e8b48c"/>
<circle cx="0" cy="-266" r="66" fill="{skin}"/>
<path d="M-66 -280 q4 -66 72 -64 q56 2 60 58 q-38 -28 -132 6 z" fill="{hair}"/>
<circle cx="-18" cy="-264" r="7" fill="#1a1a1a"/><circle cx="26" cy="-264" r="7" fill="#1a1a1a"/>
{mouth}{ear}</g>"""


def table(x0: float = 40, x1: float = 960, y: float = 640) -> str:
    """A wooden meeting table seen from the side; the top surface is at y."""
    return (f'<rect x="{x0 + 50}" y="{y + 40}" width="30" height="200" fill="#4a3324"/>'
            f'<rect x="{x1 - 80}" y="{y + 40}" width="30" height="200" fill="#4a3324"/>'
            f'<path d="M{x0 + 40} {y - 50} L{x1 - 40} {y - 50} L{x1} {y} L{x0} {y} Z" fill="#8f6440"/>'
            f'<rect x="{x0}" y="{y}" width="{x1 - x0}" height="40" rx="8" fill="{WOOD}"/>'
            f'<rect x="{x0}" y="{y}" width="{x1 - x0}" height="8" rx="4" fill="#fff" opacity="0.15"/>')


def cloud(fill: str = 'fill="url(#steel)"') -> str:
    """A cloud centred at (0,0), about 360 wide."""
    return (f'<ellipse cx="0" cy="70" rx="170" ry="16" fill="#000" opacity="0.35" filter="url(#soft)"/>'
            f'<path d="M-150 60 a70 70 0 0 1 20 -136 a100 100 0 0 1 180 -30 a80 80 0 0 1 110 90 a60 60 0 0 1 -20 76 z" {fill}/>'
            f'<path d="M-110 -60 a90 90 0 0 1 150 -40" fill="none" stroke="#fff" stroke-width="10" stroke-linecap="round" opacity="0.6"/>')


def chip(text: str = "512 MB") -> str:
    """A memory chip centred at (0,0), 200x200 with pins."""
    pins = "".join(
        f'<rect x="{-80 + i * 32}" y="-118" width="14" height="24" rx="3" fill="#c9c9d3"/>'
        f'<rect x="{-80 + i * 32}" y="94" width="14" height="24" rx="3" fill="#c9c9d3"/>'
        f'<rect x="-118" y="{-80 + i * 32}" width="24" height="14" rx="3" fill="#c9c9d3"/>'
        f'<rect x="94" y="{-80 + i * 32}" width="24" height="14" rx="3" fill="#c9c9d3"/>' for i in range(6))
    return (f'{pins}<rect x="-100" y="-100" width="200" height="200" rx="18" fill="url(#metal)" stroke="#fff" stroke-opacity="0.3" stroke-width="4"/>'
            f'<circle cx="-70" cy="-70" r="9" fill="#fff" opacity="0.3"/>'
            f'<text x="0" y="16" font-size="44" font-weight="700" text-anchor="middle" class="fa">{text}</text>')


def wave_bars(x: float, y: float, n: int, cls: str = "fa", w: float = 10, gap: float = 16, hmax: float = 70,
              begin: float = 0, seed: int = 1) -> str:
    """An audio waveform made of bars centred on y, bouncing."""
    out = []
    for i in range(n):
        h = 16 + abs(math.sin(i * 1.7 + seed)) * hmax
        h2 = 16 + abs(math.cos(i * 1.3 + seed)) * hmax
        out.append(f'<rect x="{x + i * gap:.0f}" y="{y - h / 2:.0f}" width="{w}" height="{h:.0f}" rx="{w / 2}" class="{cls}">'
                   f'<animate attributeName="height" values="{h:.0f};{h2:.0f};{h:.0f}" begin="{begin + i * 0.05:.2f}s" dur="0.8s" repeatCount="indefinite"/>'
                   f'<animate attributeName="y" values="{y - h / 2:.0f};{y - h2 / 2:.0f};{y - h / 2:.0f}" begin="{begin + i * 0.05:.2f}s" dur="0.8s" repeatCount="indefinite"/></rect>')
    return "".join(out)


SPEAKERS = [("fa", 140), ("fa2", 200), (None, 170), ("fa", 110), ("fa2", 180)]


def transcript(begin: float = 0, rows: int = 5) -> str:
    """Transcript screen (276 wide): coloured speaker dots, each line typing itself in."""
    out = ['<text x="24" y="92" font-size="30" font-weight="700" class="fw">Transcript</text>']
    for i, (cls, w) in enumerate(SPEAKERS[:rows]):
        y = 130 + i * 76
        dot = f'class="{cls}"' if cls else f'fill="{BLUE}"'
        bar = f'class="{cls}"' if cls else f'fill="{BLUE}"'
        b = begin + i * 0.45
        out.append(
            f'<g opacity="0">{fade(b, 0.2)}<circle cx="40" cy="{y + 18}" r="18" {dot}/>'
            f'<rect x="70" y="{y}" width="0" height="14" rx="7" {bar} opacity="0.9">'
            f'<animate attributeName="width" from="0" to="{w}" begin="{b}s" dur="0.4s" fill="freeze"/></rect>'
            f'<rect x="70" y="{y + 24}" width="0" height="14" rx="7" fill="#fff" opacity="0.35">'
            f'<animate attributeName="width" from="0" to="{w * 0.7:.0f}" begin="{b + 0.2}s" dur="0.4s" fill="freeze"/></rect></g>')
    return "".join(out)


def summary(begin: float = 0) -> str:
    """Summary screen (276 wide): a summary card and a to-do list ticking off."""
    out = ['<text x="24" y="92" font-size="30" font-weight="700" class="fw">Summary</text>',
           '<rect x="18" y="116" width="240" height="150" rx="18" class="fa" opacity="0.18"/>']
    for i, w in enumerate((196, 170, 120)):
        out.append(f'<rect x="38" y="{142 + i * 36}" width="0" height="14" rx="7" fill="#fff" opacity="0.8">'
                   f'<animate attributeName="width" from="0" to="{w}" begin="{begin + 0.2 + i * 0.25}s" dur="0.4s" fill="freeze"/></rect>')
    out.append('<text x="24" y="320" font-size="30" font-weight="700" class="fw">To do</text>')
    for i, w in enumerate((150, 120, 170)):
        y = 350 + i * 56
        b = begin + 1.2 + i * 0.45
        out.append(
            f'<rect x="24" y="{y}" width="34" height="34" rx="8" fill="none" stroke="#fff" stroke-width="4"/>'
            f'<rect x="24" y="{y}" width="34" height="34" rx="8" fill="{GREEN}" opacity="0">{fade(b, 0.15)}</rect>'
            f'<path d="M31 {y + 17} l8 9 l13 -16" fill="none" stroke="#0a0a0a" stroke-width="5" stroke-linecap="round" '
            f'stroke-linejoin="round" opacity="0">{fade(b, 0.15)}</path>'
            f'<rect x="74" y="{y + 10}" width="{w}" height="14" rx="7" fill="#fff" opacity="0.4"/>')
    return "".join(out)


def tphone(x: float, y: float, screen: str, s: float = 1) -> str:
    return place(x, y, s, shadow(150, 575, 150, 18) + phone(0, 0, 300, 560, screen))


def dots_along(path: str, n: int = 4, dur: float = 1.6, cls: str = "fa", r: float = 12, begin: float = 0) -> str:
    """Little data packets travelling along a path."""
    return "".join(
        f'<circle r="{r}" class="{cls}" opacity="0"><animate attributeName="opacity" values="0;1;1;0" '
        f'keyTimes="0;0.1;0.9;1" begin="{begin + i * dur / n:.2f}s" dur="{dur}s" repeatCount="indefinite"/>'
        f'<animateMotion path="{path}" begin="{begin + i * dur / n:.2f}s" dur="{dur}s" repeatCount="indefinite"/></circle>'
        for i in range(n))


# 1. Earbuds that write down every meeting ----------------------------------------------------------
lines = "".join(
    f'<g opacity="0">{fade(1.0 + i * 0.35, 0.2)}<rect x="640" y="{170 + i * 70}" width="300" height="50" rx="14" '
    f'fill="url(#paper)"/><rect x="660" y="{188 + i * 70}" width="0" height="14" rx="7" fill="#33333d">'
    f'<animate attributeName="width" from="0" to="{w}" begin="{1.0 + i * 0.35}s" dur="0.4s" fill="freeze"/></rect></g>'
    for i, w in enumerate((240, 200, 250, 170)))
save(SLUG, "hero", f"""
{waves(300, 550, "sa", 3, 120, 290, 2.2, 7, 0.6)}
{place(80, 400, 1.0, case("h", rec=True))}
{bob(place(250, 230, 1.3, earbud()), 10, 3.0)}
{bob(place(380, 230, 1.3, '<g transform="scale(-1 1)">' + earbud() + '</g>'), 10, 3.0, 0.4)}
{draw("M540 520 C 590 470, 600 380, 630 300", 0.6, 0.6, "nf sa", 8)}
{lines}
{badge(500, 900, "EAR (NOTE) BY NOTHING", 1.8)}
""")

# 2. $199, and the clever part isn't in your ears ---------------------------------------------------
save(SLUG, "price", f"""
{place(130, 820, 1.25, sitter("fa2", bud=True))}
{place(540, 420, 0.95, case("p", glow=True))}
{pop(780, 250, '<circle r="120" class="fa"/><text y="30" font-size="90" font-weight="700" text-anchor="middle" style="fill:#0a0a0a">$199</text>', 0.6)}
{appear(label(750, 760, "The clever part", 46, "fa"), 1.3)}
""")

# 3. So how do tiny earbuds hear a whole room? ------------------------------------------------------
save(SLUG, "question", f"""
{place(170, 600, 0.75, sitter("fa", talking=True))}
{place(500, 560, 0.75, sitter("fa2", hair="#6b3d1f", skin="#d9a27a"))}
{place(830, 600, 0.75, sitter("#4da3ff", talking=True, look="left", hair="#111"))}
{table(30, 970, 640)}
{waves(200, 390, "sa2", 2, 30, 120, 1.6, 6)}
{waves(810, 390, "sa2", 2, 30, 120, 1.6, 6, start=0.5)}
{bob(place(440, 130, 1.5, earbud()), 8, 2.6)}
{bob(place(545, 130, 1.5, '<g transform="scale(-1 1)">' + earbud() + '</g>'), 8, 2.6, 0.3)}
{pop(690, 140, '<circle r="60" class="fa"/><text y="36" font-size="100" font-weight="700" text-anchor="middle" style="fill:#0a0a0a">?</text>', 0.8)}
""")

# 4. They don't. The charging case does the listening ------------------------------------------------
save(SLUG, "answer", f"""
{table(30, 970, 700)}
{waves(500, 520, "sa", 4, 120, 520, 2.4, 9, 0.8, start=0.6)}
{place(280, 380, 1.0, case("a", rec=True))}
<g opacity="0.35">{place(120, 610, 0.9, earbud())}{place(170, 610, 0.9, '<g transform="scale(-1 1)">' + earbud() + '</g>')}</g>
{pop(145, 505, f'<circle r="54" fill="{RED}"/><path d="M-22 -22 L22 22 M22 -22 L-22 22" stroke="#fff" stroke-width="12" stroke-linecap="round"/>', 0.4)}
{badge(500, 900, "THE CASE LISTENS", 1.4)}
""")

# 5. Shaped like a tiny aluminium tape recorder, with Record and Talk buttons -------------------------
save(SLUG, "recorder", f"""
{place(82, 230, 1.9, case("r", rec=True, label_buttons=True))}
{waves(82 + 86 * 1.9, 230 + 255 * 1.9, "sa", 2, 20, 90, 1.6, 5)}
{appear(label(500, 900, "Shaped like a tape recorder", 50), 0.8)}
""")

# 6. Press Record and a light comes on while it listens ---------------------------------------------
finger = (f'<g><animateTransform attributeName="transform" type="translate" values="0 -120;0 0;0 0;0 -40" '
          f'keyTimes="0;0.35;0.7;1" dur="1.4s" fill="freeze"/>'
          f'<rect x="-70" y="-270" width="190" height="140" rx="56" fill="#e8b48c"/>'
          f'<path d="M-40 -170 L-40 -40 q0 40 40 40 q40 0 40 -40 L40 -170 z" fill="#f2c6a0"/>'
          f'<path d="M50 -150 q30 0 30 -30" fill="none" stroke="#c99470" stroke-width="6" stroke-linecap="round"/>'
          f'<path d="M-24 -40 q0 -26 24 -26 q24 0 24 26 q0 22 -24 22 q-24 0 -24 -22 z" fill="#f7d8bd"/></g>')
save(SLUG, "press", f"""
{place(148, 360, 1.6, case("pr", rec=False))}
<g opacity="0">{fade(1.0, 0.2)}{place(148, 360, 1.6, case("pr2", rec=True))}</g>
{place(148 + 115 * 1.6, 360 - 18 * 1.6, 1.0, finger)}
{waves(148 + (CASE_W - 52) * 1.6, 360 + (CASE_H - 44) * 1.6, "sa", 3, 30, 110, 1.2, 6, start=1.0)}
{appear(f'<text x="500" y="925" font-size="50" text-anchor="middle" style="fill:{RED}">● Recording</text>', 1.2)}
""")

# 7. The dual Super Mic hears voices up to sixteen feet away ----------------------------------------
save(SLUG, "range", f"""
{place(120, 560, 0.72, sitter("fa", talking=True))}
{place(880, 560, 0.72, sitter("fa2", talking=True, look="left", hair="#6b3d1f", skin="#d9a27a"))}
{table(20, 980, 600)}
{place(410, 470, 0.42, case("rg", rec=True))}
{waves(500, 520, "sa", 3, 60, 420, 2.0, 7, 0.8)}
<g opacity="0">{fade(0.8)}
<path d="M120 700 v40 M120 720 H880 M880 700 v40" fill="none" class="sw" stroke-width="7" stroke-linecap="round"/>
</g>
{appear('<text x="500" y="810" font-size="110" text-anchor="middle" class="display fa">16 FEET</text>', 1.2)}
""")

# 8. Every word is saved inside the case, in 512 MB of memory --------------------------------------
save(SLUG, "memory", f"""
<rect x="90" y="140" width="820" height="560" rx="50" fill="url(#steel)" stroke="#fff" stroke-opacity="0.6" stroke-width="4"/>
<rect x="120" y="170" width="760" height="500" rx="34" fill="#15151b"/>
<path d="M140 290 H460" class="nf sa" stroke-width="5" stroke-dasharray="10 10" opacity="0.5"/>
{wave_bars(150, 290, 18, "fa", 10, 17, 90)}
{dots_along("M470 290 C 560 290, 560 420, 640 420", 4, 1.4, "fa", 10, 0.4)}
{pop(690, 420, chip(), 0.3)}
<path d="M200 560 h520" stroke="#3a3a44" stroke-width="6"/>
{''.join(f'<circle cx="{220 + i * 60}" cy="600" r="10" fill="#3a3a44"/>' for i in range(9))}
{appear(label(500, 880, "Saved inside the case", 50), 1.0)}
""")

# 9. Up to fifty-three hours of audio, no phone needed ----------------------------------------------
reels = ('<rect x="100" y="540" width="800" height="44" rx="22" fill="#fff" opacity="0.12"/>'
         '<rect x="100" y="540" width="44" height="44" rx="22" class="fa">'
         '<animate attributeName="width" from="44" to="800" begin="0.3s" dur="2.2s" fill="freeze"/></rect>'
         + "".join(f'<rect x="{100 + i * 100}" y="530" width="4" height="64" rx="2" fill="#fff" opacity="0.35"/>'
                   for i in range(1, 8)))
save(SLUG, "hours", f"""
{place(270, 150, 1.05, case("hr", rec=True))}
{reels}
{appear('<text x="500" y="760" font-size="170" text-anchor="middle" class="display fa">53 HOURS</text>', 1.2)}
{appear(label(500, 880, "No phone needed", 50), 1.8)}
""")

# 10. But the case never turns any of it into text ---------------------------------------------------
save(SLUG, "notext", f"""
{place(80, 420, 0.95, case("nt", rec=True))}
<rect x="600" y="180" width="340" height="230" rx="30" fill="#fff" fill-opacity="0.08" stroke="#fff" stroke-opacity="0.3" stroke-width="3"/>
{wave_bars(630, 295, 17, "fa", 10, 18, 120)}
<g opacity="0">{fade(1.0)}
<rect x="600" y="470" width="340" height="230" rx="30" fill="url(#paper)"/>
<text x="770" y="620" font-size="130" font-weight="700" text-anchor="middle" style="fill:#33333d">Abc</text>
</g>
{pop(770, 585, f'<circle r="96" fill="none" stroke="{RED}" stroke-width="18"/><line x1="-66" y1="66" x2="66" y2="-66" stroke="{RED}" stroke-width="18" stroke-linecap="round"/>', 1.5)}
{draw("M520 470 C 560 400, 560 330, 595 300", 0.3, 0.5, "nf sa", 8)}
{appear(label(500, 900, "Sound only. No words.", 50), 1.8)}
""")

# 11. The recording travels to your phone, then to the cloud ----------------------------------------
save(SLUG, "travel", f"""
{place(30, 600, 0.8, case("tv", rec=True))}
{tphone(410, 300, wave_bars(40, 260, 12, "fa", 9, 17, 80), 0.85)}
{place(800, 210, 0.85, cloud())}
{dots_along("M340 620 C 380 580, 390 560, 420 540", 3, 1.2, "fa", 12, 0.4)}
{dots_along("M680 380 C 720 330, 740 310, 770 290", 3, 1.2, "fa", 12, 1.0)}
""")

# 12. A speech model called Scribe turns it into text and labels who said what ----------------------
save(SLUG, "scribe", f"""
{place(500, 210, 0.8, cloud())}
{appear('<text x="500" y="222" font-size="44" font-weight="700" text-anchor="middle" style="fill:#22222b">Scribe</text>', 0.1)}
{dots_along("M500 290 L500 380", 3, 0.9, "fa", 10, 0.2)}
{tphone(365, 330, transcript(0.6), 0.9)}
{appear(label(500, 915, "Who said what", 50, "fa"), 2.6)}
""")

# 13. The Essential app writes a summary and pulls out your to-do list ------------------------------
save(SLUG, "summary", f"""
{bob(tphone(340, 160, summary(0.3), 1.08), 6, 3.0)}
{appear(label(500, 900, "Summary and to-do list", 50), 2.4)}
""")

# 14. On calls the earbuds record too, and a voice tells everyone recording has started -------------
call_screen = (f'<circle cx="138" cy="150" r="60" fill="{BLUE}"/><circle cx="138" cy="135" r="24" fill="#fff" opacity="0.8"/>'
               f'<path d="M100 190 q38 -40 76 0" fill="#fff" opacity="0.8"/>'
               f'<text x="138" y="260" font-size="30" text-anchor="middle" class="fw">On call</text>'
               f'<text x="138" y="300" font-size="30" text-anchor="middle" class="fa">03:12</text>'
               f'<circle cx="138" cy="440" r="40" fill="{RED}"/>'
               f'<path d="M118 440 q20 -18 40 0" fill="none" stroke="#fff" stroke-width="8" stroke-linecap="round"/>')
bubble = (f'<rect x="-210" y="-70" width="420" height="140" rx="30" fill="url(#paper)"/>'
          f'<path d="M-40 70 l-30 50 l70 -50 z" fill="#e9e5da"/>'
          f'<circle cx="-150" cy="0" r="22" fill="{RED}"><animate attributeName="opacity" values="1;0.3;1" dur="1s" repeatCount="indefinite"/></circle>'
          f'<text x="20" y="-8" font-size="36" font-weight="700" text-anchor="middle" style="fill:#22222b">This call is</text>'
          f'<text x="20" y="38" font-size="36" font-weight="700" text-anchor="middle" style="fill:#22222b">being recorded</text>')
save(SLUG, "call", f"""
{place(220, 860, 1.15, sitter("fa", talking=True, bud=True))}
{tphone(620, 330, call_screen, 0.85)}
{dots_along("M300 560 C 420 520, 520 520, 610 560", 3, 1.2, "fa", 10, 0.3)}
{pop(640, 190, bubble, 1.0)}
""")

# 15. So your earbuds don't hear the room. The little recorder they charge in does ------------------
drop = lambda x, flip, b: (f'<g opacity="0">{fade(b, 0.1)}<g><animateTransform attributeName="transform" type="translate" '
                           f'from="0 -360" to="0 0" begin="{b}s" dur="0.6s" fill="freeze"/>'
                           f'{place(x, 330, 1.1, ("<g transform=\"scale(-1 1)\">" + earbud() + "</g>") if flip else earbud())}</g></g>')
save(SLUG, "payoff", f"""
{table(30, 970, 740)}
{waves(500, 560, "sa", 3, 140, 480, 2.2, 8, 0.7, start=1.0)}
{place(280, 420, 1.0, case("po", rec=True, glow=True))}
<g opacity="1"><animate attributeName="opacity" from="1" to="0" begin="0.9s" dur="0.2s" fill="freeze"/>{drop(410, False, 0.1)}{drop(590, True, 0.2)}</g>
{badge(500, 910, "THE CASE IS THE RECORDER", 1.4)}
""")
