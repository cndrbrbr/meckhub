# Motive für CityBuild (meck mc4, Paper + Skript) und JavaScript Workshop (meck mc3), 2026-12-30.
# Wird von gen.py nach motifs2/motifs3 per exec eingebunden (nutzt Canvas, OUTLINE, GAMES, _deco_city, _deco_code).


def citybuild():
    c = Canvas()
    # Stadtplan von oben: Straßenraster mit Gehwegen, Grundstücke mit Häusern
    c.rect(0, 0, 32, 32, "#4f8f34")                 # Grundstücke (Gras)
    for p in (0, 15, 30):                            # Straßen (3 px: Gehweg, Fahrbahn, Gehweg)
        c.rect(p, 0, 2, 32, "#3a3d44"); c.rect(0, p, 32, 2, "#3a3d44")
    for p in (0, 15, 30):
        for i in range(0, 32, 4):
            c.set(p + (1 if p < 30 else 0), i, "#8a8f99"); c.set(i, p + (1 if p < 30 else 0), "#8a8f99")
    # Häuser auf drei Grundstücken
    c.rect(4, 4, 7, 6, "#b8894f"); c.rect(4, 4, 7, 2, "#a33a2a"); c.rect(6, 7, 2, 2, "#9fd8ea")
    c.rect(19, 18, 8, 8, "#d8d2c4"); c.rect(19, 18, 8, 2, "#5a6577"); c.rect(21, 21, 2, 2, "#9fd8ea"); c.rect(24, 21, 2, 2, "#9fd8ea")
    c.rect(19, 4, 4, 8, "#c9c2b6"); c.rect(23, 6, 4, 6, "#b8894f"); c.set(20, 6, "#ffd27a"); c.set(24, 8, "#ffd27a")
    # freies Grundstück, gerade genommen: orange Markierung + Schild
    for x in range(3, 13):
        c.set(x, 17, "#ff9f1c"); c.set(x, 27, "#ff9f1c")
    for y in range(17, 28):
        c.set(3, y, "#ff9f1c"); c.set(12, y, "#ff9f1c")
    c.rect(6, 20, 4, 3, "#e8d5a3"); c.rect(7, 23, 2, 3, "#6b4426")
    c.set(7, 21, "#3a3d44"); c.set(8, 21, "#3a3d44")
    c.outline(OUTLINE)
    return c


def jsworkshop():
    c = Canvas()
    # aufgeschlagenes Buch mit Code-Zeilen und Feder
    c.rect(3, 8, 26, 19, "#6b4426")                  # Einband
    c.rect(4, 7, 12, 19, "#f3ead2"); c.rect(16, 7, 12, 19, "#e9dfc3")
    c.rect(15, 7, 2, 19, "#c9bb98")
    cols = ["#c98a3a", "#e8c547", "#7cf04a", "#3fd8e8", "#e8c547", "#c98a3a"]
    for i, (x0, w) in enumerate(((6, 7), (7, 6), (7, 5), (6, 8), (8, 4), (6, 6))):
        c.rect(x0, 10 + 2 * i, w, 1, cols[i])
    for i, (x0, w) in enumerate(((18, 8), (19, 5), (19, 7), (18, 4))):
        c.rect(x0, 10 + 2 * i, w, 1, cols[(i + 2) % 6])
    c.rect(19, 19, 3, 1, "#7cf04a")                  # Cursor
    # Feder
    for t in range(9):
        c.set(19 + t, 2 + t if t < 9 else 0, "#ffffff"); c.set(20 + t, 2 + t, "#d6d6d6")
    c.set(28, 11, "#2a2d33"); c.set(27, 12, "#2a2d33")
    c.outline(OUTLINE)
    return c


GAMES.update({
    "citybuild": dict(draw=citybuild, name="CityBuild", accent="#ff9f1c",
                      tag="Grundstück nehmen · bauen · Stadt wachsen lassen",
                      sub="Kreativ-Stadtserver auf meckminecraft.de (mc4)",
                      ground="city", deco=_deco_city),
    "jsworkshop": dict(draw=jsworkshop, name="JS-Workshop", accent="#e8c547",
                       tag="Mit Programmen in Minecraft bauen",
                       sub="Workshop-Server mit jsmn auf meckminecraft.de (mc3)",
                       ground="grass", deco=_deco_code),
})
