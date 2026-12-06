# MeckMinecraft site banner (exec'd by gen.py after motifs2.py).

def meckminecraft():
    c = Canvas()
    # sky sparkles
    for x, y in ((3, 3), (28, 4), (6, 11), (26, 12)):
        c.set(x, y, "#c7d2fe")
    # floating island: grass top, dirt + stone underside tapering
    c.rect(4, 17, 24, 2, "#5fae3a"); c.rect(4, 17, 24, 1, "#7dcc52")
    rows = [(4, 24, "#8a5a33"), (5, 22, "#7a4f2c"), (7, 18, "#6a6a6a"), (9, 14, "#5e5e5e"), (12, 8, "#4a4a4a"), (14, 4, "#3a3a3a")]
    for i, (x, w, col) in enumerate(rows):
        c.rect(x, 19 + i * 2, w, 2, col)
    for x, y in ((8, 20), (19, 22), (12, 24), (22, 20), (15, 27)):
        c.set(x, y, "#a7714a" if y < 23 else "#7e7e7e")
    # podests with figures in game colors
    figs = [(6, "#7cf04a"), (11, "#ffd24a"), (16, "#818cf8"), (21, "#3fd8e8"), (25, "#ef4444")]
    for x, col in figs:
        c.rect(x - 1, 16, 3, 1, "#3d3f4a")
        c.set(x, 16, col)
        h = 6 if x == 16 else 5
        c.rect(x, 16 - h, 1, h - 2, col)          # body
        c.set(x, 16 - h - 1, "#e0b48a")           # head
        c.set(x, 15, "#2a3a8a")                   # legs
    # the centre figure is the lobby guide: taller, with a compass above
    c.rect(15, 3, 3, 3, "#d9a441"); c.set(16, 4, "#ef4444"); c.set(16, 3, "#f5f1e6")
    # waterfall from the island edge
    for y in range(19, 31):
        c.set(27, y, "#7cc8ff" if y % 2 else "#3fa9f5")
    c.outline(OUTLINE)
    return c


def _deco_lobby(c, cols, rows, base):
    # little podests with game-coloured beacons on the right
    for i, col in enumerate(("#7cf04a", "#ffd24a", "#d9a441", "#ef4444", "#3fd8e8", "#b07cff", "#8fe3a0", "#f7df1e")):
        x = cols - 19 + i * 2
        c.rect(x, base - 1, 1, 1, "#3d3f4a")
        c.rect(x, base - 4, 1, 3, col)
        c.set(x, base - 5, "#e0b48a")


GAMES["meckminecraft"] = dict(draw=meckminecraft, name="MeckMinecraft", accent="#818cf8",
                              tag="Minecraft im Unterricht",
                              sub="Lobby auf meckminecraft.de · Spiele, Welten und Programmieren",
                              ground="grass", deco=_deco_lobby)
