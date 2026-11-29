"""Erzeugt die mcfunction für die Spiele-Plattform östlich der Eingangsinsel (Lobby meckminecraft.de).

Stil wie tools/inselbau/Bau.java: runder Boden auf y 62, Mauer mit Laternen am Rand, Grasring, Felskörper darunter,
Brücke wie die Nordbrücke. Figurenplätze auf einem Halbkreis im Osten (Blick zum Eingang im Westen).
Aufruf: python3 plattform.py <ausgabeordner>  -> schreibt bau.mcfunction und plaetze.txt
"""
import math, sys, os

ICX, ICZ, F, IR = -15, 0, 62, 24          # Eingangsinsel
PX, PZ, PR = 37, 0, 16                     # neue Plattform
SLOT_R = 10.5                              # Radius der Figurenplätze
SLOTS = [15, -15, 45, -45, 75, -75, 105, -105]   # Winkel ab Osten, + = Süden
BELEGT = {15: ("robofortress", "cyan_concrete"), -15: ("vapvp", "red_concrete")}

def noise(x, z):
    h = (x * 374761393 + z * 668265263) & 0xFFFFFFFF
    h = ((h ^ (h >> 13)) * 1274126177) & 0xFFFFFFFF
    return ((h ^ (h >> 16)) & 0xFFFF) / 65535.0

out = []
def setb(x, y, z, b): out.append(f"setblock {x} {y} {z} {b}")
def fill(x1, y1, z1, x2, y2, z2, b): out.append(f"fill {x1} {y1} {z1} {x2} {y2} {z2} {b}")

def slot_pos(a):
    r = math.radians(a)
    return PX + round(math.cos(r) * SLOT_R), PZ + round(math.sin(r) * SLOT_R)

podest_cells = set()
for a in BELEGT:
    sx, sz = slot_pos(a)
    for dx in (-1, 0, 1):
        for dz in (-1, 0, 1): podest_cells.add((sx + dx, sz + dz))

# ---- Plattform
for dx in range(-PR, PR + 1):
    for dz in range(-PR, PR + 1):
        r = math.hypot(dx, dz)
        if r > PR + 0.4: continue
        x, z = PX + dx, PZ + dz
        ang = math.degrees(math.atan2(dz, dx))        # 0 = Osten
        n = noise(x, z)
        entrance = dx < 0 and abs(dz) <= 2              # Westen, Brücke
        if r > PR - 1.6: floor = "polished_deepslate"
        elif r > PR - 3.5: floor = "grass_block"
        elif r < 2.6: floor = "sea_lantern" if r < 1 else "quartz_bricks"
        else:
            spoke = abs(((ang % 45) + 45) % 45 - 22.5)
            on_spoke = (22.5 - spoke) * math.pi / 180 * r < 0.7
            if 4.5 <= r < 5.5: floor = "polished_andesite"
            elif on_spoke and r < 8.5: floor = "polished_diorite"
            else: floor = "smooth_stone"
        if entrance and r > 2.6 and floor not in ("polished_andesite",):
            floor = "smooth_stone" if dz == 0 else ("deepslate_bricks" if abs(dz) == 2 else "polished_andesite")
        depth = round(3 + 12 * (1 - r / (PR + 0.5)) ** 0.8 + n * 2)
        # Felskörper (unten nach oben, damit fill kurz bleibt)
        fill(x, F - depth, z, x, F - 10, z, "deepslate") if depth >= 10 else None
        if depth >= 5: fill(x, F - min(depth, 9), z, x, F - 5, z, "tuff" if n > 0.6 else "stone")
        fill(x, F - min(depth, 4), z, x, F - 2, z, "andesite" if n > 0.5 else "stone")
        setb(x, F - 1, z, "dirt")
        setb(x, F, z, floor)
        fill(x, F + 1, z, x, F + 4, z, "air")
        if r > PR - 1.6 and not entrance:
            setb(x, F + 1, z, "deepslate_brick_wall")
            if round(ang) % 30 == 0 and r > PR - 1.0: setb(x, F + 2, z, "lantern")
        elif floor == "grass_block" and not entrance:
            if n < 0.28: setb(x, F + 1, z, "short_grass")
            elif n < 0.32: setb(x, F + 1, z, "cornflower")
            elif n < 0.36: setb(x, F + 1, z, "oxeye_daisy")
            elif n < 0.39: setb(x, F + 1, z, "allium")

# ---- Podeste (3×3 poliertes Tiefenschiefer, farbiger Kern, Seelaterne darunter)
plaetze = []
for a, (game, core) in BELEGT.items():
    sx, sz = slot_pos(a)
    fill(sx - 1, F + 1, sz - 1, sx + 1, F + 1, sz + 1, "polished_deepslate")
    setb(sx, F + 1, sz, core)
    setb(sx, F, sz, "sea_lantern")
    yaw = round(math.degrees(math.atan2(-(PX - sx), PZ - sz)) / 15) * 15.0
    plaetze.append((game, sx + 0.5, F + 2.0, sz + 0.5, yaw))

# ---- Brücke Insel -> Plattform (wie Nordbrücke), Öffnung in der Inselmauer
west_edge = PX - PR            # erster Plattformblock
for x in range(2, west_edge + 1):   # ab x 2: Andesitring der Insel (x 1) bleibt geschlossen
    in_island = math.hypot(x - ICX, 0) <= IR + 0.4
    for dz in range(-2, 3):
        z = ICZ + dz
        b = "deepslate_bricks" if abs(dz) == 2 else ("smooth_stone" if dz == 0 else "polished_andesite")
        setb(x, F, z, b)
        fill(x, F + 1, z, x, F + 3, z, "air")
        if not in_island: setb(x, F - 1, z, "deepslate_brick_slab[type=top]")
    if not in_island and x < west_edge - 1:
        for z in (ICZ - 3, ICZ + 3):
            setb(x, F, z, "deepslate_bricks")
            setb(x, F + 1, z, "deepslate_brick_wall")
            if (x - west_edge) % 8 == 4: setb(x, F + 2, z, "lantern")

os.makedirs(sys.argv[1], exist_ok=True)
open(os.path.join(sys.argv[1], "bau.mcfunction"), "w").write("\n".join(out) + "\n")
with open(os.path.join(sys.argv[1], "plaetze.txt"), "w") as f:
    for p in plaetze: f.write("%s %.1f %.1f %.1f %.1f\n" % p)
    for a in SLOTS:
        if a not in BELEGT: f.write("frei %d %d (Winkel %d)\n" % (*slot_pos(a), a))
print(len(out), "Befehle"); print(open(os.path.join(sys.argv[1], "plaetze.txt")).read())
