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


def build():
    s = []
    s.append(f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}">
<title>MeckMinecraft</title>
<defs>
<linearGradient id="sky" x1="0" y1="0" x2="0" y2="1">
  <stop offset="0" stop-color="#090b12"/><stop offset=".72" stop-color="#121733"/><stop offset="1" stop-color="#0a0d18"/></linearGradient>
<radialGradient id="sun" cx="0.5" cy="1" r="0.6">
  <stop offset="0" stop-color="{VIO}" stop-opacity=".55"/><stop offset=".5" stop-color="{IND}" stop-opacity=".15"/>
  <stop offset="1" stop-color="{IND}" stop-opacity="0"/></radialGradient>
<linearGradient id="floorfade" x1="0" y1="0" x2="0" y2="1">
  <stop offset="0" stop-color="#fff" stop-opacity="0"/><stop offset=".35" stop-color="#fff" stop-opacity=".55"/>
  <stop offset="1" stop-color="#fff" stop-opacity="1"/></linearGradient>
<mask id="floormask"><rect x="0" y="{HORIZON}" width="{W}" height="{H - HORIZON}" fill="url(#floorfade)"/></mask>
<linearGradient id="title" x1="0" y1="0" x2="1" y2="0">
  <stop offset="0" stop-color="#c7d2fe"/><stop offset=".45" stop-color="{IND}"/><stop offset="1" stop-color="{CYA}"/></linearGradient>
<filter id="glow" x="-20%" y="-40%" width="140%" height="180%">
  <feGaussianBlur stdDeviation="6" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>
<filter id="soft" x="-200%" y="-200%" width="500%" height="500%">
  <feGaussianBlur stdDeviation="2" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>
<radialGradient id="halo"><stop offset="0" stop-color="{IND}" stop-opacity=".28"/><stop offset=".6" stop-color="{IND}" stop-opacity=".08"/><stop offset="1" stop-color="{IND}" stop-opacity="0"/></radialGradient>
<pattern id="scan" width="4" height="4" patternUnits="userSpaceOnUse"><rect width="4" height="1" fill="#000" opacity=".18"/></pattern>
<linearGradient id="beam" x1="0" y1="0" x2="0" y2="1">
  <stop offset="0" stop-color="{CYA}" stop-opacity=".55"/><stop offset="1" stop-color="{CYA}" stop-opacity="0"/></linearGradient>
</defs>
<rect width="{W}" height="{H}" fill="url(#sky)"/>''')
    # stars
    for _ in range(90):
        x, y = rnd.randrange(W), rnd.randrange(HORIZON - 20)
        r = rnd.choice((1, 1, 1.5, 2))
        s.append(f'<rect x="{x}" y="{y}" width="{r}" height="{r}" fill="#c7d2fe" opacity="{rnd.uniform(.2, .8):.2f}"/>')
    # circuit traces (behind everything)
    s.append(circuits(20, 300, 30, 270, 9, IND))
    s.append(circuits(1150, 1580, 20, 250, 10, CYA))
    # horizon glow + floor grid
    s.append(f'<ellipse cx="800" cy="{HORIZON}" rx="900" ry="190" fill="url(#sun)"/>')
    s.append(f'<rect x="0" y="{HORIZON}" width="{W}" height="{H - HORIZON}" fill="#0b0f1f"/>')
    s.append(f'<g stroke="{IND}" stroke-width="1.6" mask="url(#floormask)">{grid_floor()}</g>')
    s.append(f'<line x1="0" y1="{HORIZON}" x2="{W}" y2="{HORIZON}" stroke="{VIO}" stroke-width="2" opacity=".9" filter="url(#soft)"/>')
    # server racks right
    s.append(rack(1250, 96, 120, 200))
    s.append(rack(1384, 70, 130, 226))
    s.append(rack(1528, 120, 90, 176))
    # small robot walking in front of racks
    s.append(f'<ellipse cx="1340" cy="{HORIZON + 64}" rx="50" ry="8" fill="#000" opacity=".45"/>')
    s.append('<g shape-rendering="crispEdges">' + pix(SMALL, SMALL_PAL, 1292, HORIZON - 64 + 64 - 128 + 64, 8) + '</g>')
    # drone with scan beam onto a block
    s.append(f'<polygon points="1166,158 1196,158 1232,{HORIZON + 40} 1130,{HORIZON + 40}" fill="url(#beam)"/>')
    s.append('<g shape-rendering="crispEdges">' + pix(DRONE, DRONE_PAL, 1125, 116, 8) + '</g>')
    s.append('<g shape-rendering="crispEdges">' + pix(GRASS, GRASS_PAL, 1155, HORIZON + 4, 6) + '</g>')
    # big robot left, glow behind
    s.append(f'<circle cx="180" cy="220" r="190" fill="url(#halo)"/>')
    s.append(f'<ellipse cx="180" cy="{HORIZON + 96}" rx="110" ry="12" fill="#000" opacity=".5"/>')
    s.append('<g shape-rendering="crispEdges">' + pix(BIG, BIG_PAL, 84, 112, 8) + '</g>')
    # grass block held in front of the chest
    s.append('<g shape-rendering="crispEdges">' + pix(GRASS, GRASS_PAL, 148, 236, 8) + '</g>')
    # eye glow
    for ex in (84 + 8 * 8, 84 + 14 * 8):
        s.append(f'<rect x="{ex}" y="{112 + 7 * 8}" width="16" height="16" fill="{CYA}" opacity=".6" filter="url(#glow)"/>')
    # title block
    s.append('<g font-family="Lato, \'DejaVu Sans\', sans-serif">')
    s.append(f'<text x="352" y="150" font-size="22" font-weight="700" letter-spacing="6" fill="{CYA}" opacity=".9">MINECRAFT IM UNTERRICHT</text>')
    s.append(f'<text x="348" y="248" font-size="108" font-weight="900" fill="{IND}" opacity=".45" filter="url(#glow)">MeckMinecraft</text>')
    s.append(f'<text x="348" y="248" font-size="108" font-weight="900" fill="url(#title)">MeckMinecraft</text>')
    s.append(f'<text x="352" y="292" font-size="26" font-weight="400" fill="#aab4d4">meckminecraft.de · Spiele, Welten und Programmieren</text>')
    s.append('</g>')
    # HUD corners
    for x, y, dx, dy in ((14, 14, 1, 1), (W - 14, 14, -1, 1), (14, H - 14, 1, -1), (W - 14, H - 14, -1, -1)):
        s.append(f'<path d="M{x},{y + dy * 26} V{y} H{x + dx * 26}" fill="none" stroke="{CYA}" stroke-width="3" opacity=".7"/>')
    s.append(f'<rect width="{W}" height="{H}" fill="url(#scan)"/>')
    s.append(f'<rect x="0" y="0" width="{W}" height="4" fill="url(#title)"/>')
    s.append('</svg>')
    return "\n".join(s)


open(f"{OUT}/meckminecraft-banner.svg", "w").write(build())
print("ok")
