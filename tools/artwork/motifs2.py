# Additional motifs for all lobby figures (exec'd by gen.py, shares its globals).

GROUND_EXTRA = {
    "city": ("#5a5f6a", ["#3a3e47", "#40444e", "#363a42"]),
    "obsidian": ("#3a2457", ["#1a1026", "#21142f", "#160d20"]),
    "meadow": ("#7ccf5a", ["#7a4f2c", "#6b4426", "#8a5a33"]),
    "stone": ("#8e8e8e", ["#6a6a6a", "#767676", "#5e5e5e"]),
    "water": ("#3fa9f5", ["#2a78c0", "#2f84d0", "#2468a8"]),
    "redstone": ("#8e8e8e", ["#5e5e5e", "#6a6a6a", "#7a1f1f"]),
}


def mecktown():
    c = Canvas()
    sky = [(3, 4), (28, 6), (12, 2), (22, 3)]
    for x, y in sky:
        c.set(x, y, "#f5e6b8")
    # towers: x, width, top
    towers = [(2, 6, 14, "#4a5568"), (9, 7, 6, "#5b6577"), (17, 6, 10, "#4a5568"), (24, 6, 16, "#5b6577")]
    for x, w, top, col in towers:
        c.rect(x, top, w, 29 - top, col)
        c.rect(x, top, 1, 29 - top, "#7a8699")
        for y in range(top + 2, 28, 3):
            for i in range(x + 1, x + w - 1, 2):
                c.set(i, y, "#ffd27a" if (i + y) % 3 else "#2c3340")
    # roof garden + solar panels + antenna on the tall one
    c.rect(9, 5, 7, 1, "#5fae3a"); c.set(10, 4, "#7dcc52"); c.set(14, 4, "#7dcc52")
    c.rect(17, 9, 6, 1, "#2a5aa8"); c.rect(18, 8, 4, 1, "#3c7ae0")
    c.rect(12, 1, 1, 4, "#c9c2b6"); c.set(12, 0, "#ef4444")
    # bell (MeckTown figure holds a bell) on the right tower
    c.rect(25, 12, 4, 3, "#e0a050"); c.rect(26, 11, 2, 1, "#e0a050"); c.set(26, 15, "#a8742a")
    # street
    c.rect(0, 29, 32, 3, "#2a2d33"); c.rect(0, 29, 32, 1, "#e0a050")
    for x in range(2, 32, 6):
        c.rect(x, 30, 3, 1, "#d8d8d8")
    c.outline(OUTLINE)
    return c


def onyxcraft():
    c = Canvas()
    # obsidian block, front view, purple glints
    c.rect(6, 12, 20, 18, "#140c1e")
    for x, y in [(8, 14), (12, 17), (20, 15), (23, 20), (9, 24), (16, 22), (19, 27), (13, 27), (24, 26)]:
        c.set(x, y, "#3a2457"); c.set(x + 1, y, "#5a3a85")
    for x, y in [(10, 19), (21, 23), (15, 14)]:
        c.set(x, y, "#b07cff")
    c.rect(6, 12, 20, 1, "#2b1a40"); c.rect(6, 12, 1, 18, "#2b1a40")
    # amethyst cluster on top
    for x, h in ((10, 5), (13, 8), (16, 10), (19, 7), (22, 4)):
        c.rect(x, 12 - h, 2, h, "#9a5ae6")
        c.set(x, 12 - h, "#e0c4ff"); c.set(x + 1, 12 - h + 1, "#6a35b0")
    # netherite sword across
    for t in range(14):
        c.set(4 + t, 30 - t, "#4a4250"); c.set(5 + t, 30 - t, "#2c2730")
    c.rect(3, 27, 5, 1, "#b07cff")
    c.outline(OUTLINE)
    return c


def softsurvival():
    c = Canvas()
    # sun
    c.disc(25.5, 6.5, 3.5, "#ffd76a")
    for x, y in ((25, 1), (25, 12), (20, 6), (30, 6)):
        c.set(x, y, "#ffd76a")
    # soft hill + grass block
    c.rect(0, 24, 32, 8, "#8a5a33")
    c.rect(0, 24, 32, 3, "#7ccf5a")
    c.rect(0, 24, 32, 1, "#a6e88a")
    for x in range(1, 32, 4):
        c.set(x, 27, "#7ccf5a")
    c.set(6, 29, "#6e4526"); c.set(20, 30, "#a7714a"); c.set(27, 28, "#6e4526")
    # young oak tree
    c.rect(14, 15, 3, 9, "#8a5a33"); c.rect(14, 15, 1, 9, "#a7714a")
    c.disc(15.5, 11.5, 6.5, "#4b9e3a")
    c.disc(13.5, 9.5, 3.5, "#6cc456")
    for x, y in ((11, 13), (19, 10), (16, 7), (18, 14)):
        c.set(x, y, "#2f7a2a")
    # poppies + heart (friendly)
    for x in (5, 9, 24, 28):
        c.set(x, 23, "#e0283c"); c.set(x, 22, "#ff5a6a"); c.set(x, 24, "#3c8a2c")
    c.outline(OUTLINE)
    return c


def javascript():
    c = Canvas()
    # command-block-like cube, front
    c.rect(4, 6, 24, 22, "#c98a3a")
    c.rect(4, 6, 24, 2, "#e6a95a"); c.rect(4, 26, 24, 2, "#94602a")
    c.rect(4, 6, 2, 22, "#e6a95a"); c.rect(26, 6, 2, 22, "#94602a")
    # screen
    c.rect(8, 10, 16, 14, "#14161c")
    c.rect(8, 10, 16, 1, "#2a2e38")
    # "</>" in yellow
    y0 = 13
    for i in range(4):
        c.set(12 - i // 1 if False else 13 - i, y0 + i, "#f7df1e")
        c.set(10 + i, y0 + 4 + i - 1, "#f7df1e") if False else None
    c.rect(0, 0, 0, 0, None)
    lt = [(13, 13), (12, 14), (11, 15), (10, 16), (11, 17), (12, 18), (13, 19)]
    gt = [(18, 13), (19, 14), (20, 15), (21, 16), (20, 17), (19, 18), (18, 19)]
    sl = [(17, 12), (17, 13), (16, 14), (16, 15), (16, 16), (15, 17), (15, 18), (14, 19), (14, 20)]
    for x, y in lt + gt:
        c.set(x, y, "#f7df1e")
    for x, y in sl:
        c.set(x, y, "#fff6a8")
    # cursor
    c.rect(19, 21, 3, 1, "#7cf04a")
    # little turtle/drone above
    c.rect(13, 2, 6, 3, "#6a7a8a"); c.set(15, 1, "#f7df1e"); c.set(16, 1, "#f7df1e")
    c.set(12, 3, "#3fd8e8"); c.set(19, 3, "#3fd8e8")
    c.outline(OUTLINE)
    return c


def schulcampus():
    c = Canvas()
    # main building
    c.rect(3, 13, 26, 16, "#d9c3a0")
    c.rect(3, 13, 26, 1, "#efe0c4")
    c.rect(3, 28, 26, 1, "#a8916c")
    # roof
    for i in range(6):
        c.rect(10 - i // 2 + i, 7 + i, 12 - 2 * i + i // 2 * 0, 1, None)
    c.tri((16, 4), (8, 12.5), (24, 12.5), "#b04a3a")
    c.line(16, 4, 8, 12, "#d0644f"); c.rect(2, 12, 28, 1, "#7a2e22")
    # clock in the gable
    c.disc(16, 9.5, 2.2, "#f5f1e6"); c.set(16, 8, "#222"); c.set(16, 9, "#222"); c.set(17, 9, "#222")
    # windows
    for x in (5, 9, 19, 23):
        for y in (16, 22):
            c.rect(x, y, 3, 3, "#6ab0ff"); c.set(x, y, "#cfe6ff")
    # door
    c.rect(14, 21, 4, 8, "#6b4426"); c.rect(14, 21, 4, 1, "#8a5a33"); c.set(17, 25, "#ffd24a")
    # flag
    c.rect(27, 1, 1, 12, "#c9c2b6"); c.rect(28, 1, 3, 2, "#6ab0ff")
    # book on the ground
    c.rect(0, 29, 32, 3, "#5fae3a"); c.rect(0, 29, 32, 1, "#7dcc52")
    c.rect(4, 29, 5, 2, "#3a6ad0"); c.rect(4, 29, 5, 1, "#f5f1e6")
    c.outline(OUTLINE)
    return c




def droppers():
    c = Canvas()
    # tall shaft walls
    c.rect(2, 0, 4, 32, "#5e6a7a"); c.rect(26, 0, 4, 32, "#5e6a7a")
    for y in range(0, 32, 4):
        c.rect(2, y, 4, 1, "#4a5462"); c.rect(26, y, 4, 1, "#4a5462")
    # water pool
    c.rect(6, 25, 20, 7, "#2a78c0")
    c.rect(6, 25, 20, 1, "#7cc8ff")
    for x in range(8, 25, 4):
        c.set(x, 27, "#3fa9f5"); c.set(x + 1, 28, "#3fa9f5")
    # falling player (arms up)
    sk, sh, pa = "#e0b48a", "#3fa9f5", "#2a3a8a"
    c.rect(14, 8, 4, 4, sk); c.rect(14, 8, 4, 1, "#5a3a20")
    c.rect(14, 12, 4, 5, sh)
    c.rect(12, 7, 2, 5, sh); c.rect(18, 7, 2, 5, sh); c.set(12, 6, sk); c.set(19, 6, sk)
    c.rect(14, 17, 2, 4, pa); c.rect(16, 17, 2, 4, pa)
    # speed lines
    for x in (10, 22, 13, 19):
        c.rect(x, 1 if x in (10, 22) else 2, 1, 4, "#cfe6ff")
    # arrows down
    for x in (8, 23):
        c.rect(x, 15, 1, 5, "#ffffff"); c.set(x - 1, 18, "#ffffff"); c.set(x + 1, 18, "#ffffff")
    # splash
    for x, y in ((11, 23), (20, 23), (13, 22), (18, 22)):
        c.set(x, y, "#cfe6ff")
    c.outline(OUTLINE)
    return c


def parkour():
    c = Canvas()
    # floating blocks
    def blk(x, y, w=5):
        c.rect(x, y, w, 4, "#8a5a33"); c.rect(x, y, w, 2, "#5fae3a"); c.rect(x, y, w, 1, "#7ed957")
    blk(1, 26); blk(12, 20); blk(25, 13, 6)
    # jump arc (dotted)
    for t in range(0, 21, 2):
        x = 4 + t
        y = int(25 - 0.9 * t + 0.032 * t * t * 1.0 - 8 * math.sin(math.pi * t / 20))
        c.set(x, y, "#c9ffb8")
    # jumping player mid-air
    sk, sh, pa = "#e0b48a", "#7ed957", "#2a3a8a"
    c.rect(16, 7, 4, 4, sk); c.rect(16, 7, 4, 1, "#5a3a20")
    c.rect(16, 11, 4, 5, sh)
    c.rect(14, 10, 2, 4, sh); c.rect(20, 11, 2, 4, sh)
    c.rect(15, 16, 2, 3, pa); c.rect(19, 16, 2, 2, pa); c.rect(20, 18, 2, 1, pa)
    # feather
    for t in range(6):
        c.set(26 + t // 2, 8 - t, "#f5f5f5"); c.set(27 + t // 2, 8 - t, "#d8d8d8")
    c.set(25, 9, "#b0b0b0")
    # stage flag on last block
    c.rect(29, 6, 1, 7, "#c9c2b6"); c.rect(30, 6, 2, 2, "#ffd24a")
    c.outline(OUTLINE)
    return c




def _poly(c, pts, col):
    n = len(pts)
    for y in range(c.h):
        for x in range(c.w):
            px, py = x + .5, y + .5
            inside = False
            j = n - 1
            for i in range(n):
                xi, yi = pts[i]; xj, yj = pts[j]
                if (yi > py) != (yj > py) and px < (xj - xi) * (py - yi) / (yj - yi) + xi:
                    inside = not inside
                j = i
            if inside:
                c.set(x, y, col)


def _cube(c, top, left, right, edge_t, edge_l, edge_r, grid=0):
    T = [(16, 3), (29, 9.5), (16, 16), (3, 9.5)]
    L = [(3, 9.5), (16, 16), (16, 30), (3, 23.5)]
    R = [(16, 16), (29, 9.5), (29, 23.5), (16, 30)]
    _poly(c, T, top); _poly(c, L, left); _poly(c, R, right)
    if grid:
        for k in range(1, grid):
            f = k / grid
            # top face grid
            c.line(round(16 - 13 * f), round(3 + 6.5 * f), round(29 - 13 * f), round(9.5 + 6.5 * f), edge_t)
            c.line(round(16 + 13 * f), round(3 + 6.5 * f), round(3 + 13 * f), round(9.5 + 6.5 * f), edge_t)
            # left face
            c.line(round(3 + 13 * f), round(9.5 + 6.5 * f), round(3 + 13 * f), round(23.5 + 6.5 * f) - 1, edge_l)
            c.line(3, round(9.5 + 14 * f), 15, round(16 + 14 * f) - 1, edge_l)
            # right face
            c.line(round(29 - 13 * f), round(9.5 + 6.5 * f), round(29 - 13 * f), round(23.5 + 6.5 * f) - 1, edge_r)
            c.line(16, round(16 + 14 * f) - 1, 28, round(9.5 + 14 * f), edge_r)


def thecube():
    c = Canvas()
    _cube(c, "#ff5555", "#b52a2a", "#8a1c1c", "#d84040", "#7a1818", "#5a1010", grid=3)
    q = ["qqq.", "...q", "..q.", "....", "..q."]
    c.sprite(15, 6, q, {"q": "#fff1a8"})
    for x, y in ((3, 2), (28, 2), (30, 27), (1, 28)):
        c.set(x, y, "#ff9a9a")
    c.outline(OUTLINE)
    return c


def minion():
    c = Canvas()
    _cube(c, "#7dcc52", "#8a5a33", "#6b4426", "#6cbd45", "#7a4f2c", "#5a3a20")
    # grass overhang on the sides
    for x in range(3, 16):
        y = int(9.5 + (x - 3) * 0.5) + 1
        c.rect(x, y, 1, 2 + (x % 3 == 0), "#5fae3a")
    for x in range(16, 29):
        y = int(16 - (x - 16) * 0.5)
        c.rect(x, y, 1, 2 + (x % 3 == 1), "#4b8e2c")
    for x, y in ((7, 20), (12, 24), (20, 21), (24, 18), (9, 26), (22, 26)):
        c.set(x, y, "#5a3a20")
    # golden shovel stuck in the top
    for t in range(8):
        c.set(19 + t // 2, 8 - t, "#8a5a33")
    c.rect(17, 7, 3, 3, "#ffd24a"); c.set(17, 9, "#c9a01a")
    for x, y in ((4, 3), (27, 2), (30, 14), (1, 15), (9, 4)):
        c.set(x, y, "#ff7ad9")
        for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            c.set(x + dx, y + dy, "#ffc0ee")
    c.outline(OUTLINE)
    return c


def _deco_city(c, cols, rows, base):
    for x0, hh, w in ((cols - 17, 12, 4), (cols - 12, 18, 5), (cols - 6, 9, 4)):
        c.rect(x0, base - hh, w, hh + 1, "#2b303a")
        for y in range(base - hh + 2, base, 3):
            c.set(x0 + 1, y, "#ffd27a")


def _deco_crystals(c, cols, rows, base):
    for x0, hh in ((cols - 15, 4), (cols - 12, 7), (cols - 9, 3), (cols - 5, 5)):
        c.rect(x0, base - hh, 2, hh, "#9a5ae6"); c.set(x0, base - hh, "#e0c4ff")


def _deco_trees(c, cols, rows, base):
    for x0 in (cols - 16, cols - 7):
        c.rect(x0 + 1, base - 5, 1, 5, "#8a5a33")
        c.rect(x0 - 1, base - 9, 5, 4, "#4b9e3a"); c.rect(x0, base - 10, 3, 1, "#6cc456")
    for x in range(cols - 20, cols, 3):
        c.set(x, base - 1, "#e0283c")


def _deco_code(c, cols, rows, base):
    for x0 in (cols - 16, cols - 9):
        c.rect(x0, base - 5, 5, 5, "#c98a3a"); c.rect(x0 + 1, base - 4, 3, 3, "#14161c")
        c.set(x0 + 2, base - 3, "#f7df1e")


def _deco_school(c, cols, rows, base):
    c.rect(cols - 18, base - 8, 14, 8, "#d9c3a0")
    c.tri((cols - 11, base - 13), (cols - 19, base - 8), (cols - 3, base - 8), "#b04a3a")
    for x in range(cols - 16, cols - 5, 3):
        c.rect(x, base - 6, 2, 2, "#6ab0ff")


def _deco_sparkles(c, cols, rows, base):
    for x, y in ((cols - 14, base - 10), (cols - 7, base - 15), (cols - 4, base - 6)):
        c.set(x, y, "#ff7ad9"); c.set(x - 1, y, "#ffc0ee"); c.set(x + 1, y, "#ffc0ee")
        c.set(x, y - 1, "#ffc0ee"); c.set(x, y + 1, "#ffc0ee")


def _deco_shaft(c, cols, rows, base):
    for xb in (cols - 16, cols - 4):
        c.rect(xb, 2, 2, base - 2, "#3a4250")
    c.rect(cols - 14, base - 1, 10, 1, "#7cc8ff")


def _deco_jumps(c, cols, rows, base):
    for x0, y0 in ((cols - 18, base - 5), (cols - 12, base - 9), (cols - 6, base - 13)):
        c.rect(x0, y0, 3, 2, "#5fae3a"); c.rect(x0, y0 + 1, 3, 1, "#8a5a33")


def _deco_cubes(c, cols, rows, base):
    for x0, s in ((cols - 16, 4), (cols - 9, 6)):
        c.rect(x0, base - s, s, s, "#b52a2a"); c.rect(x0, base - s, s, 1, "#ff5555")


GAMES.update({
    "mecktown": dict(draw=mecktown, name="MeckTown", accent="#e0a050",
                     tag="Stadt der Zukunft", sub="Gemeinsame Stadtwelt auf meckminecraft.de",
                     ground="city", deco=_deco_city),
    "onyxcraft": dict(draw=onyxcraft, name="OnyxCraft", accent="#b07cff",
                      tag="Survival, fair", sub="Survival-Server mit fairen Regeln",
                      ground="obsidian", deco=_deco_crystals),
    "softsurvival": dict(draw=softsurvival, name="SoftSurvival", accent="#8fe3a0",
                         tag="Entspanntes Überleben", sub="Survival ohne Stress, im Dezember mit Adventskalender",
                         ground="meadow", deco=_deco_trees),
    "javascript": dict(draw=javascript, name="JavaScript", accent="#f7df1e",
                       tag="Minecraft mit Code steuern", sub="Programmieren lernen auf codefield.de",
                       ground="grass", deco=_deco_code),
    "schulcampus": dict(draw=schulcampus, name="Schulcampus", accent="#6ab0ff",
                        tag="Unsere Schule zum Anschauen", sub="Nachgebauter Schulcampus, Welt in der Lobby",
                        ground="grass", deco=_deco_school),
    "minion": dict(draw=minion, name="Minion", accent="#ff7ad9",
                   tag="Kreativwelt zum Anschauen", sub="Gebaute Welt in der Lobby",
                   ground="grass", deco=_deco_sparkles),
    "droppers": dict(draw=droppers, name="12 Droppers", accent="#3fa9f5",
                     tag="Fallen lassen – aber richtig landen", sub="Sprung-Map in der Lobby",
                     ground="water", deco=_deco_shaft),
    "parkour": dict(draw=parkour, name="Parkour Travel", accent="#7ed957",
                    tag="Springen von Stage zu Stage", sub="Parkour-Map in der Lobby",
                    ground="meadow", deco=_deco_jumps),
    "thecube": dict(draw=thecube, name="THE CUBE", accent="#ff5555",
                    tag="Rätselwürfel", sub="Rätsel-Map in der Lobby",
                    ground="redstone", deco=_deco_cubes),
})
