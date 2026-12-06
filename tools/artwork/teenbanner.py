#!/usr/bin/env python3
"""MeckMinecraft tech banner (1600x400): neon grid floor, circuit traces,
server racks and pixel robots. Writes <out>/meckminecraft-banner.svg."""
import math, random, sys

OUT = sys.argv[1] if len(sys.argv) > 1 else "out"
W, H = 1600, 400
HORIZON = 286
rnd = random.Random(7)

IND, CYA, VIO = "#818cf8", "#3fd8e8", "#a78bfa"


def pix(rows, pal, ox, oy, s):
    """Pixel sprite -> merged SVG rects."""
    out = []
    for j, row in enumerate(rows):
        i = 0
        while i < len(row):
            ch = row[i]
            if ch == '.':
                i += 1; continue
            k = i
            while k + 1 < len(row) and row[k + 1] == ch:
                k += 1
            out.append(f'<rect x="{ox + i * s}" y="{oy + j * s}" width="{(k - i + 1) * s}" height="{s}" fill="{pal[ch]}"/>')
            i = k + 1
    return "\n".join(out)


# ---------------------------------------------------------------- sprites
# big friendly robot holding a grass block (24 x 32)
BIG = [
    "...........aa...........",
    "...........RR...........",
    "...........mm...........",
    "......kkkkkkkkkkkk......",
    ".....kMMMMMMMMMMMMk.....",
    "....kMLLLLLLLLLLLLMk....",
    "...kkMLvvvvvvvvvvLMkk...",
    "...kdMLvEEvvvvEEvLMdk...",
    "...kdMLvEEvvvvEEvLMdk...",
    "....kMLvvvvvvvvvvLMk....",
    "....kMLLLLggggLLLLMk....",
    ".....kMMMMMMMMMMMMk.....",
    ".......kkkmmmmkkk.......",
    "....kkkkkkkkkkkkkkkk....",
    "...kMMMMMMMMMMMMMMMMk...",
    "..kkMLLLLLLLLLLLLLLMkk..",
    ".kSSkMLLLccccccLLLMkSSk.",
    ".kSSkMLLcCCCCCCcLLMkSSk.",
    ".kSSkMLLcCCWWCCcLLMkSSk.",
    ".kSSkMLLcCCWWCCcLLMkSSk.",
    ".kSSkMLLcCCCCCCcLLMkSSk.",
    ".kHHkMLLLccccccLLLMkHHk.",
    ".kHHkMLLLLLLLLLLLLMkHHk.",
    "..kk.kMMMMMMMMMMMMk.kk..",
    "......kkkkkkkkkkkk......",
    "......kMMk....kMMk......",
    "......kMMk....kMMk......",
    "......kddk....kddk......",
    ".....kkMMkk..kkMMkk.....",
    ".....kMMMMk..kMMMMk.....",
    ".....kkkkkk..kkkkkk.....",
    "........................",
]
BIG_PAL = {
    "k": "#0b0e14", "M": "#8a96a8", "L": "#b8c3d3", "d": "#5d6878", "m": "#6b7688",
    "v": "#0e2a30", "E": CYA, "g": "#5d6878", "a": "#ff5a6a", "R": "#c9c2b6",
    "S": "#6b7688", "H": "#4a5466", "c": "#3b3f8a", "C": IND, "W": "#eef0ff",
}
# grass block in the robot's hands (8 x 8)
GRASS = [
    "kkkkkkkk",
    "kGGGGGGk",
    "kGgGGgGk",
    "kgDgDgDk",
    "kDDdDDDk",
    "kDdDDdDk",
    "kDDDdDDk",
    "kkkkkkkk",
]
GRASS_PAL = {"k": "#0b0e14", "G": "#7dcc52", "g": "#5fae3a", "D": "#8a5a33", "d": "#6b4426"}

# hovering drone (14 x 7)
DRONE = [
    "pppp......pppp",
    "..k........k..",
    "..kkkkkkkkkk..",
    ".kMMMMMMMMMMk.",
    "kMMvvEEEEvvMMk",
    ".kMMMMMMMMMMk.",
    "..kkkkkkkkkk..",
]
DRONE_PAL = {"p": "#c7d2fe", "k": "#0b0e14", "M": "#8a96a8", "v": "#0e2a30", "E": CYA}

# small walking robot with a pickaxe (12 x 16)
SMALL = [
    "....kkkk....",
    "...kMMMMk...",
    "..kMvvvvMk..",
    "..kMvEvEMk..",
    "..kMMMMMMk..",
    "...kkkkkk...",
    "..kLLLLLLk.T",
    ".kLLcCCcLLkT",
    ".kMLcCCcLMTT",
    ".kMLLLLLLMk.",
    "..kkkkkkkk..",
    "...kMk.kMk..",
    "...kMk.kMk..",
    "..kkMk.kMkk.",
    "..kMMk.kMMk.",
    "..kkkk.kkkk.",
]
SMALL_PAL = {"k": "#0b0e14", "M": "#8a96a8", "L": "#b8c3d3", "v": "#0e2a30", "E": "#7cf04a",
             "c": "#2a5a3a", "C": "#7cf04a", "T": "#d9a441"}


def rack(x, y, w, h):
    out = [f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="4" fill="#141a28" stroke="#2c3550" stroke-width="2"/>']
    for k, yy in enumerate(range(y + 10, y + h - 14, 18)):
        out.append(f'<rect x="{x + 8}" y="{yy}" width="{w - 16}" height="12" rx="2" fill="#1c2436"/>')
        for i in range(3):
            col = [CYA, "#7cf04a", "#ffd24a", IND][(k + i * 3) % 4]
            on = rnd.random() > .25
            out.append(f'<rect x="{x + 14 + i * 9}" y="{yy + 4}" width="5" height="4" fill="{col}" opacity="{1 if on else .25}"'
                       + (' filter="url(#soft)"' if on else '') + '/>')
        out.append(f'<rect x="{x + w - 40}" y="{yy + 5}" width="26" height="2" fill="#3b4660"/>')
    return "\n".join(out)


def circuits(x0, x1, y0, y1, n, col):
    out = []
    for _ in range(n):
        x = rnd.randrange(x0, x1, 8); y = rnd.randrange(y0, y1, 8)
        pts = [(x, y)]
        for _ in range(rnd.randint(2, 4)):
            if rnd.random() < .5:
                x += rnd.choice((-1, 1)) * rnd.randrange(24, 96, 8)
            else:
                y += rnd.choice((-1, 1)) * rnd.randrange(16, 56, 8)
            x = max(x0, min(x1, x)); y = max(y0, min(y1, y))
            pts.append((x, y))
        d = "M" + " L".join(f"{a},{b}" for a, b in pts)
        out.append(f'<path d="{d}" fill="none" stroke="{col}" stroke-width="2" opacity=".35"/>')
        for a, b in (pts[0], pts[-1]):
            out.append(f'<circle cx="{a}" cy="{b}" r="3.5" fill="#0f131b" stroke="{col}" stroke-width="2" opacity=".6"/>')
    return "\n".join(out)


def grid_floor():
    out = []
    vx = 800
    for i in range(-30, 31):
        x2 = vx + i * 70
        out.append(f'<line x1="{vx + i * 6}" y1="{HORIZON}" x2="{x2}" y2="{H}" />')
    y = HORIZON
    step = 4
    while y < H:
        out.append(f'<line x1="0" y1="{y:.1f}" x2="{W}" y2="{y:.1f}" />')
        step *= 1.35
        y += step
    return "\n".join(out)


MAG, LIME, YEL = "#ff3df0", "#a3ff3d", "#ffd24a"

PAD = [
    ".kkkkkkkkkkkk.",
    "kPPPPPPPPPPPPk",
    "kPPwPPPPPPyPPk",
    "kPwwwPPPPgPrPk",
    "kPPwPPPPPPbPPk",
    "kPPPPkkkkPPPPk",
    ".kkkk....kkkk.",
]
PAD_PAL = {"k": "#0b0e14", "P": "#2a2d3a", "w": "#eef0ff", "y": YEL, "g": LIME, "r": "#ff5a6a", "b": CYA}
GOLD = ["kkkkkkkk", "kYYYYYyk", "kYyYYYyk", "kYYYyYYk", "kYYYYYYk", "kyYYyYYk", "kYYYYYyk", "kkkkkkkk"]
GOLD_PAL = {"k": "#0b0e14", "Y": YEL, "y": "#c9a01a"}


def build():
    s = []
    s.append(f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}">
<title>MeckMinecraft</title>
<defs>
<linearGradient id="sky" x1="0" y1="0" x2="0" y2="1">
  <stop offset="0" stop-color="#0b0220"/><stop offset=".6" stop-color="#25073f"/><stop offset="1" stop-color="#3d0b55"/></linearGradient>
<linearGradient id="sunfill" x1="0" y1="0" x2="0" y2="1">
  <stop offset="0" stop-color="{YEL}"/><stop offset=".55" stop-color="#ff7a3d"/><stop offset="1" stop-color="{MAG}"/></linearGradient>
<mask id="sunmask"><rect x="0" y="0" width="{W}" height="{H}" fill="#fff"/>
  {''.join(f'<rect x="0" y="{HORIZON - 70 + i * 13 + i * i}" width="{W}" height="{3 + i}" fill="#000"/>' for i in range(6))}
  <rect x="0" y="{HORIZON}" width="{W}" height="{H}" fill="#000"/></mask>
<linearGradient id="floorfade" x1="0" y1="0" x2="0" y2="1">
  <stop offset="0" stop-color="#fff" stop-opacity=".1"/><stop offset=".4" stop-color="#fff" stop-opacity=".7"/>
  <stop offset="1" stop-color="#fff" stop-opacity="1"/></linearGradient>
<mask id="floormask"><rect x="0" y="{HORIZON}" width="{W}" height="{H - HORIZON}" fill="url(#floorfade)"/></mask>
<linearGradient id="title" x1="0" y1="0" x2="1" y2="0">
  <stop offset="0" stop-color="{LIME}"/><stop offset=".5" stop-color="{CYA}"/><stop offset="1" stop-color="#7aa8ff"/></linearGradient>
<linearGradient id="bar" x1="0" y1="0" x2="1" y2="0">
  <stop offset="0" stop-color="{LIME}"/><stop offset=".5" stop-color="{CYA}"/><stop offset="1" stop-color="{MAG}"/></linearGradient>
<filter id="glow" x="-20%" y="-40%" width="140%" height="180%">
  <feGaussianBlur stdDeviation="7" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>
<filter id="soft" x="-200%" y="-200%" width="500%" height="500%">
  <feGaussianBlur stdDeviation="2.5" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>
<radialGradient id="halo"><stop offset="0" stop-color="{MAG}" stop-opacity=".35"/><stop offset=".6" stop-color="{MAG}" stop-opacity=".08"/><stop offset="1" stop-color="{MAG}" stop-opacity="0"/></radialGradient>
</defs>
<rect width="{W}" height="{H}" fill="url(#sky)"/>""")
    for _ in range(80):
        x, y = rnd.randrange(W), rnd.randrange(HORIZON - 40)
        r = rnd.choice((1, 1.5, 2))
        s.append(f'<rect x="{x}" y="{y}" width="{r}" height="{r}" fill="#fff" opacity="{rnd.uniform(.2, .9):.2f}"/>')
    # synthwave sun on the right
    s.append(f'<circle cx="1390" cy="{HORIZON}" r="200" fill="{MAG}" opacity=".18" filter="url(#glow)"/>')
    s.append(f'<circle cx="1390" cy="{HORIZON}" r="150" fill="url(#sunfill)" mask="url(#sunmask)"/>')
    # floor grid
    s.append(f'<rect x="0" y="{HORIZON}" width="{W}" height="{H - HORIZON}" fill="#12031f"/>')
    s.append(f'<g stroke="{MAG}" stroke-width="2" mask="url(#floormask)">{grid_floor()}</g>')
    s.append(f'<line x1="0" y1="{HORIZON}" x2="{W}" y2="{HORIZON}" stroke="{MAG}" stroke-width="3" filter="url(#soft)"/>')
    # floating blocks + jumping robot with speed lines (right)
    s.append('<g shape-rendering="crispEdges">' + pix(GRASS, GRASS_PAL, 1180, 230, 8) + '</g>')
    s.append('<g shape-rendering="crispEdges">' + pix(GOLD, GOLD_PAL, 1540, 160, 6) + '</g>')
    s.append('<g shape-rendering="crispEdges">' + pix(GRASS, GRASS_PAL, 1470, 250, 8) + '</g>')
    s.append(f'<path d="M1250,214 Q1330,40 1440,170" fill="none" stroke="#fff" stroke-width="3" stroke-dasharray="2 12" stroke-linecap="round" opacity=".8"/>')
    for i, (x, y) in enumerate(((1300, 128), (1290, 146), (1306, 164))):
        s.append(f'<rect x="{x - 60 + i * 8}" y="{y}" width="{46 - i * 8}" height="4" rx="2" fill="{CYA}" opacity=".8"/>')
    s.append('<g shape-rendering="crispEdges" transform="rotate(-12 1360 160)">' + pix(SMALL, SMALL_PAL, 1312, 96, 8) + '</g>')
    # drone with headphones-less scanner, upper middle-right
    s.append('<g shape-rendering="crispEdges">' + pix(DRONE, DRONE_PAL, 1460, 34, 6) + '</g>')
    # big robot left with headset and gamepad
    s.append(f'<circle cx="180" cy="220" r="200" fill="url(#halo)"/>')
    s.append(f'<ellipse cx="180" cy="{HORIZON + 96}" rx="110" ry="12" fill="#000" opacity=".55"/>')
    s.append('<g shape-rendering="crispEdges">' + pix(BIG, BIG_PAL, 84, 112, 8) + '</g>')
    hs = [(96, 128, 8, 32), (96, 120, 176, 8), (264, 128, 8, 32),
          (86, 156, 26, 44), (256, 156, 26, 44)]
    for x, y, w, h in hs:
        s.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{MAG}" stroke="#0b0e14" stroke-width="4" shape-rendering="crispEdges"/>')
    s.append(f'<rect x="92" y="164" width="14" height="28" fill="#ff9af6" shape-rendering="crispEdges"/>')
    s.append(f'<path d="M100,200 V214 H150" fill="none" stroke="#0b0e14" stroke-width="10"/>')
    s.append(f'<path d="M100,200 V214 H150" fill="none" stroke="{MAG}" stroke-width="5"/>')
    s.append(f'<rect x="146" y="206" width="14" height="16" rx="3" fill="{LIME}" stroke="#0b0e14" stroke-width="3"/>')
    s.append('<g shape-rendering="crispEdges">' + pix(PAD, PAD_PAL, 124, 236, 8) + '</g>')
    for ex in (84 + 8 * 8, 84 + 14 * 8):
        s.append(f'<rect x="{ex}" y="{112 + 7 * 8}" width="16" height="16" fill="{CYA}" opacity=".7" filter="url(#glow)"/>')
    # text
    s.append('<g font-family="Lato, \'DejaVu Sans\', sans-serif">')
    s.append(f'<text x="356" y="138" font-size="26" font-weight="900" letter-spacing="7" fill="{LIME}">ZOCKEN · BAUEN · CODEN</text>')
    s.append('<g transform="skewX(-9) translate(34 0)">')
    s.append(f'<text x="350" y="240" font-size="112" font-weight="900" fill="{MAG}" transform="translate(7 7)">MeckMinecraft</text>')
    s.append(f'<text x="350" y="240" font-size="112" font-weight="900" fill="url(#title)" stroke="#0b0220" stroke-width="5" paint-order="stroke">MeckMinecraft</text>')
    s.append('</g>')
    # call to action pill
    s.append(f'<rect x="356" y="266" width="404" height="50" rx="25" fill="{MAG}" filter="url(#soft)"/>')
    s.append(f'<polygon points="382,280 382,302 400,291" fill="#fff"/>')
    s.append(f'<text x="412" y="300" font-size="27" font-weight="900" fill="#fff">JOIN: meckminecraft.de</text>')
    s.append('</g>')
    # sticker badge
    pts = []
    for i in range(24):
        r = 74 if i % 2 == 0 else 63
        a = math.pi * 2 * i / 24
        pts.append(f"{1196 + r * math.cos(a):.1f},{92 + r * math.sin(a):.1f}")
    s.append(f'<g transform="rotate(-12 1196 92)"><polygon points="{" ".join(pts)}" fill="{YEL}" stroke="#0b0220" stroke-width="4"/>')
    s.append('<g font-family="Lato, \'DejaVu Sans\', sans-serif" text-anchor="middle" fill="#0b0220">')
    s.append('<text x="1196" y="86" font-size="40" font-weight="900">14</text>')
    s.append('<text x="1196" y="108" font-size="15" font-weight="900">SPIELE &amp;</text>')
    s.append('<text x="1196" y="125" font-size="15" font-weight="900">WELTEN</text></g></g>')
    s.append(f'<rect x="0" y="{H - 6}" width="{W}" height="6" fill="url(#bar)"/>')
    s.append(f'<rect x="0" y="0" width="{W}" height="4" fill="url(#bar)"/>')
    s.append('</svg>')
    return "\n".join(s)


open(f"{OUT}/meckminecraft-banner.svg", "w").write(build())
print("ok")
