"""Illustrations for the 'trae-stephens-anduril-mafia' video. Run:  python tools/art_trae_stephens_anduril_mafia.py

Stylised people only (no portraits): seated busts and standing figures in suits. The cafe's round
table, Mafia role cards, a film camera, an Anduril-style sensor tower, a drone, a monitor and cash
stacks are each drawn once and placed with place().
"""
from artlib import appear, badge, bob, draw, fade, label, pop, save, shadow

SLUG = "trae-stephens-anduril-mafia"
WOOD = "#7a4f2e"
WOOD_D = "#563620"
WOOD_L = "#9a6a42"
GOLD = "#e8c25a"
RED = "#e0313f"
SKINS = ["#f2c6a0", "#d9a07a", "#e8b48c", "#a8714f", "#c78c64", "#f0d0b0", "#8d5a3b", "#e1ad85"]
HAIRS = ["#2a1d18", "#6b4a32", "#3a2a20", "#1a1a1a", "#b8b8c0", "#d9b46a", "#111", "#7a7a84"]
SUITS = ["#2f3a55", "#3a3340", "#22262f", "#1d2b44", "#4a3a2a", "#263040", "#3b2a33", "#2b2b30"]
TRAE = 2  # index of the Stephens figure: dark suit, crimson tie


def place(x: float, y: float, s: float, inner: str) -> str:
    return f'<g transform="translate({x} {y}) scale({s})">{inner}</g>'


# --- people ----------------------------------------------------------------------------------------
def bust(i: int = 0, tie: str = "fa2", tieless: bool = False) -> str:
    """Head and shoulders of a seated person; (0,0) = bottom centre of the shoulders, ~260 tall."""
    skin, hair, suit = SKINS[i % 8], HAIRS[i % 8], SUITS[i % 8]
    if i == TRAE and tie == "fa2":
        tie = "fa"  # Stephens always wears the accent-coloured tie
    if tieless:
        front = ('<path d="M-30 -126 l30 50 l30 -50 z" fill="#f4f4f8"/>'
                 f'<path d="M-30 -126 l30 50 l-22 50 l-30 -110 z M30 -126 l-30 50 l22 50 l30 -110 z" fill="{suit}" stroke="#000" stroke-opacity="0.35" stroke-width="3"/>')
    else:
        front = ('<path d="M-30 -126 l30 70 l30 -70 z" fill="#f4f4f8"/>'
                 f'<path d="M-9 -116 h18 l7 70 l-16 22 l-16 -22 z" class="{tie}"/>'
                 f'<path d="M-30 -126 l30 70 l-22 40 l-30 -100 z M30 -126 l-30 70 l22 40 l30 -100 z" fill="{suit}" stroke="#000" stroke-opacity="0.35" stroke-width="3"/>')
    return (f'<path d="M-110 0 q0 -120 110 -128 q110 8 110 128 z" fill="{suit}"/>{front}'
            '<path d="M-92 -78 q18 -28 46 -38" fill="none" stroke="#fff" stroke-opacity="0.16" stroke-width="8" stroke-linecap="round"/>'
            f'<rect x="-16" y="-150" width="32" height="30" rx="8" fill="{skin}"/>'
            f'<ellipse cx="0" cy="-192" rx="52" ry="58" fill="{skin}"/>'
            f'<path d="M-52 -196 q2 -66 54 -64 q52 2 54 60 q-34 -26 -108 4 z" fill="{hair}"/>'
            '<ellipse cx="-20" cy="-212" rx="14" ry="8" fill="#fff" opacity="0.2"/>')


def standing(i: int = 0, tie: str = "fa2", tieless: bool = False) -> str:
    """A standing person in a suit; (0,0) = between the feet, ~560 tall."""
    suit = SUITS[i % 8]
    return (f'{shadow(0, 6, 110, 16)}'
            f'<rect x="-48" y="-260" width="42" height="262" rx="18" fill="{suit}"/>'
            f'<rect x="6" y="-260" width="42" height="262" rx="18" fill="{suit}"/>'
            '<ellipse cx="-27" cy="0" rx="30" ry="12" fill="#111"/><ellipse cx="27" cy="0" rx="30" ry="12" fill="#111"/>'
            f'<path d="M-62 -250 q-14 60 -4 120" fill="none" stroke="{suit}" stroke-width="34" stroke-linecap="round"/>'
            f'<path d="M62 -250 q14 60 4 120" fill="none" stroke="{suit}" stroke-width="34" stroke-linecap="round"/>'
            f'<circle cx="-66" cy="-124" r="17" fill="{SKINS[i % 8]}"/><circle cx="66" cy="-124" r="17" fill="{SKINS[i % 8]}"/>'
            f'{place(0, -230, 0.78, bust(i, tie, tieless))}')


# --- cards -----------------------------------------------------------------------------------------
def fedora(s: float = 1) -> str:
    return (f'<g transform="scale({s})"><ellipse cx="0" cy="0" rx="72" ry="15" fill="#18181c"/>'
            '<path d="M-44 -4 q-8 -54 12 -62 q20 12 32 0 q12 12 32 0 q20 8 12 62 z" fill="#18181c"/>'
            '<path d="M-45 -22 h90 v14 h-90 z" class="fa"/>'
            '<path d="M-30 -52 q6 -6 14 -2" fill="none" stroke="#fff" stroke-opacity="0.3" stroke-width="5" stroke-linecap="round"/></g>')


def card_back() -> str:
    """A Mafia role card face down; centred on (0,0), 120 x 170."""
    diamonds = "".join(f'<path d="M{x} {y - 14} l12 14 l-12 14 l-12 -14 z" fill="{GOLD}" opacity="0.35"/>'
                       for x in (-30, 0, 30) for y in (-50, 0, 50))
    return ('<rect x="-60" y="-85" width="120" height="170" rx="14" fill="#3a1418" stroke="#e8c25a" stroke-width="5"/>'
            f'<rect x="-46" y="-71" width="92" height="142" rx="8" fill="none" stroke="{GOLD}" stroke-opacity="0.5" stroke-width="3"/>{diamonds}')


def card_face(kind: str) -> str:
    """A role card face up: 'mafia' (fedora on red) or 'town' (a little house on paper)."""
    if kind == "mafia":
        return ('<rect x="-60" y="-85" width="120" height="170" rx="14" class="fa" stroke="#fff" stroke-width="5"/>'
                '<rect x="-48" y="-73" width="96" height="146" rx="8" fill="#000" opacity="0.18"/>'
                f'<g transform="translate(0 6)">{fedora(0.72)}</g>'
                '<text x="0" y="62" font-size="24" font-weight="700" text-anchor="middle" fill="#fff">MAFIA</text>')
    return ('<rect x="-60" y="-85" width="120" height="170" rx="14" fill="url(#paper)" stroke="#fff" stroke-width="5"/>'
            '<path d="M-34 20 v-34 l34 -28 l34 28 v34 z" fill="#5b7fa8"/><path d="M-42 -12 l42 -36 l42 36" fill="none" stroke="#2d3f57" stroke-width="10" stroke-linejoin="round"/>'
            '<rect x="-10" y="-4" width="20" height="24" fill="#f2d27a"/>'
            '<text x="0" y="62" font-size="24" font-weight="700" text-anchor="middle" style="fill:#333">TOWN</text>')


def flip(x: float, y: float, s: float, kind: str, t: float, rot: float = 0) -> str:
    """A face-down card at (x, y) that flips over at time t to show its role."""
    return (f'<g transform="translate({x} {y}) rotate({rot}) scale({s})">'
            f'<g><animateTransform attributeName="transform" type="scale" values="1 1;0 1" begin="{t}s" dur="0.18s" fill="freeze"/>{card_back()}</g>'
            f'<g transform="scale(0 1)"><animateTransform attributeName="transform" type="scale" values="0 1;1 1" begin="{t + 0.18}s" dur="0.18s" fill="freeze"/>{card_face(kind)}</g></g>')


# --- places and things -----------------------------------------------------------------------------
def round_table(rx: float = 400, candle: bool = True) -> str:
    """The cafe's round table seen from the front; (0,0) = centre of the top."""
    ry = rx * 0.26
    c = ""
    if candle:
        c = ('<g transform="translate(-80 -10)"><rect x="-14" y="-90" width="28" height="70" rx="6" fill="#f4ecd8"/>'
             '<ellipse cx="0" cy="-20" rx="34" ry="9" fill="#c9b48a"/>'
             '<g><animateTransform attributeName="transform" type="scale" values="1 1;0.85 1.12;1 1" dur="0.5s" repeatCount="indefinite" additive="sum"/>'
             '<path d="M0 -126 q16 20 0 34 q-16 -14 0 -34 z" fill="#ffd36b"/><path d="M0 -112 q7 10 0 18 q-7 -8 0 -18 z" fill="#fff"/></g>'
             '<circle cx="0" cy="-100" r="70" fill="#ffb347" opacity="0.18" filter="url(#soft)">'
             '<animate attributeName="opacity" values="0.12;0.26;0.12" dur="0.8s" repeatCount="indefinite"/></circle></g>')
    return (f'{shadow(0, ry + 150, rx * 0.8, 26)}'
            f'<path d="M{-rx * 0.15} {ry} h{rx * 0.3} l30 140 h{-rx * 0.3 - 60} z" fill="{WOOD_D}"/>'
            f'<ellipse cx="0" cy="18" rx="{rx}" ry="{ry}" fill="{WOOD_D}"/>'
            f'<ellipse cx="0" cy="0" rx="{rx}" ry="{ry}" fill="{WOOD}"/>'
            f'<ellipse cx="0" cy="-4" rx="{rx * 0.92}" ry="{ry * 0.84}" fill="{WOOD_L}" opacity="0.35"/>'
            f'<path d="M{-rx * 0.7} {-ry * 0.5} q{rx * 0.3} {-ry * 0.3} {rx * 0.6} {-ry * 0.36}" fill="none" stroke="#fff" stroke-opacity="0.18" stroke-width="8" stroke-linecap="round"/>{c}')


def lamp(x: float, y: float = 0, s: float = 1) -> str:
    """A hanging cafe lamp with a soft light cone, hung from the top edge."""
    return place(x, y, s, (
        '<polygon points="-60,170 60,170 260,700 -260,700" fill="#ffd9a0" opacity="0.07"/>'
        '<line x1="0" y1="0" x2="0" y2="110" stroke="#444" stroke-width="5"/>'
        '<path d="M-70 170 q10 -60 70 -64 q60 4 70 64 z" fill="#7a2a2a"/>'
        '<ellipse cx="0" cy="170" rx="70" ry="12" fill="#ffd36b"><animate attributeName="opacity" values="0.8;1;0.8" dur="2s" repeatCount="indefinite"/></ellipse>'
        '<path d="M-40 140 q10 -24 30 -28" fill="none" stroke="#fff" stroke-opacity="0.3" stroke-width="6" stroke-linecap="round"/>'))


def table_with_players(n: int, rx: float, cards: str = "", stephens_at: int | None = None,
                       candle: bool = True) -> str:
    """Busts seated behind the round table, with optional cards on it; (0,0) = table centre."""
    xs = [-rx * 0.8 + k * (1.6 * rx) / (n - 1) for k in range(n)]
    figs = "".join(place(x, -rx * 0.08 - abs(x) * 0.12, 0.82 if k != stephens_at else 0.92,
                         bust(TRAE if k == stephens_at else (k * 3 + 1) % 8))
                   for k, x in enumerate(xs))
    return f'{figs}{round_table(rx, candle)}{cards}'


def camera() -> str:
    """A film camera on a tripod, facing right; (0,0) = between the tripod feet, ~560 tall."""
    return (f'{shadow(0, 8, 150, 18)}'
            '<path d="M0 -300 L-120 0 M0 -300 L120 0 M0 -300 L0 0" stroke="#3a3a44" stroke-width="16" stroke-linecap="round"/>'
            '<rect x="-30" y="-330" width="60" height="40" rx="8" fill="#55555f"/>'
            '<rect x="-150" y="-500" width="250" height="170" rx="22" fill="url(#metal)" stroke="#fff" stroke-opacity="0.3" stroke-width="4"/>'
            '<circle cx="-90" cy="-540" r="62" fill="url(#metal)" stroke="#fff" stroke-opacity="0.25" stroke-width="4"/>'
            '<circle cx="30" cy="-540" r="62" fill="url(#metal)" stroke="#fff" stroke-opacity="0.25" stroke-width="4"/>'
            '<g><animateTransform attributeName="transform" type="rotate" from="0 -90 -540" to="360 -90 -540" dur="2s" repeatCount="indefinite"/>'
            '<path d="M-90 -580 v80 M-130 -540 h80" stroke="#888" stroke-width="8"/></g>'
            '<g><animateTransform attributeName="transform" type="rotate" from="0 30 -540" to="360 30 -540" dur="2s" repeatCount="indefinite"/>'
            '<path d="M30 -580 v80 M-10 -540 h80" stroke="#888" stroke-width="8"/></g>'
            '<path d="M100 -470 l90 -40 v170 l-90 -40 z" fill="#2a2a32"/>'
            '<ellipse cx="190" cy="-425" rx="20" ry="85" fill="#111" stroke="#666" stroke-width="5"/>'
            '<ellipse cx="190" cy="-425" rx="10" ry="50" fill="#3a5a8a" opacity="0.8"/>'
            f'<circle cx="-110" cy="-470" r="13" fill="{RED}"><animate attributeName="opacity" values="1;0.15;1" dur="1s" repeatCount="indefinite"/></circle>'
            '<text x="-86" y="-460" font-size="30" font-weight="700" fill="#fff">REC</text>')


def tower(beam: bool = True, sweep: str = "-28;22;-28", dur: float = 4) -> str:
    """A solar-powered sensor tower; (0,0) = base centre, ~640 tall. The sensor head sweeps a beam."""
    cone = ""
    if beam:
        cone = (f'<g><animateTransform attributeName="transform" type="rotate" values="{sweep}" dur="{dur}s" repeatCount="indefinite" additive="sum"/>'
                '<polygon points="0,0 560,-120 560,160" class="fa" opacity="0.2"/>'
                '<polygon points="0,0 560,-40 560,80" class="fa" opacity="0.25"/></g>')
    return (f'{shadow(0, 10, 160, 20)}'
            '<path d="M-90 0 L-20 -520 L20 -520 L90 0 z" fill="none" stroke="url(#steel)" stroke-width="14"/>'
            + "".join(f'<line x1="{-90 + 70 * t:.0f}" y1="{-520 * t:.0f}" x2="{90 - 70 * (t + 0.18):.0f}" y2="{-520 * (t + 0.18):.0f}" stroke="#c9c9d2" stroke-width="7"/>'
                      f'<line x1="{90 - 70 * t:.0f}" y1="{-520 * t:.0f}" x2="{-90 + 70 * (t + 0.18):.0f}" y2="{-520 * (t + 0.18):.0f}" stroke="#c9c9d2" stroke-width="7"/>'
                      for t in (0.0, 0.18, 0.36, 0.54, 0.72))
            + '<rect x="-60" y="-40" width="120" height="40" rx="6" fill="url(#metal)"/>'
            '<g transform="translate(-40 -400) rotate(-20)"><rect x="-150" y="-12" width="150" height="90" rx="6" fill="#1d2b44" stroke="#c9c9d2" stroke-width="6"/>'
            '<path d="M-100 -12 v90 M-50 -12 v90 M-150 33 h150" stroke="#4a6a9a" stroke-width="3"/></g>'
            '<g transform="translate(0 -560)">'
            f'{cone}'
            '<rect x="-46" y="-50" width="92" height="90" rx="16" fill="url(#steel)"/>'
            '<circle cx="0" cy="-60" r="36" fill="url(#metal)"/>'
            '<circle cx="18" cy="-4" r="24" fill="#111" stroke="#666" stroke-width="4"/>'
            f'<circle cx="18" cy="-4" r="10" class="fa"><animate attributeName="opacity" values="1;0.4;1" dur="1.2s" repeatCount="indefinite"/></circle>'
            '<circle cx="-10" cy="-70" r="8" fill="#fff" opacity="0.5"/></g>')


def drone() -> str:
    """A small quadcopter; centred on (0,0), ~240 wide. Rotors spin."""
    rotors = "".join(
        f'<rect x="{x - 4}" y="-22" width="8" height="14" fill="#555"/>'
        f'<ellipse cx="{x}" cy="-24" rx="50" ry="6" fill="#ddd" opacity="0.7">'
        f'<animate attributeName="rx" values="50;8;50" dur="0.16s" repeatCount="indefinite"/></ellipse>' for x in (-90, 90))
    return (f'<rect x="-100" y="-12" width="200" height="12" rx="6" fill="#3a3a44"/>{rotors}'
            '<rect x="-46" y="-20" width="92" height="40" rx="14" fill="url(#steel)"/>'
            '<circle cx="0" cy="26" r="13" fill="#111"/><circle cx="0" cy="26" r="5" class="fa"/>')


def monitor(w: float, h: float, screen: str) -> str:
    """A desk monitor; (0,0) = top-left of the bezel; `screen` in screen coordinates."""
    return (f'{shadow(w / 2, h + 110, w * 0.35, 18)}'
            f'<rect x="{w / 2 - 30}" y="{h}" width="60" height="80" fill="url(#metal)"/>'
            f'<rect x="{w / 2 - 130}" y="{h + 76}" width="260" height="24" rx="10" fill="url(#metal)"/>'
            f'<rect x="0" y="0" width="{w}" height="{h}" rx="24" fill="url(#metal)" stroke="#fff" stroke-opacity="0.3" stroke-width="4"/>'
            f'<rect x="18" y="18" width="{w - 36}" height="{h - 36}" rx="10" fill="url(#screen)"/>'
            f'<g transform="translate(18 18)">{screen}</g>'
            f'<circle cx="{w / 2}" cy="{h - 9}" r="4" fill="#3ddc84"/>')


def trophy() -> str:
    """A gold trophy cup; (0,0) = base centre, ~300 tall."""
    return (f'{shadow(0, 8, 110, 14)}'
            '<rect x="-80" y="-40" width="160" height="40" rx="8" fill="#5a3a20"/>'
            f'<rect x="-50" y="-70" width="100" height="32" rx="6" fill="{GOLD}"/>'
            f'<rect x="-14" y="-140" width="28" height="74" fill="{GOLD}"/>'
            f'<path d="M-100 -290 h200 q0 130 -100 150 q-100 -20 -100 -150 z" fill="{GOLD}"/>'
            f'<path d="M-100 -270 q-60 0 -50 50 q10 40 70 40 M100 -270 q60 0 50 50 q-10 40 -70 40" fill="none" stroke="{GOLD}" stroke-width="14"/>'
            '<path d="M-70 -270 q0 80 50 110" fill="none" stroke="#fff" stroke-opacity="0.45" stroke-width="12" stroke-linecap="round"/>'
            '<path d="M0 -250 l10 22 l24 2 l-18 16 l6 24 l-22 -13 l-22 13 l6 -24 l-18 -16 l24 -2 z" fill="#b8902e"/>')


def cash_stack(n: int) -> str:
    """A stack of n bundles of banknotes; (0,0) = bottom centre, each bundle 30 tall, 300 wide."""
    out = []
    for k in range(n):
        y = -30 * (k + 1)
        out.append(f'<rect x="-150" y="{y}" width="300" height="28" rx="4" fill="#4f9a62"/>'
                   f'<rect x="-150" y="{y}" width="300" height="8" rx="3" fill="#7cc48c"/>'
                   f'<rect x="-30" y="{y}" width="60" height="28" fill="#e9e1c4"/>')
    return f'{shadow(0, 6, 190, 18)}{"".join(out)}'


def ground(y0: float = 640, y1: float = 830) -> str:
    return (f'<rect x="0" y="{y0}" width="1000" height="{y1 - y0}" fill="#6a3f2a"/>'
            f'<rect x="0" y="{y0}" width="1000" height="14" fill="#8a5636"/>'
            f'<rect x="0" y="{y1 - 40}" width="1000" height="40" fill="#000" opacity="0.15"/>')


def qmark(x: float, y: float, b: float, s: float = 1) -> str:
    return pop(x, y, f'<g transform="scale({s})"><circle r="44" fill="#fff"/>'
                     '<text y="27" font-size="76" font-weight="700" text-anchor="middle" style="fill:#0a0a0a">?</text></g>', b)


# 1. Hook: he beat Silicon Valley's sharpest minds at a game of lying ---------------------------------
TX = [-320, -160, 0, 160, 320]
hook_cards = "".join(
    flip(x, 30 + abs(x) * 0.04, 0.55, "mafia", 1.1) if x == 0 else
    f'<g transform="translate({x} {30 + abs(x) * 0.04}) scale(0.55)">{card_back()}</g>' for x in TX)
save(SLUG, "hook", f"""
{lamp(500, 0, 1)}
<circle cx="500" cy="380" r="210" class="fa" opacity="0" filter="url(#soft)"><animate attributeName="opacity" values="0;0.55;0.35" begin="1.3s" dur="0.8s" fill="freeze"/></circle>
{place(500, 640, 1, table_with_players(5, 400, hook_cards, stephens_at=2))}
{qmark(180, 300, 1.7, 0.8)}{qmark(340, 270, 1.9, 0.8)}{qmark(660, 270, 2.1, 0.8)}{qmark(820, 300, 2.3, 0.8)}
{badge(500, 900, "SECRETLY MAFIA", 1.5)}
""")

# 2. Co-founder and chairman of the defense company Anduril -------------------------------------------
save(SLUG, "anduril", f"""
{ground(700, 830)}
{place(680, 790, 1.0, tower(sweep="150;205;150"))}
{bob(place(380, 220, 0.9, drone()), 14, 2.4)}
{pop(250, 790, standing(TRAE), 0.3)}
{appear(label(500, 910, "Co-founder of Anduril", 50), 0.8)}
""")

# 3. Founders Fund filmed tech leaders playing Mafia ---------------------------------------------------
sightline = ('<path d="M390 375 L560 330 M390 375 L640 520" class="nf sa" stroke-width="5" stroke-dasharray="14 12" opacity="0.7">'
             '<animate attributeName="stroke-dashoffset" from="0" to="-52" dur="0.8s" repeatCount="indefinite"/></path>')
save(SLUG, "filmed", f"""
{lamp(680, 0, 0.85)}
{place(690, 560, 0.85, table_with_players(4, 330, "".join(f'<g transform="translate({x} 26) scale(0.45)">{card_back()}</g>' for x in (-210, -70, 70, 210))))}
{sightline}
{place(200, 800, 0.95, camera())}
{badge(500, 905, "FILMED IN JUNE", 1.2)}
""")

# 4. Players included Sam Altman, Palmer Luckey and Moxie Marlinspike ----------------------------------
def tent(text: str) -> str:
    return ('<path d="M-125 0 L-110 -70 H110 L125 0 z" fill="url(#paper)"/>'
            '<path d="M-125 0 H125" stroke="#000" stroke-opacity="0.2" stroke-width="4"/>'
            f'<text x="0" y="-22" font-size="36" font-weight="700" text-anchor="middle" style="fill:#111">{text}</text>')


save(SLUG, "players", f"""
{lamp(500, 0, 0.8)}
{pop(200, 600, place(0, 0, 1.12, bust(5, "fa2")), 0.1)}
{pop(500, 600, place(0, 0, 1.12, bust(4, "fa2", tieless=True)), 0.3)}
{pop(800, 600, place(0, 0, 1.12, bust(7, "fa2", tieless=True)), 0.5)}
{shadow(500, 790, 470, 22)}
<rect x="20" y="580" width="960" height="190" rx="12" fill="{WOOD}"/>
<rect x="20" y="580" width="960" height="26" rx="10" fill="{WOOD_L}"/>
<rect x="50" y="630" width="900" height="120" rx="8" fill="{WOOD_D}" opacity="0.5"/>
{pop(200, 598, tent("ALTMAN"), 0.9)}
{pop(500, 598, tent("LUCKEY"), 1.2)}
{pop(800, 598, tent("MARLINSPIKE"), 1.5)}
""")

# 5. A few players are secretly mafia; everyone else must find them ------------------------------------
kinds = ["town", "mafia", "town", "town", "town", "mafia"]
grid = "".join(flip(230 + (k % 3) * 270, 270 + (k // 3) * 330, 1.5, kinds[k], 0.4 + k * 0.3, (-6, 4, -3, 5, -4, 6)[k])
               for k in range(6))
lens = ('<circle r="95" fill="#bfe3ff" opacity="0.18" stroke="#e4e4ea" stroke-width="18"/>'
        '<path d="M-60 -50 q20 -30 56 -36" fill="none" stroke="#fff" stroke-opacity="0.6" stroke-width="10" stroke-linecap="round"/>'
        '<rect x="62" y="62" width="40" height="150" rx="16" fill="#3a2a20" transform="rotate(-45 62 62)"/>')
save(SLUG, "rules", f"""
{grid}
<g opacity="0">{fade(2.3)}<g><animateMotion path="M150 600 C 300 350, 700 700, 820 330 S 400 200, 150 600" begin="2.3s" dur="5s" repeatCount="indefinite"/>{lens}</g></g>
{appear(label(500, 905, "Everyone else must find the mafia", 46), 2.1)}
""")

# 6. Stephens was secretly mafia, and he won ------------------------------------------------------------
confetti = "".join(
    f'<rect x="{x}" y="-40" width="18" height="30" rx="4" class="{c}" opacity="0">'
    f'<animate attributeName="opacity" values="0;1;1;0" begin="{1.4 + (k % 5) * 0.25}s" dur="2.4s" repeatCount="indefinite"/>'
    f'<animateTransform attributeName="transform" type="translate" from="0 0" to="{(k % 3 - 1) * 40} 760" begin="{1.4 + (k % 5) * 0.25}s" dur="2.4s" repeatCount="indefinite"/></rect>'
    for k, (x, c) in enumerate(zip(range(60, 1000, 70), ["fa", "fa2", "fw"] * 5)))
save(SLUG, "won", f"""
<polygon points="440,0 560,0 760,760 240,760" fill="#fff" opacity="0.07"/>
{confetti}
{place(500, 700, 1.5, bust(TRAE))}
<rect x="60" y="690" width="880" height="110" rx="12" fill="{WOOD}"/><rect x="60" y="690" width="880" height="22" rx="10" fill="{WOOD_L}"/>
{shadow(500, 810, 420, 20)}
{flip(790, 470, 1.5, "mafia", 0.6, 10)}
{pop(205, 690, trophy(), 1.3)}
{badge(500, 900, "MAFIA WINS", 1.6)}
""")

# 7. He took over the conversation and steered questions away from himself -------------------------------
def deflect(x0: float, y0: float, x1: float, y1: float, b: float) -> str:
    path = f"M{x0} {y0} Q 300 160 {x1} {y1}"
    return (f'<path d="{path}" class="nf sw" stroke-width="4" stroke-dasharray="10 14" opacity="0.35"/>'
            f'<g opacity="0">{fade(b, 0.2)}<g><animateMotion path="{path}" begin="{b}s" dur="1.8s" repeatCount="indefinite"/>'
            '<circle r="34" class="fa2"/><text y="22" font-size="60" font-weight="700" text-anchor="middle" style="fill:#0a0a0a">?</text></g></g>')


bubble = ('<path d="M-150 -90 h300 q30 0 30 30 v100 q0 30 -30 30 h-200 l-60 50 l10 -50 h-50 q-30 0 -30 -30 v-100 q0 -30 30 -30 z" fill="url(#paper)"/>'
          + "".join(f'<circle cx="{-60 + k * 60}" cy="-5" r="18" class="fa"><animate attributeName="opacity" values="0.2;1;0.2" begin="{k * 0.2}s" dur="0.9s" repeatCount="indefinite"/></circle>' for k in range(3)))
save(SLUG, "steer", f"""
{place(240, 690, 1.3, bust(TRAE))}
{place(560, 690, 0.78, bust(1))}{place(720, 690, 0.78, bust(6))}{place(880, 690, 0.78, bust(0))}
<rect x="20" y="680" width="960" height="120" rx="12" fill="{WOOD}"/><rect x="20" y="680" width="960" height="22" rx="10" fill="{WOOD_L}"/>
{shadow(500, 810, 460, 20)}
{pop(330, 190, bubble, 0.3)}
{deflect(880, 470, 560, 470, 0.8)}{deflect(720, 470, 880, 470, 1.4)}{deflect(560, 470, 720, 470, 2.0)}
{appear(label(500, 905, "Questions go to everyone else", 46), 1.0)}
""")

# 8. But here's the part most people miss: finding hidden people was his job -----------------------------
CROWD = [(120, 1), (310, 6), (500, 4), (690, 0), (880, 5)]
crowd = "".join(place(x, 800, 0.85, standing(i, "fa2")) for x, i in CROWD)
reticle = ('<g><animateTransform attributeName="transform" type="translate" '
           'values="120 0;500 0;310 0;880 0;690 0;690 0" keyTimes="0;0.2;0.4;0.6;0.8;1" begin="0.3s" dur="2.4s" fill="freeze"/>'
           '<g class="nf sa" stroke-width="12" stroke-linecap="round">'
           '<path d="M-115 360 v-60 h60 M55 300 h60 v60 M-115 760 v60 h60 M55 820 h60 v-60"/></g></g>')
save(SLUG, "hidden", f"""
{crowd}
<rect x="575" y="300" width="230" height="520" rx="20" class="fa" opacity="0"><animate attributeName="opacity" values="0;0.3;0.18" begin="2.7s" dur="0.6s" fill="freeze"/></rect>
{reticle}
{pop(690, 240, f'<g transform="translate(0 30)">{fedora(1)}</g>', 2.8)}
{badge(500, 905, "HIS OLD JOB", 3.1)}
""")

# 9. In US intelligence he built tools to match Arabic and Persian names --------------------------------
SPELL = ["Mohammed", "Muhammad", "Mohamad", "Muhammed"]
rows = "".join(
    f'<g opacity="0">{fade(0.3 + k * 0.3)}<rect x="30" y="{40 + k * 112}" width="300" height="84" rx="14" fill="#fff" fill-opacity="0.1" stroke="#fff" stroke-opacity="0.3" stroke-width="3"/>'
    f'<text x="180" y="{95 + k * 112}" font-size="40" text-anchor="middle" fill="#fff">{name}</text></g>'
    + draw(f"M330 {82 + k * 112} C 420 {82 + k * 112}, 420 250, 500 250", 1.6 + k * 0.15, 0.5, "nf sa", 6)
    for k, name in enumerate(SPELL))
match = pop(590, 250, ('<rect x="-90" y="-130" width="180" height="260" rx="20" fill="url(#paper)"/>'
                       f'{place(0, 40, 0.55, bust(3, "fa"))}'
                       '<rect x="-60" y="70" width="120" height="14" rx="7" fill="#c9c5ba"/><rect x="-60" y="96" width="80" height="14" rx="7" fill="#c9c5ba"/>'), 2.3)
save(SLUG, "names", f"""
{place(100, 110, 1, monitor(800, 560, rows + match + pop(720, 250, '<circle r="34" fill="#3ddc84"/><path d="M-15 0 l10 12 l20 -24" fill="none" stroke="#fff" stroke-width="9" stroke-linecap="round" stroke-linejoin="round"/>', 2.8)))}
{appear(label(500, 900, "One person, many spellings", 48), 2.6)}
""")

# 10. Then he joined Palantir, working on defense and intelligence ---------------------------------------
NODES = [(90, 90), (230, 60), (330, 170), (160, 230), (280, 310), (80, 330), (380, 290), (200, 140)]
EDGES = [(0, 1), (1, 2), (0, 7), (7, 3), (3, 4), (4, 6), (2, 6), (3, 5), (7, 2), (5, 4)]
graph = ("".join(draw(f"M{NODES[a][0]} {NODES[a][1]} L{NODES[b][0]} {NODES[b][1]}", 0.4 + k * 0.12, 0.3, "nf sa", 4)
                 for k, (a, b) in enumerate(EDGES))
         + "".join(f'<circle cx="{x}" cy="{y}" r="14" class="{"fa2" if k == 4 else "fw"}" opacity="0">{fade(0.3 + k * 0.1, 0.2)}'
                   + ('<animate attributeName="r" values="14;22;14" dur="1s" begin="1.8s" repeatCount="indefinite"/>' if k == 4 else '')
                   + '</circle>' for k, (x, y) in enumerate(NODES)))
mapbg = ('<path d="M20 250 q60 -80 140 -60 q60 -60 140 -20 q60 10 100 80 l-30 100 q-100 30 -180 0 q-90 20 -150 -40 z" fill="#fff" opacity="0.06"/>'
         + "".join(f'<line x1="{x}" y1="0" x2="{x}" y2="380" stroke="#fff" stroke-opacity="0.06" stroke-width="2"/>' for x in range(0, 440, 55)))
docs = "".join(f'<g opacity="0">{fade(0.5 + k * 0.3)}<rect x="20" y="{30 + k * 110}" width="240" height="84" rx="10" fill="#fff" fill-opacity="0.1"/>'
               f'<rect x="40" y="{52 + k * 110}" width="{160 - k * 30}" height="12" rx="6" fill="#fff" opacity="0.5"/>'
               f'<rect x="40" y="{78 + k * 110}" width="{190 - k * 20}" height="12" rx="6" fill="#fff" opacity="0.25"/></g>' for k in range(3))
save(SLUG, "palantir", f"""
{place(40, 170, 1, monitor(480, 420, mapbg + graph))}
{place(580, 230, 0.95, monitor(300, 380, docs + '<rect x="20" y="360" width="240" height="0"/>'))}
<rect x="20" y="770" width="960" height="40" rx="10" fill="{WOOD}"/>
<rect x="300" y="735" width="300" height="34" rx="8" fill="url(#steel)"/>
{appear(label(500, 900, "Palantir, 2008", 52), 1.2)}
""")

# 11. In 2017 he co-founded Anduril with Palmer Luckey ---------------------------------------------------
blueprint = ('<rect x="-170" y="-230" width="340" height="300" rx="10" fill="#1d3a66" stroke="#e4e4ea" stroke-width="8"/>'
             + "".join(f'<line x1="{-170 + k * 34}" y1="-230" x2="{-170 + k * 34}" y2="70" stroke="#fff" stroke-opacity="0.08" stroke-width="2"/>' for k in range(10))
             + draw("M-50 40 L-14 -170 L14 -170 L50 40", 0.8, 0.8, "nf sw", 6)
             + draw("M-40 0 L30 -60 M40 0 L-30 -60 M-30 -80 L22 -130", 1.4, 0.6, "nf sw", 4)
             + draw("M-26 -170 h52 v-40 h-52 z", 1.8, 0.4, "nf sw", 6)
             + '<path d="M-150 70 l-30 170 M150 70 l30 170 M0 70 v170" stroke="#6b4a32" stroke-width="14" stroke-linecap="round"/>')
save(SLUG, "founded", f"""
{appear('<text x="500" y="190" font-size="170" text-anchor="middle" class="display fa">2017</text>', 0.2)}
{place(500, 560, 1, blueprint)}
{pop(180, 810, standing(TRAE), 0.4)}
{pop(820, 810, standing(4, tieless=True), 0.6)}
{appear(label(500, 905, "Co-founded with Palmer Luckey", 46), 1.2)}
""")

# 12. Its first big project: sensor towers that spot people crossing the border -------------------------
fence = "".join(f'<rect x="{x}" y="600" width="10" height="120" fill="#5a5a64"/>' for x in range(470, 1000, 34))
walker = ('<g><animateTransform attributeName="transform" type="translate" values="0 0;-90 0" dur="4s" fill="freeze"/>'
          f'{place(820, 760, 0.3, standing(1, "fa2", tieless=True))}'
          '<rect x="770" y="570" width="100" height="200" rx="8" class="nf sa" stroke-width="8" opacity="0">'
          '<animate attributeName="opacity" values="0;1;0.4;1" begin="1.6s" dur="0.6s" fill="freeze"/></rect></g>')
save(SLUG, "towers", f"""
<circle cx="110" cy="140" r="55" fill="#ffd36b" opacity="0.5"/>
{ground(640, 830)}
{fence}
<rect x="460" y="610" width="540" height="10" fill="#5a5a64"/>
{walker}
{place(260, 790, 1.0, tower(sweep="-6;24;-6", dur=3.2))}
{appear(label(500, 905, "Towers that spot people", 48), 1.9)}
""")

# 13. This May investors valued Anduril at $61B, double the year before ----------------------------------
def growing(x: float, n: int, b: float) -> str:
    h = 30 * n + 10
    return (f'<defs><clipPath id="g{x:.0f}"><rect x="{x - 200}" y="800" width="400" height="0">'
            f'<animate attributeName="y" from="800" to="{800 - h}" begin="{b}s" dur="0.9s" fill="freeze"/>'
            f'<animate attributeName="height" from="0" to="{h}" begin="{b}s" dur="0.9s" fill="freeze"/></rect></clipPath></defs>'
            f'<g clip-path="url(#g{x:.0f})">{place(x, 790, 1, cash_stack(n))}</g>')


save(SLUG, "valuation", f"""
{growing(270, 9, 0.2)}
{growing(700, 18, 0.8)}
{appear('<text x="270" y="460" font-size="100" text-anchor="middle" class="display fw">$30.5B</text>', 0.8)}
{appear('<text x="700" y="200" font-size="140" text-anchor="middle" class="display fa">$61B</text>', 1.6)}
{badge(500, 900, "DOUBLED IN A YEAR", 2.0)}
""")
