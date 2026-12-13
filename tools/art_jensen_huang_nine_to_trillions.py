"""Illustrations for the 'jensen-huang-nine-to-trillions' video. Run:  python tools/art_jensen_huang_nine_to_trillions.py

Stylised people only (no portraits). Objects drawn once and placed with place(): a small boy with a
mop, a toilet stall, a diner sink full of plates, a diner booth, an adult bust (suit or black leather
jacket), a trading monitor, an AI chip, an office chair, a memo, a paycheck, stock-award certificates
and a shipping crate of chips.
"""
from artlib import appear, badge, bob, draw, fade, label, pop, save, shadow, waves

SLUG = "jensen-huang-nine-to-trillions"
GREEN = "#3ddc84"
RED = "#ff4d4d"
GOLD = "#e8c25a"
WOOD = "#7a4f2e"
WOOD_D = "#563620"
SKINS = ["#f2c6a0", "#d9a07a", "#e8b48c", "#c78c64", "#f0d0b0", "#a8714f", "#e1ad85"]
HAIRS = ["#2a1d18", "#6b4a32", "#1a1a1a", "#3a2a20", "#b8b8c0", "#111", "#7a7a84"]
SUITS = ["#23283a", "#2f2f38", "#1d2b44", "#3a3340", "#263040", "#2b2b30", "#1f3340"]


def place(x: float, y: float, s: float, inner: str) -> str:
    return f'<g transform="translate({x} {y}) scale({s})">{inner}</g>'


# --- people ----------------------------------------------------------------------------------------
def boy() -> str:
    """A nine-year-old in work clothes scrubbing with a mop; (0,0) = feet centre, ~380 tall."""
    mop = ('<g><animateTransform attributeName="transform" type="rotate" values="-8 40 -160;10 40 -160;-8 40 -160" '
           'dur="1.1s" repeatCount="indefinite"/>'
           '<line x1="40" y1="-200" x2="120" y2="10" stroke="#c49a63" stroke-width="14" stroke-linecap="round"/>'
           '<path d="M86 4 q34 -14 70 0 l10 22 q-46 12 -92 0 z" fill="#d9d4c4"/>'
           + "".join(f'<line x1="{88 + k * 12}" y1="22" x2="{84 + k * 13}" y2="44" stroke="#cfc8b4" stroke-width="7" stroke-linecap="round"/>' for k in range(7))
           + '</g>')
    return (f'{shadow(10, 6, 120, 14)}'
            '<rect x="-38" y="-150" width="32" height="154" rx="14" fill="#3b4a6b"/>'
            '<rect x="6" y="-150" width="32" height="154" rx="14" fill="#3b4a6b"/>'
            '<ellipse cx="-24" cy="2" rx="24" ry="10" fill="#222"/><ellipse cx="24" cy="2" rx="24" ry="10" fill="#222"/>'
            '<path d="M-58 -140 q0 -110 58 -116 q58 6 58 116 z" fill="#8a6a4a"/>'
            '<path d="M-40 -200 h80 v60 h-80 z" fill="#6d5236" opacity="0.6"/>'
            f'{mop}'
            '<path d="M44 -230 q20 20 6 40" fill="none" stroke="#f2c6a0" stroke-width="22" stroke-linecap="round"/>'
            '<path d="M-44 -230 q30 40 84 30" fill="none" stroke="#f2c6a0" stroke-width="22" stroke-linecap="round"/>'
            '<rect x="-12" y="-276" width="24" height="24" rx="8" fill="#e8b48c"/>'
            '<circle cx="0" cy="-312" r="46" fill="#f2c6a0"/>'
            '<path d="M-46 -320 q2 -50 50 -48 q42 2 44 44 q-30 -24 -94 4 z" fill="#1a1a1a"/>'
            '<circle cx="18" cy="-310" r="6" fill="#1a1a1a"/><circle cx="-12" cy="-310" r="6" fill="#1a1a1a"/>'
            '<path d="M-6 -288 q8 5 16 0" fill="none" stroke="#7a3f30" stroke-width="4" stroke-linecap="round"/>'
            '<ellipse cx="-16" cy="-334" rx="12" ry="7" fill="#fff" opacity="0.2"/>')


def bust(i: int = 0, jacket: bool = False, tie: str = "fa") -> str:
    """Head and shoulders; (0,0) = bottom centre of the shoulders, ~250 tall."""
    skin, hair, suit = SKINS[i % 7], HAIRS[i % 7], SUITS[i % 7]
    if jacket:
        body = ('<path d="M-110 0 q0 -120 110 -128 q110 8 110 128 z" fill="#141416"/>'
                '<path d="M-24 -126 l24 60 l24 -60 z" fill="#2a2a2e"/>'
                '<path d="M-60 -116 l40 70 l-14 66 M60 -116 l-40 70 l14 66" fill="none" stroke="#3c3c44" stroke-width="7"/>'
                '<path d="M-90 -80 q20 -30 50 -40" fill="none" stroke="#fff" stroke-opacity="0.22" stroke-width="8" stroke-linecap="round"/>')
        hair_d = '<path d="M-52 -200 q2 -62 54 -60 q52 2 54 58 q-30 -24 -108 2 z" fill="#c9c9d0"/>'
    else:
        body = (f'<path d="M-110 0 q0 -120 110 -128 q110 8 110 128 z" fill="{suit}"/>'
                '<path d="M-30 -126 l30 70 l30 -70 z" fill="#f4f4f8"/>'
                f'<path d="M-9 -116 h18 l7 70 l-16 22 l-16 -22 z" class="{tie}"/>'
                '<path d="M-92 -78 q18 -28 46 -38" fill="none" stroke="#fff" stroke-opacity="0.14" stroke-width="8" stroke-linecap="round"/>')
        hair_d = f'<path d="M-52 -196 q2 -66 54 -64 q52 2 54 60 q-34 -26 -108 4 z" fill="{hair}"/>'
    return (f'{body}<rect x="-16" y="-150" width="32" height="30" rx="8" fill="{skin}"/>'
            f'<ellipse cx="0" cy="-192" rx="52" ry="58" fill="{skin}"/>{hair_d}'
            f'<ellipse cx="-20" cy="-210" rx="14" ry="8" fill="#fff" opacity="0.2"/>')


def young(i: int) -> str:
    """A young engineer in a casual shirt; same frame as bust()."""
    skin, hair = SKINS[i % 7], HAIRS[i % 7]
    shirt = ["#4a6fa5", "#7a5a9a", "#3d8a6a"][i % 3]
    return (f'<path d="M-110 0 q0 -120 110 -128 q110 8 110 128 z" fill="{shirt}"/>'
            '<path d="M-26 -126 l26 40 l26 -40 z" fill="#000" opacity="0.2"/>'
            f'<rect x="-16" y="-150" width="32" height="30" rx="8" fill="{skin}"/>'
            f'<ellipse cx="0" cy="-192" rx="52" ry="58" fill="{skin}"/>'
            f'<path d="M-54 -190 q-4 -72 56 -70 q56 2 52 70 q-20 -40 -108 0 z" fill="{hair}"/>'
            '<rect x="-40" y="-202" width="32" height="22" rx="8" fill="none" stroke="#111" stroke-width="5"/>'
            '<rect x="8" y="-202" width="32" height="22" rx="8" fill="none" stroke="#111" stroke-width="5"/>'
            '<line x1="-8" y1="-192" x2="8" y2="-192" stroke="#111" stroke-width="5"/>')


# --- things ----------------------------------------------------------------------------------------
def toilet() -> str:
    """A white toilet seen from the side-front; (0,0) = floor centre, ~300 tall."""
    return (f'{shadow(0, 4, 150, 16)}'
            '<rect x="-40" y="-300" width="150" height="130" rx="18" fill="url(#steel)"/>'
            '<rect x="-40" y="-300" width="150" height="22" rx="10" fill="#fff"/>'
            '<rect x="70" y="-290" width="26" height="10" rx="5" fill="#9a9aa6"/>'
            '<path d="M-110 -170 h230 q0 90 -80 110 l10 60 h-120 l10 -60 q-50 -20 -50 -110 z" fill="url(#steel)"/>'
            '<ellipse cx="5" cy="-170" rx="118" ry="26" fill="#fff"/>'
            '<ellipse cx="5" cy="-170" rx="86" ry="16" fill="#9fd3e8"/>'
            '<path d="M-80 -140 q10 50 50 70" fill="none" stroke="#fff" stroke-width="10" stroke-linecap="round" opacity="0.6"/>')


def sparkle(x: float, y: float, b: float, s: float = 1) -> str:
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M0 -34 L8 -8 L34 0 L8 8 L0 34 L-8 8 L-34 0 L-8 -8 z" fill="#fff" opacity="0">'
            f'<animate attributeName="opacity" values="0;1;0" begin="{b}s" dur="1.2s" repeatCount="indefinite"/></path></g>')


def plate(cx: float, cy: float, r: float = 70) -> str:
    return (f'<ellipse cx="{cx}" cy="{cy}" rx="{r}" ry="{r * 0.3}" fill="#f4f4f8"/>'
            f'<ellipse cx="{cx}" cy="{cy - 2}" rx="{r * 0.6}" ry="{r * 0.17}" fill="#dcdce4"/>')


def sink() -> str:
    """A steel diner sink full of soapy water and stacked plates; (0,0) = top-left, 640 wide, 280 tall."""
    bubbles = "".join(
        f'<circle cx="{80 + k * 70}" cy="60" r="{14 + (k % 3) * 6}" fill="#fff" opacity="0">'
        f'<animate attributeName="opacity" values="0;0.8;0" begin="{k * 0.25}s" dur="1.8s" repeatCount="indefinite"/>'
        f'<animate attributeName="cy" values="60;-40" begin="{k * 0.25}s" dur="1.8s" repeatCount="indefinite"/></circle>'
        for k in range(8))
    stack = "".join(plate(470, 20 - k * 16, 86) for k in range(6))
    return (f'{shadow(320, 290, 360, 20)}'
            '<rect x="-20" y="40" width="680" height="250" rx="16" fill="url(#steel)"/>'
            '<rect x="20" y="60" width="380" height="180" rx="20" fill="#6f7a86"/>'
            '<rect x="20" y="110" width="380" height="130" rx="20" fill="#9fd3e8" opacity="0.7"/>'
            '<path d="M120 -150 v-40 q0 -30 30 -30 h90 q30 0 30 30 v60" fill="none" stroke="url(#steel)" stroke-width="26" stroke-linecap="round"/>'
            '<rect x="110" y="-150" width="40" height="40" rx="8" fill="#b9b9c6"/>'
            '<path d="M270 -110 v100" stroke="#bfe6f5" stroke-width="12" stroke-dasharray="14 10" opacity="0.9">'
            '<animate attributeName="stroke-dashoffset" from="0" to="-48" dur="0.4s" repeatCount="indefinite"/></path>'
            f'{plate(150, 120, 80)}{plate(280, 140, 70)}'
            f'{bubbles}{stack}')


def mug(x: float, y: float, steam: bool = True) -> str:
    st = "".join(
        f'<path d="M{x + dx} {y - 20} q12 -18 0 -36 q-12 -18 0 -36" fill="none" stroke="#fff" stroke-width="6" stroke-linecap="round" opacity="0">'
        f'<animate attributeName="opacity" values="0;0.7;0" begin="{i * 0.5}s" dur="1.6s" repeatCount="indefinite"/>'
        f'<animateTransform attributeName="transform" type="translate" values="0 8;0 -20" begin="{i * 0.5}s" dur="1.6s" repeatCount="indefinite"/></path>'
        for i, dx in enumerate((22, 42))) if steam else ""
    return (f'{st}<rect x="{x}" y="{y - 20}" width="64" height="70" rx="10" fill="#f4f4f8"/>'
            f'<path d="M{x + 64} {y - 4} q30 0 30 22 q0 22 -30 22" fill="none" stroke="#f4f4f8" stroke-width="10"/>'
            f'<ellipse cx="{x + 32}" cy="{y - 20}" rx="32" ry="8" fill="#4a2f1c"/>')


def monitor(w: float = 700, h: float = 440, screen: str = "") -> str:
    """A trading monitor on a stand; (0,0) = top-left of the bezel. `screen` is in screen coordinates."""
    return (f'{shadow(w / 2, h + 120, w * 0.4, 18)}'
            f'<rect x="{w / 2 - 30}" y="{h}" width="60" height="100" fill="url(#metal)"/>'
            f'<rect x="{w / 2 - 140}" y="{h + 96}" width="280" height="24" rx="12" fill="url(#metal)"/>'
            f'<rect x="0" y="0" width="{w}" height="{h}" rx="24" fill="url(#metal)" stroke="#fff" stroke-opacity="0.3" stroke-width="4"/>'
            f'<rect x="18" y="18" width="{w - 36}" height="{h - 36}" rx="12" fill="url(#screen)"/>'
            + "".join(f'<line x1="18" y1="{18 + k * (h - 36) / 5:.0f}" x2="{w - 18}" y2="{18 + k * (h - 36) / 5:.0f}" stroke="#fff" stroke-opacity="0.06" stroke-width="2"/>' for k in range(1, 5))
            + f'<g transform="translate(18 18)">{screen}</g>')


def line_chart(pts: list[tuple[float, float]], color: str, begin: float, dur: float = 1.4) -> str:
    d = "M" + " L".join(f"{x:.0f} {y:.0f}" for x, y in pts)
    area = d + f" L{pts[-1][0]:.0f} 404 L{pts[0][0]:.0f} 404 z"
    return (f'<path d="{area}" fill="{color}" opacity="0">{fade(begin + dur, 0.4, 0.18)}</path>'
            f'<path d="{d}" fill="none" stroke="{color}" stroke-width="10" stroke-linecap="round" stroke-linejoin="round" '
            f'pathLength="1" stroke-dasharray="1" stroke-dashoffset="1">'
            f'<animate attributeName="stroke-dashoffset" from="1" to="0" begin="{begin}s" dur="{dur}s" fill="freeze"/></path>'
            f'<circle cx="{pts[-1][0]:.0f}" cy="{pts[-1][1]:.0f}" r="14" fill="{color}" opacity="0">{fade(begin + dur, 0.2)}'
            f'<animate attributeName="r" values="14;22;14" begin="{begin + dur}s" dur="0.9s" repeatCount="indefinite"/></circle>')


def gpu_chip() -> str:
    """An AI chip on its green board; centred on (0,0), 300 wide."""
    pins = "".join(f'<rect x="{-120 + k * 20}" y="138" width="12" height="18" fill="{GOLD}"/>' for k in range(13))
    pins += "".join(f'<rect x="{-120 + k * 20}" y="-156" width="12" height="18" fill="{GOLD}"/>' for k in range(13))
    return (f'<rect x="-150" y="-150" width="300" height="300" rx="20" fill="#1f5c3a"/>'
            '<rect x="-150" y="-150" width="300" height="300" rx="20" fill="none" stroke="#fff" stroke-opacity="0.2" stroke-width="4"/>'
            f'{pins}<rect x="-96" y="-96" width="192" height="192" rx="12" fill="url(#metal)"/>'
            '<rect x="-68" y="-68" width="136" height="136" rx="8" fill="#0c0c10"/>'
            '<rect x="-68" y="-68" width="136" height="136" rx="8" class="fa" opacity="0.3"><animate attributeName="opacity" values="0.1;0.5;0.1" dur="1.4s" repeatCount="indefinite"/></rect>'
            '<path d="M-58 -56 l50 0" stroke="#fff" stroke-opacity="0.3" stroke-width="6"/>'
            + "".join(f'<rect x="{-138 + (k % 2) * 246}" y="{-110 + (k // 2) * 64}" width="30" height="40" rx="4" fill="#9a9aa6"/>' for k in range(8)))


def chair(jacket: bool = True) -> str:
    """A tall black office chair, optionally with a leather jacket draped over it; (0,0) = floor centre."""
    wheels = "".join(f'<circle cx="{x}" cy="-8" r="14" fill="#111"/>' for x in (-120, -40, 40, 120))
    jk = ('<path d="M-120 -560 q120 -40 240 0 l-10 220 q-110 30 -220 0 z" fill="#141416"/>'
          '<path d="M-20 -572 l20 90 l20 -90" fill="none" stroke="#3c3c44" stroke-width="8"/>'
          '<path d="M-120 -560 q-40 80 -20 220" fill="none" stroke="#141416" stroke-width="44" stroke-linecap="round"/>'
          '<path d="M120 -560 q40 80 20 220" fill="none" stroke="#141416" stroke-width="44" stroke-linecap="round"/>'
          '<path d="M-100 -520 q10 -20 50 -30" fill="none" stroke="#fff" stroke-opacity="0.25" stroke-width="10" stroke-linecap="round"/>'
          if jacket else "")
    return (f'{shadow(0, 4, 190, 18)}{wheels}'
            '<path d="M-130 -16 L0 -60 L130 -16" fill="none" stroke="#2a2a30" stroke-width="18" stroke-linecap="round"/>'
            '<rect x="-14" y="-200" width="28" height="140" fill="url(#metal)"/>'
            '<rect x="-160" y="-250" width="320" height="64" rx="28" fill="#222228"/>'
            '<rect x="-140" y="-640" width="280" height="390" rx="60" fill="#222228"/>'
            '<rect x="-110" y="-610" width="60" height="320" rx="30" fill="#fff" opacity="0.06"/>'
            f'{jk}')


def memo(title: str = "MEMO", lines: int = 7) -> str:
    """A sheet of paper; (0,0) = top-left, 380x480."""
    ls = "".join(f'<rect x="40" y="{150 + k * 38}" width="{300 - (k % 3) * 60}" height="14" rx="7" fill="#c9c5ba"/>' for k in range(lines))
    return (f'{shadow(190, 490, 210, 18)}<rect x="0" y="0" width="380" height="480" rx="14" fill="url(#paper)"/>'
            f'<rect x="0" y="0" width="380" height="80" rx="14" class="fa" opacity="0.85"/>'
            f'<text x="190" y="56" font-size="40" font-weight="700" text-anchor="middle" style="fill:#0a0a0a">{title}</text>{ls}')


def stamp(text: str, cls: str = "sa2") -> str:
    return (f'<g transform="rotate(-14)"><rect x="-170" y="-50" width="340" height="100" rx="12" class="nf {cls}" stroke-width="10"/>'
            f'<text y="24" font-size="62" font-weight="700" text-anchor="middle" class="{cls.replace("s", "f", 1)}">{text}</text></g>')


def paycheck(amount: str = "$1.00", words: str = "ONE DOLLAR") -> str:
    """A paycheck; (0,0) = top-left, 720x320."""
    return (f'{shadow(360, 330, 380, 20)}'
            '<rect x="0" y="0" width="720" height="320" rx="16" fill="#dff3e6"/>'
            '<rect x="0" y="0" width="720" height="320" rx="16" fill="none" stroke="#7fb894" stroke-width="6"/>'
            + "".join(f'<path d="M0 {40 + k * 40} q180 -20 360 0 t360 0" fill="none" stroke="#7fb894" stroke-opacity="0.25" stroke-width="3"/>' for k in range(7))
            + '<text x="40" y="66" font-size="34" font-weight="700" style="fill:#25503a">PAY TO THE ORDER OF</text>'
            '<rect x="40" y="96" width="420" height="44" rx="6" fill="#fff"/>'
            '<text x="56" y="130" font-size="32" style="fill:#222">CEO</text>'
            '<rect x="490" y="86" width="190" height="64" rx="8" fill="#fff" stroke="#25503a" stroke-width="4"/>'
            f'<text x="585" y="132" font-size="44" font-weight="700" text-anchor="middle" style="fill:#111">{amount}</text>'
            f'<text x="40" y="206" font-size="38" font-weight="700" style="fill:#25503a">{words}</text>'
            '<line x1="40" y1="220" x2="680" y2="220" stroke="#25503a" stroke-width="3"/>'
            '<path d="M440 280 q30 -40 60 -10 q30 30 60 -20 q20 -30 50 0" fill="none" stroke="#1d3d8a" stroke-width="5"/>'
            '<line x1="420" y1="290" x2="680" y2="290" stroke="#25503a" stroke-width="3"/>')


def certificate(i: int = 0) -> str:
    """A stock-award certificate; (0,0) = top-left, 460x320."""
    return ('<rect x="0" y="0" width="460" height="320" rx="12" fill="url(#paper)"/>'
            f'<rect x="16" y="16" width="428" height="288" rx="8" fill="none" stroke="{GOLD}" stroke-width="8"/>'
            '<text x="230" y="90" font-size="36" font-weight="700" text-anchor="middle" style="fill:#3a2a10">STOCK AWARD</text>'
            '<rect x="80" y="130" width="300" height="12" rx="6" fill="#c9c5ba"/><rect x="110" y="160" width="240" height="12" rx="6" fill="#c9c5ba"/>'
            f'<circle cx="360" cy="240" r="40" fill="{GOLD}"/><circle cx="360" cy="240" r="26" fill="#c9a23a"/>'
            '<path d="M340 276 l-12 40 l20 -10 l12 18 l6 -40" fill="#b8352f"/>')


def crate() -> str:
    """A wooden shipping crate with chips inside; (0,0) = bottom centre, 380 wide, 220 tall."""
    inside = "".join(place(-110 + k * 110, -250, 0.28, gpu_chip()) for k in range(3))
    return (f'{shadow(0, 8, 230, 20)}{inside}'
            '<rect x="-190" y="-220" width="380" height="220" rx="8" fill="#b88a58"/>'
            + "".join(f'<rect x="-190" y="{-220 + k * 56}" width="380" height="6" fill="#8a6238"/>' for k in range(1, 4))
            + '<rect x="-190" y="-220" width="34" height="220" fill="#9c7040"/><rect x="156" y="-220" width="34" height="220" fill="#9c7040"/>'
            '<path d="M-156 -220 L156 0" stroke="#9c7040" stroke-width="22"/>')


def table_front(w: float = 820) -> str:
    """Front edge of a dark boardroom/diner table; (0,0) = top centre."""
    return (f'<rect x="{-w / 2}" y="0" width="{w}" height="150" rx="10" fill="{WOOD}"/>'
            f'<rect x="{-w / 2}" y="0" width="{w}" height="24" rx="8" fill="#9a6a42"/>'
            f'<rect x="{-w / 2 + 24}" y="44" width="{w - 48}" height="90" rx="8" fill="{WOOD_D}" opacity="0.6"/>')


def arm_up(x: float, y: float, skin: str, begin: float) -> str:
    """A raised hand (voting) that swings up at `begin`."""
    return (f'<g opacity="0">{fade(begin, 0.15)}<g>'
            f'<animateTransform attributeName="transform" type="rotate" values="60 {x} {y};-6 {x} {y};0 {x} {y}" keyTimes="0;0.7;1" begin="{begin}s" dur="0.45s" fill="freeze"/>'
            f'<path d="M{x} {y} L{x + 10} {y - 150}" stroke="#2f2f38" stroke-width="34" stroke-linecap="round"/>'
            f'<ellipse cx="{x + 12}" cy="{y - 178}" rx="22" ry="30" fill="{skin}"/></g></g>')


# ===================================================================================================
# 1. Hook: a nine-year-old with a mop in a school bathroom -----------------------------------------
tiles = "".join(f'<line x1="0" y1="{y}" x2="1000" y2="{y}" stroke="#fff" stroke-opacity="0.07" stroke-width="3"/>' for y in range(120, 700, 70))
tiles += "".join(f'<line x1="{x}" y1="120" x2="{x}" y2="700" stroke="#fff" stroke-opacity="0.07" stroke-width="3"/>' for x in range(0, 1000, 70))
stalls = "".join(
    f'<rect x="{x}" y="180" width="16" height="560" fill="#5a6470"/>'
    f'<rect x="{x + 16}" y="200" width="200" height="440" fill="#7a8794" opacity="0.5"/>' for x in (420, 700))
save(SLUG, "hook", f"""
<defs><clipPath id="room"><rect x="30" y="100" width="940" height="840" rx="48"/></clipPath></defs>
<g clip-path="url(#room)">
<rect x="0" y="0" width="1000" height="1000" fill="#fff" fill-opacity="0.04"/>
{tiles}
<rect x="0" y="740" width="1000" height="260" fill="#2a3138"/>
{''.join(f'<path d="M0 {740 + k * 60} L1000 {740 + k * 60}" stroke="#fff" stroke-opacity="0.05" stroke-width="3"/>' for k in range(1, 5))}
</g>
{stalls}
{place(600, 760, 1.0, toilet())}
{place(860, 760, 0.85, toilet())}
<ellipse cx="380" cy="800" rx="150" ry="22" fill="#9fd3e8" opacity="0.35"><animate attributeName="rx" values="120;170;120" dur="2.2s" repeatCount="indefinite"/></ellipse>
{place(250, 800, 1.35, boy())}
{sparkle(560, 560, 0.3)}{sparkle(700, 520, 0.9, 0.7)}{sparkle(470, 780, 1.4, 0.6)}
<rect x="70" y="140" width="220" height="130" rx="16" fill="#000" fill-opacity="0.35" stroke="#fff" stroke-opacity="0.3" stroke-width="3"/>
{pop(180, 205, '<text y="34" font-size="96" text-anchor="middle" class="display fa">AGE 9</text>', 0.4)}
{badge(640, 870, "KENTUCKY, 1970s", 1.2)}
""")

# 2. A teenage dishwasher at Denny's ---------------------------------------------------------------
save(SLUG, "dishes", f"""
<rect x="0" y="0" width="1000" height="560" fill="#fff" fill-opacity="0.03"/>
<rect x="560" y="80" width="360" height="130" rx="20" fill="#f2c94c"/>
<rect x="576" y="96" width="328" height="98" rx="12" fill="#b8352f"/>
<text x="740" y="168" font-size="64" font-weight="700" text-anchor="middle" style="fill:#f2c94c">DENNY'S</text>
<rect x="600" y="210" width="16" height="60" fill="#888"/><rect x="864" y="210" width="16" height="60" fill="#888"/>
{place(500, 600, 1.1, young(0))}
{place(140, 520, 1.15, sink())}
{appear(label(250, 150, "First job:", 50), 0.3)}
{appear(label(250, 220, "dishwasher", 64, "display fa"), 0.6)}
{badge(500, 935, "THEN WAITER", 1.6, "fa")}
""")

# 3. Three friends in a Denny's booth plan Nvidia, 1993 ----------------------------------------------
napkin = ('<rect x="0" y="0" width="280" height="200" rx="8" fill="url(#paper)" transform="rotate(-6)"/>'
          + draw("M50 40 h160 v120 h-160 z", 0.8, 0.6, "nf", 7, 'stroke="#1d3d8a"')
          + draw("M90 80 h80 v40 h-80 z", 1.3, 0.4, "nf", 6, 'stroke="#1d3d8a"')
          + "".join(draw(f"M{60 + k * 36} 40 v-20 M{60 + k * 36} 160 v20", 1.6 + k * 0.08, 0.2, "nf", 5, 'stroke="#1d3d8a"') for k in range(5)))
save(SLUG, "booth", f"""
<rect x="40" y="110" width="920" height="460" rx="60" fill="#b8352f"/>
<rect x="70" y="140" width="860" height="400" rx="44" fill="#8f2722"/>
{''.join(f'<rect x="{110 + k * 160}" y="160" width="20" height="360" rx="10" fill="#000" opacity="0.15"/>' for k in range(6))}
{pop(230, 640, young(0), 0.2)}
{pop(500, 620, bust(2, jacket=True), 0.4)}
{pop(770, 640, young(2), 0.6)}
<rect x="40" y="620" width="920" height="40" rx="12" fill="#d9d4c4"/>
<rect x="60" y="660" width="880" height="200" fill="#9a9aa6" opacity="0.3"/>
{mug(150, 620)}{mug(760, 620)}
<g transform="translate(360 560)">{napkin}</g>
{pop(500, 930, '<text y="30" font-size="110" text-anchor="middle" class="display fa">1993</text>', 1.0)}
""")

# 4. First public company ever worth five trillion dollars --------------------------------------------
rise = [(20, 380), (90, 372), (160, 360), (230, 350), (300, 320), (370, 300), (430, 250), (490, 220), (550, 140), (610, 90), (650, 40)]
save(SLUG, "five", f"""
{place(130, 360, 1.0, monitor(740, 440, line_chart(rise, GREEN, 0.4, 1.6)))}
{bob(place(240, 240, 0.62, gpu_chip()), 10, 3.2)}
{appear('<text x="650" y="230" font-size="130" text-anchor="middle" class="display fa">$5 TRILLION</text>', 1.4)}
{badge(500, 960, "FIRST EVER, 2025", 2.0)}
""")

# 5. He admits to affairs, including with two employees: an internal memo -----------------------------
save(SLUG, "memo", f"""
{place(80, 140, 0.9, monitor(840, 520, ''))}
<g transform="translate(330 170)"><g opacity="0">{fade(0.3, 0.3)}
<animateTransform attributeName="transform" type="translate" values="0 140;0 0" begin="0.3s" dur="0.5s" fill="freeze"/>
{place(0, 0, 0.9, memo("INTERNAL MEMO"))}</g></g>
{place(220, 930, 1.25, bust(2, jacket=True))}
{pop(870, 520, f'<circle r="70" fill="{RED}"/><text y="32" font-size="92" font-weight="700" text-anchor="middle">!</text>', 1.3)}
{appear(label(800, 900, "NOVEMBER 8", 64, "display fa2"), 0.9)}
""")

# 6. A Chinese executive U.S. officials reportedly suspect of spying ----------------------------------
folder = ('<path d="M0 40 h170 l30 -40 h300 v400 h-500 z" fill="#c9a25a"/>'
          '<rect x="0" y="60" width="500" height="380" rx="8" fill="#e3bf75"/>'
          + place(140, 120, 0.9, bust(4, tie="fa2")))
save(SLUG, "spy", f"""
<circle cx="500" cy="470" r="380" fill="#fff" opacity="0.05"/>
{shadow(500, 820, 300, 24)}
{place(250, 330, 1.0, folder)}
<g transform="translate(500 600)" opacity="0">{fade(0.9, 0.2)}
<animateTransform attributeName="transform" type="scale" values="1.6;0.95;1" begin="0.9s" dur="0.35s" fill="freeze" additive="sum"/>
{stamp("CLASSIFIED")}</g>
<g><animateTransform attributeName="transform" type="translate" values="0 0;-160 -40;0 0" dur="3.4s" repeatCount="indefinite"/>
<circle cx="700" cy="400" r="110" fill="#9fd3e8" fill-opacity="0.18" stroke="url(#steel)" stroke-width="22"/>
<line x1="780" y1="480" x2="880" y2="580" stroke="#2a2a30" stroke-width="34" stroke-linecap="round"/></g>
{appear(label(500, 200, "Suspected of spying for China", 54, "fa2"), 1.4)}
{appear(label(500, 940, "U.S. officials, as reported", 42), 1.8)}
""")

# 7. November eleventh: he resigns. An empty chair with the leather jacket ------------------------------
save(SLUG, "resign", f"""
<circle cx="500" cy="420" r="340" class="fa" opacity="0.08"/>
<path d="M380 0 L620 0 L820 820 L180 820 z" fill="#fff" opacity="0.05"><animate attributeName="opacity" values="0.03;0.08;0.03" dur="2s" repeatCount="indefinite"/></path>
{place(500, 840, 1.08, chair())}
<g><animateTransform attributeName="transform" type="translate" values="0 0;0 0;40 360" keyTimes="0;0.4;1" dur="2.2s" begin="0.6s" fill="freeze"/>
<animateTransform attributeName="transform" type="rotate" values="0 820 300;0 820 300;24 820 300" keyTimes="0;0.4;1" dur="2.2s" begin="0.6s" fill="freeze" additive="sum"/>
<rect x="700" y="260" width="250" height="80" rx="10" fill="{GOLD}"/>
<text x="825" y="316" font-size="52" font-weight="700" text-anchor="middle" style="fill:#2a1d10">CEO</text></g>
{appear('<text x="230" y="150" font-size="96" text-anchor="middle" class="display fa2">NOV 11</text>', 0.3)}
{badge(500, 940, "RESIGNED", 1.4, "fa2")}
""")

# 8. Nvidia lost 1.16 trillion dollars in value -------------------------------------------------------
fall = [(20, 80), (90, 90), (150, 70), (210, 110), (270, 150), (330, 240), (390, 230), (450, 300), (520, 330), (590, 380), (650, 395)]
save(SLUG, "crash", f"""
{place(130, 300, 1.0, monitor(740, 440, line_chart(fall, RED, 0.3, 1.6)))}
{pop(830, 300, f'<circle r="62" fill="{RED}"/><path d="M0 -30 v56 M-24 4 l24 26 l24 -26" fill="none" stroke="#fff" stroke-width="12" stroke-linecap="round" stroke-linejoin="round"/>', 1.6)}
{appear(f'<text x="500" y="200" font-size="130" text-anchor="middle" class="display" style="fill:{RED}">-$1.16 TRILLION</text>', 1.2)}
{appear(label(500, 960, "Nvidia's market value", 46), 1.6)}
""")

# 9. Twelve days later, the board votes unanimously to take him back -----------------------------------
voters = [(140, 0), (320, 1), (500, 3), (680, 5), (860, 6)]
heads = "".join(place(x, 600, 0.82, bust(i, tie="fa")) for x, i in voters)
hands = "".join(arm_up(x - 70, 520, SKINS[i % 7], 0.6 + k * 0.18) for k, (x, i) in enumerate(voters))
save(SLUG, "vote", f"""
{heads}{hands}
{place(500, 600, 1.0, table_front(960))}
{''.join(f'<rect x="{x - 50}" y="586" width="100" height="14" rx="4" fill="url(#paper)"/>' for x, _ in voters)}
{appear('<text x="500" y="190" font-size="120" text-anchor="middle" class="display fa">NOV 23</text>', 0.2)}
{badge(500, 880, "UNANIMOUS: HE'S BACK", 1.7)}
""")

# 10. The stock jumped 31 percent in one day, the best day since 2003 ----------------------------------
dip = [(20, 120), (100, 200), (180, 280), (260, 340), (340, 360), (420, 350), (480, 355), (520, 140), (580, 150), (650, 130)]
save(SLUG, "jump", f"""
{place(130, 300, 1.0, monitor(740, 440, line_chart(dip, GREEN, 0.3, 1.8)))}
{waves(668, 466, "sa", 3, 20, 160, 1.6, 6, 0.8, 2.0)}
{pop(500, 180, f'<text y="50" font-size="190" text-anchor="middle" class="display" style="fill:{GREEN}">+31%</text>', 1.9)}
{appear(label(500, 960, "Best day since 2003", 52, "fa"), 2.3)}
""")

# 11. His salary is now one dollar ---------------------------------------------------------------------
save(SLUG, "dollar", f"""
<g transform="translate(140 300)"><g opacity="0">{fade(0.2, 0.3)}
<animateTransform attributeName="transform" type="translate" values="0 -200;0 0" begin="0.2s" dur="0.5s" fill="freeze"/>
{place(0, 0, 1.0, paycheck())}</g></g>
<g opacity="0">{fade(0.9, 0.3)}<text x="500" y="200" font-size="80" text-anchor="middle" class="display" style="fill:#aaa">$1,500,000</text>
<line x1="230" y1="174" x2="770" y2="174" stroke="{RED}" stroke-width="14" stroke-linecap="round" pathLength="1" stroke-dasharray="1" stroke-dashoffset="1">
<animate attributeName="stroke-dashoffset" from="1" to="0" begin="1.3s" dur="0.4s" fill="freeze"/></line></g>
{pop(500, 760, '<circle r="120" fill="' + GOLD + '"/><circle r="94" fill="#c9a23a"/><text y="40" font-size="120" font-weight="700" text-anchor="middle" style="fill:#5a4210">$1</text><animateTransform attributeName="transform" type="scale" values="1 1;0.1 1;1 1" begin="2.2s" dur="1.4s" repeatCount="indefinite"/>', 1.8)}
{appear(label(500, 950, "His new base salary", 44), 2.0)}
""")

# 12. He gave up about 189 million dollars in stock awards --------------------------------------------
certs = "".join(
    f'<g transform="translate({150 + k * 40} {260 + k * 60}) rotate({-8 + k * 5})">'
    f'<g><animate attributeName="opacity" from="1" to="0.15" begin="{1.2 + k * 0.3}s" dur="0.5s" fill="freeze"/>{certificate(k)}</g></g>'
    for k in range(4))
save(SLUG, "awards", f"""
{shadow(470, 800, 330, 24)}
{certs}
<g opacity="0">{fade(1.0, 0.2)}<line x1="140" y1="220" x2="760" y2="780" stroke="{RED}" stroke-width="30" stroke-linecap="round"/>
<line x1="760" y1="220" x2="140" y2="780" stroke="{RED}" stroke-width="30" stroke-linecap="round"/></g>
{appear('<text x="500" y="160" font-size="130" text-anchor="middle" class="display fa">$189 MILLION</text>', 0.4)}
{badge(500, 930, "GIVEN UP", 2.2, "fa2")}
""")

# 13. Nvidia warns of possible penalties over chip exports to China -------------------------------------
route = "M420 600 C 560 560, 700 620, 800 760"
save(SLUG, "penalty", f"""
{draw(route, 0.3, 1.0, "nf sa2", 10)}
<path d="{route}" class="nf sa2" stroke-width="10" stroke-dasharray="26 20" opacity="0">{fade(1.3, 0.2)}
<animate attributeName="stroke-dashoffset" from="0" to="-46" dur="0.5s" repeatCount="indefinite"/></path>
{place(250, 860, 1.05, crate())}
{appear(label(820, 850, "CHINA", 80, "display fa2"), 1.0)}
<g transform="translate(560 90)">{place(0, 0, 0.95, memo("NVIDIA FILING", 5))}</g>
<g transform="translate(740 330)" opacity="0">{fade(1.8, 0.2)}
<animateTransform attributeName="transform" type="scale" values="1.6;0.9;1" begin="1.8s" dur="0.35s" fill="freeze" additive="sum"/>
<g transform="rotate(-14) scale(0.9)"><rect x="-170" y="-56" width="340" height="112" rx="14" fill="{RED}"/>
<rect x="-158" y="-44" width="316" height="88" rx="10" fill="none" stroke="#fff" stroke-width="5"/>
<text y="26" font-size="72" font-weight="700" text-anchor="middle" style="fill:#fff">FINES?</text></g></g>
{appear(label(250, 300, "Possible", 64, "display fw"), 0.6)}
{appear(label(250, 380, "penalties", 64, "display fa"), 0.9)}
""")
