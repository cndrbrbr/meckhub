#!/usr/bin/env python3
"""Pixel-art icons and banners for the cndrbrbr minigame plugins.

Every motif is drawn on a 32x32 pixel canvas and written as SVG <rect>s
(runs merged per row, shape-rendering crispEdges). Banners reuse the icon
plus a themed pixel ground strip and a title.
"""
import math, os, random, sys

OUT = sys.argv[1] if len(sys.argv) > 1 else "out"
os.makedirs(OUT, exist_ok=True)

N = 32


class Canvas:
    def __init__(self, w=N, h=N):
        self.w, self.h = w, h
        self.px = [[None] * w for _ in range(h)]

    def set(self, x, y, c):
        if 0 <= x < self.w and 0 <= y < self.h and c:
            self.px[y][x] = c

    def get(self, x, y):
        return self.px[y][x] if 0 <= x < self.w and 0 <= y < self.h else None

    def rect(self, x, y, w, h, c):
        for j in range(y, y + h):
            for i in range(x, x + w):
                self.set(i, j, c)

    def line(self, x0, y0, x1, y1, c, thick=1):
        dx, dy = abs(x1 - x0), -abs(y1 - y0)
        sx, sy = (1 if x0 < x1 else -1), (1 if y0 < y1 else -1)
        err = dx + dy
        while True:
            for t in range(thick):
                if dx >= -dy:
                    self.set(x0, y0 + t, c)
                else:
                    self.set(x0 + t, y0, c)
            if x0 == x1 and y0 == y1:
                break
            e2 = 2 * err
            if e2 >= dy:
                err += dy; x0 += sx
            if e2 <= dx:
                err += dx; y0 += sy

    def tri(self, a, b, c, col):
        def s(p, q, r):
            return (p[0] - r[0]) * (q[1] - r[1]) - (q[0] - r[0]) * (p[1] - r[1])
        for y in range(self.h):
            for x in range(self.w):
                p = (x + .5, y + .5)
                d1, d2, d3 = s(p, a, b), s(p, b, c), s(p, c, a)
                neg = d1 < 0 or d2 < 0 or d3 < 0
                pos = d1 > 0 or d2 > 0 or d3 > 0
                if not (neg and pos):
                    self.set(x, y, col)

    def disc(self, cx, cy, r, c):
        for y in range(self.h):
            for x in range(self.w):
                if (x + .5 - cx) ** 2 + (y + .5 - cy) ** 2 <= r * r:
                    self.set(x, y, c)

    def ring(self, cx, cy, r, c, a0=0, a1=360, w=1.0):
        for y in range(self.h):
            for x in range(self.w):
                d = math.hypot(x + .5 - cx, y + .5 - cy)
                ang = math.degrees(math.atan2(-(y + .5 - cy), x + .5 - cx)) % 360
                if r - w / 2 <= d <= r + w / 2 and a0 <= ang <= a1:
                    self.set(x, y, c)

    def sprite(self, x0, y0, rows, pal):
        for j, row in enumerate(rows):
            for i, ch in enumerate(row):
                if ch != '.':
                    self.set(x0 + i, y0 + j, pal[ch])

    def outline(self, c):
        """Dark 1px outline around all opaque pixels (Minecraft item look)."""
        add = []
        for y in range(self.h):
            for x in range(self.w):
                if self.px[y][x] is None and any(
                        self.get(x + dx, y + dy) not in (None, c)
                        for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1))):
                    add.append((x, y))
        for x, y in add:
            self.px[y][x] = c

    def svg_rects(self, ox=0, oy=0, s=1):
        out = []
        for y in range(self.h):
            x = 0
            while x < self.w:
                c = self.px[y][x]
                if c is None:
                    x += 1; continue
                x2 = x
                while x2 + 1 < self.w and self.px[y][x2 + 1] == c:
                    x2 += 1
                out.append(f'<rect x="{ox + x * s:g}" y="{oy + y * s:g}" width="{(x2 - x + 1) * s:g}" height="{s:g}" fill="{c}"/>')
                x = x2 + 1
        return "\n".join(out)


OUTLINE = "#0b0e14"

# ---------------------------------------------------------------- motifs

def inigresso():
    c = Canvas()
    A, B, C = (16, 6), (5, 25), (26, 25)
    # field (Lumen green) with lighter inner triangle for depth
    c.tri((A[0] + .5, A[1] + 1), (B[0] + 1, B[1] + .5), (C[0], C[1] + .5), "#2c6e2a")
    c.tri((16.5, 12), (10, 23), (23, 23), "#3a8a33")
    c.tri((16.5, 16), (13.5, 21.5), (19.5, 21.5), "#4ea443")
    # links
    for p, q in ((A, B), (B, C), (C, A)):
        c.line(p[0] + 1 if p != C else p[0], p[1] + 1, q[0] + 1 if q != C else q[0], q[1] + 1, "#c9ffb8")

    def portal(x, y, glow, core):
        # lodestone: stone block with faction-colored core
        c.rect(x - 3, y - 3, 7, 7, "#3b404b")
        c.rect(x - 2, y - 2, 5, 5, "#6b7282")
        c.rect(x - 2, y - 2, 5, 1, "#8d95a6")
        c.rect(x - 2, y - 2, 1, 5, "#8d95a6")
        c.rect(x - 1, y - 1, 3, 3, glow)
        c.set(x, y, core)
        # resonator sparks
        for dx, dy in ((-4, -4), (4, -4), (-4, 4), (4, 4)):
            c.set(x + dx, y + dy, glow)

    portal(*A, "#7cf04a", "#e8ffd8")
    portal(*B, "#4a9cf0", "#d8ecff")
    portal(*C, "#f04a4a", "#ffd8d8")
    c.outline(OUTLINE)
    return c


def robofortress():
    c = Canvas()
    # fortress wall with battlements
    wall, wall_l, wall_d = "#3a4556", "#4d5b70", "#2a3240"
    c.rect(1, 21, 30, 10, wall)
    for x in range(1, 31, 6):
        c.rect(x, 17, 4, 4, wall)
        c.rect(x, 17, 4, 1, wall_l)
    c.rect(1, 21, 30, 1, wall_l)
    for y in (24, 27):
        c.rect(1, y, 30, 1, wall_d)
    for i, y in enumerate((22, 25, 28)):
        for x in range(1 + (i % 2) * 3, 31, 6):
            c.set(x, y, wall_d); c.set(x, y + 1, wall_d)
    # reactor glow in the wall
    c.rect(13, 25, 6, 6, "#103a40")
    c.rect(14, 26, 4, 5, "#1f8f9c")
    c.rect(15, 27, 2, 4, "#7ff2ff")
    # antenna
    c.rect(15, 1, 2, 2, "#ff4a4a")
    c.set(15, 1, "#ffb0b0")
    c.rect(15, 3, 2, 3, "#8a96a8")
    # robot head
    m, ml, md = "#8a96a8", "#b8c3d3", "#5d6878"
    c.rect(7, 6, 18, 14, m)
    c.rect(7, 6, 18, 1, ml)
    c.rect(7, 6, 1, 14, ml)
    c.rect(24, 6, 1, 14, md)
    c.rect(7, 19, 18, 1, md)
    # ears
    c.rect(5, 10, 2, 6, md); c.rect(25, 10, 2, 6, md)
    # visor
    c.rect(9, 9, 14, 5, "#0e2a30")
    c.rect(10, 10, 4, 3, "#3fd8e8"); c.rect(18, 10, 4, 3, "#3fd8e8")
    c.set(10, 10, "#c8fbff"); c.set(18, 10, "#c8fbff")
    # mouth grille
    for x in range(11, 21, 2):
        c.rect(x, 15, 1, 3, md)
    # bolts
    for x, y in ((8, 7), (23, 7), (8, 18), (23, 18)):
        c.set(x, y, "#dfe6f0")
    c.outline(OUTLINE)
    return c


def buildcontest():
    c = Canvas()

    def block(x, y, kind):
        if kind == "grass":
            c.rect(x, y, 8, 8, "#8a5a33")
            c.rect(x, y, 8, 3, "#5fae3a")
            for i in (1, 4, 6):
                c.set(x + i, y + 3, "#5fae3a")
            c.rect(x, y, 8, 1, "#7dcc52")
            c.set(x + 2, y + 5, "#6e4526"); c.set(x + 5, y + 6, "#a7714a")
        elif kind == "brick":
            c.rect(x, y, 8, 8, "#8e8e8e")
            for j in (0, 4):
                c.rect(x, y + j, 8, 1, "#6a6a6a")
            c.set(x + 3, y + 1, "#6a6a6a"); c.set(x + 3, y + 2, "#6a6a6a"); c.set(x + 3, y + 3, "#6a6a6a")
            c.set(x + 7, y + 5, "#6a6a6a"); c.set(x + 7, y + 6, "#6a6a6a"); c.set(x + 7, y + 7, "#6a6a6a")
            c.rect(x, y + 1, 3, 1, "#a8a8a8"); c.rect(x + 4, y + 5, 3, 1, "#a8a8a8")
        elif kind == "plank":
            c.rect(x, y, 8, 8, "#b8894f")
            for j in (2, 5):
                c.rect(x, y + j, 8, 1, "#8f6738")
            c.set(x + 5, y + 1, "#8f6738"); c.set(x + 2, y + 4, "#8f6738"); c.set(x + 6, y + 7, "#8f6738")
            c.rect(x, y, 8, 1, "#d2a466")
        elif kind == "glass":
            c.rect(x, y, 8, 8, "#9fd8ea")
            c.rect(x + 1, y + 1, 6, 6, "#c9eef8")
            c.set(x + 2, y + 2, "#ffffff"); c.set(x + 3, y + 3, "#ffffff"); c.set(x + 2, y + 3, "#ffffff")

    for i, k in enumerate(("brick", "plank", "grass")):
        block(4 + i * 8, 23, k)
    block(8, 15, "glass"); block(16, 15, "brick")
    block(12, 7, "plank")
    # trophy star top right
    star = [
        "....y....",
        "...yYy...",
        "yyyyYyyyy",
        ".yYYYYYy.",
        "..yYYYy..",
        "..yY.Yy..",
        ".yy...yy.",
    ]
    c.sprite(22, 2, star, {"y": "#ffd24a", "Y": "#fff1a8"})
    # sparkles
    for x, y in ((3, 6), (27, 13), (6, 12)):
        c.set(x, y, "#ffd24a")
    c.outline(OUTLINE)
    return c


def worldmystery():
    c = Canvas()
    # night sky stars
    for x, y in ((3, 4), (27, 3), (6, 14), (29, 12), (24, 8), (2, 22)):
        c.set(x, y, "#f5e6b8")
    # signal arcs (gold) around antenna tip
    tip = (16, 7)
    for r, col in ((5, "#f1c75b"), (9, "#d9a441"), (13, "#a87c2c")):
        c.ring(tip[0] + .5, tip[1] + .5, r, col, 20, 160, 1.2)
    # ground hill
    c.rect(0, 28, 32, 4, "#2f4d2a")
    c.rect(0, 28, 32, 1, "#47703c")
    # tower (stone, tapering)
    st, stl, std = "#7d7468", "#a0968a", "#5a5248"
    for y in range(12, 28):
        half = 3 + (y - 12) // 4
        c.rect(16 - half, y, half * 2 + 1, 1, st)
        c.set(16 - half, y, stl); c.set(16 + half, y, std)
    for y in (16, 20, 24):
        half = 3 + (y - 12) // 4
        c.rect(16 - half, y, half * 2 + 1, 1, std)
    # window with mysterious glow
    c.rect(15, 18, 3, 3, "#2a1c08")
    c.rect(16, 19, 1, 2, "#ffcf5a")
    # door
    c.rect(15, 25, 3, 3, "#3a2a18")
    # platform + antenna
    c.rect(12, 11, 9, 1, std)
    c.rect(16, 7, 1, 4, "#c9c2b6")
    c.rect(15, 6, 3, 1, "#c9c2b6")
    c.set(16, 5, "#fff1b0")
    # question-mark fragment (parchment) bottom right
    frag = [
        "pppppp.",
        "pPPPPpp",
        "pPkkPPp",
        "pPPPkPp",
        "pPPkPPp",
        "pPPPPPp",
        "pPPkPPp",
        ".pppppp",
    ]
    c.sprite(23, 18, frag, {"p": "#b98f4e", "P": "#ecd6a3", "k": "#5a3a14"})
    c.outline(OUTLINE)
    return c


def vapvp():
    c = Canvas()
    # shrinking border: dashed red frame
    for i in range(1, 31):
        if (i // 2) % 2 == 0:
            for (x, y) in ((i, 1), (i, 30), (1, i), (30, i)):
                c.set(x, y, "#ef4444")
    for i in range(4, 28):
        if (i // 2) % 2 == 1:
            for (x, y) in ((i, 4), (i, 27), (4, i), (27, i)):
                c.set(x, y, "#7a1f1f")

    def sword(flip):
        pts = []
        for t in range(16):
            pts.append((7 + t, 22 - t))  # blade diagonal from bottom-left to top-right
        blade = {}
        for t, (x, y) in enumerate(pts[4:], start=4):
            blade[(x, y)] = "#e8eef6"
            blade[(x + 1, y)] = "#9aa6b8"
            blade[(x, y - 1)] = "#ffffff" if t < 15 else None
        return blade

    def put(blade, flip):
        for (x, y), col in blade.items():
            if col:
                c.set(31 - x if flip else x, y, col)

    for flip in (False, True):
        b = {}
        # blade
        for t in range(4, 17):
            x, y = 6 + t, 24 - t
            b[(x, y)] = "#e8eef6"
            b[(x + 1, y)] = "#9aa6b8"
            b[(x, y - 1)] = "#ffffff"
        put(b, flip)
        # guard + grip + pommel
        g = {}
        for d in range(-2, 3):
            g[(9 + d, 19 + d)] = "#d9a441"
        g[(8, 22)] = g[(7, 23)] = "#7a3b1c"
        g[(6, 24)] = g[(5, 25)] = "#ef4444"
        put(g, flip)
    # heart (one life)
    heart = [
        ".hh.hh.",
        "hHHhhhh",
        "hHhhhhh",
        "hhhhhhh",
        ".hhhhh.",
        "..hhh..",
        "...h...",
    ]
    c.sprite(13, 21, heart, {"h": "#e0283c", "H": "#ff9aa6"})
    c.outline(OUTLINE)
    return c


GAMES = {
    "inigresso": dict(draw=inigresso, name="Inigresso", accent="#7cf04a",
                      tag="Portale erobern · Links ziehen · Felder aufspannen",
                      sub="Territorialspiel mit drei Fraktionen für Minecraft",
                      ground="grass"),
    "robofortress": dict(draw=robofortress, name="RoboFortress", accent="#3fd8e8",
                         tag="Gemeinsam den Reaktor gegen Roboterwellen halten",
                         sub="Kooperatives Wave-Defense-Minigame für Minecraft",
                         ground="metal"),
    "buildcontest": dict(draw=buildcontest, name="BuildContest", accent="#ffd24a",
                         tag="Im Team bauen · Punkte sammeln · Sieger küren",
                         sub="Bauwettbewerb in einer gemeinsamen Survival-Welt",
                         ground="grass"),
    "worldmystery": dict(draw=worldmystery, name="WorldMystery", accent="#d9a441",
                         tag="Fragmente finden · Rätsel lösen · gemeinsam entscheiden",
                         sub="Asynchrones Koop-Rätselabenteuer für Survival-Server",
                         ground="night"),
    "vapvp": dict(draw=vapvp, name="VaPvP", accent="#ef4444",
                  tag="Zweierteams · ein Leben · schrumpfende Grenze",
                  sub="Varo mit PvP-Schwerpunkt für Minecraft",
                  ground="border"),
}

exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "motifs2.py")).read())
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "motifs3.py")).read())
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "motifs4.py")).read())

# ---------------------------------------------------------------- icon SVG

def icon_svg(key, g):
    c = g["draw"]()
    # 40 units: 32 px art + 4 padding on dark rounded tile
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 40 40" width="256" height="256" shape-rendering="crispEdges">
<title>{g["name"]}</title>
<rect x="0" y="0" width="40" height="40" rx="7" fill="#151a24" shape-rendering="geometricPrecision"/>
<rect x="0.75" y="0.75" width="38.5" height="38.5" rx="6.4" fill="none" stroke="{g["accent"]}" stroke-width="1.5" shape-rendering="geometricPrecision"/>
<g>
{c.svg_rects(4, 4, 1)}
</g>
</svg>
'''

# ---------------------------------------------------------------- banner SVG

W, H, S = 1600, 400, 10  # banner size, pixel size for scene


GROUND_EXTRA = globals().get("GROUND_EXTRA", {})


def ground_canvas(kind, accent, seed, deco=None):
    rnd = random.Random(seed)
    cols, rows = W // S, H // S
    c = Canvas(cols, rows)
    # stars / particles in the sky
    def free(x, y):
        return not (43 <= x <= 142 and 4 <= y <= 29) and not (6 <= x <= 41 and 2 <= y <= 35)
    for _ in range(70):
        x, y = rnd.randrange(cols), rnd.randrange(rows - 12)
        if free(x, y):
            c.set(x, y, rnd.choice(["#2a3345", "#323d52", "#3b4660"]))
    n = 0
    while n < 12:
        x, y = rnd.randrange(cols), rnd.randrange(1, rows - 14)
        if free(x, y):
            c.set(x, y, accent); n += 1
    base = rows - 6
    for x in range(cols):
        h = base + int(round(math.sin(x / 9 + seed) * 1.2 + math.sin(x / 4.3) * .6))
        for y in range(h, rows):
            if kind == "grass":
                col = "#5fae3a" if y == h else ("#4b8e2c" if y == h + 1 else rnd.choice(["#7a4f2c", "#6b4426", "#8a5a33"]))
            elif kind == "metal":
                col = "#4d5b70" if y == h else rnd.choice(["#2f3846", "#343e4e", "#2a3240"])
                if y > h and x % 8 == 0:
                    col = "#232a36"
            elif kind == "night":
                col = "#47703c" if y == h else rnd.choice(["#2f4d2a", "#29442a", "#355630"])
            elif kind in GROUND_EXTRA:
                top, fill = GROUND_EXTRA[kind]
                col = top if y == h else rnd.choice(fill)
            else:  # border
                col = "#5fae3a" if y == h else rnd.choice(["#6b4426", "#7a4f2c"])
            c.set(x, y, col)
    # themed decorations
    if kind == "metal":  # robots marching on the right
        for i, x in enumerate(range(cols - 16, cols - 2, 7)):
            h = base - 1
            c.rect(x, h - 5, 4, 4, "#5d6878"); c.rect(x + 1, h - 4, 2, 1, "#3fd8e8")
            c.rect(x + 1, h - 1, 1, 1, "#5d6878"); c.rect(x + 3, h - 1, 1, 1, "#5d6878")
    if kind == "night":  # distant ruins
        for x0, hh in ((cols - 15, 7), (cols - 9, 11), (cols - 4, 5)):
            c.rect(x0, base - hh, 4, hh + 1, "#2b2620")
            c.set(x0 + 1, base - hh + 2, "#d9a441")
    if kind == "border":  # red border wall
        for xb in (cols - 14, cols - 4):
            for y in range(4, base + 1):
                if (y // 2) % 2 == 0:
                    c.set(xb, y, "#ef4444")
    if kind == "grass" and accent == "#7cf04a":  # inigresso beams
        for x0, col in ((cols - 15, "#7cf04a"), (cols - 10, "#4a9cf0"), (cols - 5, "#f04a4a")):
            c.rect(x0, base - 2, 3, 3, "#6b7282"); c.set(x0 + 1, base - 1, col)
            for y in range(base - 14, base - 2):
                if y % 2 == 0:
                    c.set(x0 + 1, y, col)
    if kind == "grass" and accent == "#ffd24a":  # little builds
        for x0, hh in ((cols - 17, 6), (cols - 9, 10)):
            c.rect(x0, base - hh, 7, hh, "#b8894f")
            c.rect(x0 + 2, base - hh + 2, 2, 2, "#9fd8ea")
            c.rect(x0 - 1, base - hh - 1, 9, 1, "#8e8e8e")
    if deco:
        deco(c, cols, rows, base)
    return c


def banner_svg(key, g):
    icon = g["draw"]()
    scene = ground_canvas(g["ground"], g["accent"], sum(map(ord, key)), g.get("deco"))
    isz = 9  # icon pixel size → 288px
    ix, iy = 90, 40
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}">
<title>{g["name"]}</title>
<defs>
<linearGradient id="bg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#0f131b"/><stop offset="1" stop-color="#1a2130"/></linearGradient>
<radialGradient id="glow" cx="0.5" cy="0.5" r="0.5"><stop offset="0" stop-color="{g["accent"]}" stop-opacity="0.35"/><stop offset="1" stop-color="{g["accent"]}" stop-opacity="0"/></radialGradient>
</defs>
<rect width="{W}" height="{H}" fill="url(#bg)"/>
<g shape-rendering="crispEdges">
{scene.svg_rects(0, 0, S)}
</g>
<circle cx="{ix + 16 * isz}" cy="{iy + 16 * isz}" r="230" fill="url(#glow)"/>
<g shape-rendering="crispEdges">
{icon.svg_rects(ix, iy, isz)}
</g>
<g font-family="Lato, 'DejaVu Sans', sans-serif">
<text x="460" y="168" font-size="112" font-weight="900" fill="#0b0e14" opacity="0.6">{g["name"]}</text>
<text x="454" y="160" font-size="112" font-weight="900" fill="{g["accent"]}">{g["name"]}</text>
<text x="458" y="222" font-size="38" font-weight="700" fill="#e6ebf3">{g["tag"]}</text>
<text x="458" y="266" font-size="28" font-weight="400" fill="#9aa6b8">{g["sub"]}</text>
</g>
<rect x="0" y="0" width="{W}" height="6" fill="{g["accent"]}"/>
</svg>
'''


for key, g in GAMES.items():
    with open(f"{OUT}/{key}-icon.svg", "w") as f:
        f.write(icon_svg(key, g))
    with open(f"{OUT}/{key}-banner.svg", "w") as f:
        f.write(banner_svg(key, g))
print("ok", list(GAMES))
