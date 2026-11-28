"""Bereitet die drei Show-Welten für den Lobby-Server vor (Spigot 26.3, Multiverse)."""
import sys, os, re, glob, shutil
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mca import rewrite_region, walk, parse, write, Tag

MAP_OFFSET = 1000
SAFE_A = '@a[distance=..300]'
EFFECT_IDS = {1: 'speed', 2: 'slowness', 15: 'blindness'}
PARTICLES = {'largesmoke': 'large_smoke', 'happyVillager': 'happy_villager', 'fireworksSpark': 'firework', 'crit': 'crit'}

def selector(m):
    kind, args = m.group(1), m.group(2)
    if args is None:
        return SAFE_A if kind == 'a' else '@' + kind
    parts = [a.strip() for a in args.split(',')]
    if all(re.fullmatch(r'-?\d+', p) for p in parts) and len(parts) == 4:
        x, y, z, r = map(int, parts)
        return f'@{kind}[x={x + 0.5},y={y},z={z + 0.5},distance=..{r + 0.5}]'
    raise ValueError('unbekannte Selektorform: ' + m.group(0))

def convert_old(cmd):
    c = cmd.strip().replace('﻿', '').lstrip('/')
    m = re.fullmatch(r'execute @a ~ ~ ~ detect ~ ~-1 ~ iron_block -1 /?effect @p (\d+) (\d+) (\d+) (true|false)', c)
    if m:
        eff = EFFECT_IDS[int(m.group(1))]
        return f'execute as {SAFE_A} at @s if block ~ ~-1 ~ minecraft:iron_block run effect give @s minecraft:{eff} {m.group(2)} {m.group(3)} {m.group(4)}'
    c = re.sub(r'@([apre])(?:\[([^\]]*)\])?', lambda m: selector(m) if m.group(2) is not None or m.group(1) == 'a' else m.group(0), c)
    m = re.match(r'effect (\S+) (minecraft:\w+|\d+)(.*)$', c)
    if m and not c.startswith('effect give') and not c.startswith('effect clear'):
        eff = m.group(2) if not m.group(2).isdigit() else 'minecraft:' + EFFECT_IDS[int(m.group(2))]
        c = f'effect give {m.group(1)} {eff}{m.group(3)}'
    m = re.match(r'particle (\w+) (.*)$', c)
    if m and ':' not in m.group(1):
        c = f'particle minecraft:{PARTICLES[m.group(1)]} {m.group(2)}'
    c = c.replace('gamerule keepInventory', 'gamerule keep_inventory').replace('gamerule commandBlockOutput', 'gamerule command_block_output')
    return c

def fix_commands(world, conv):
    stats = {'cmds': 0, 'changed': 0}
    def fn(name, tag):
        hit = [False]
        def visit(k, v, parent, path):
            if k == 'Command' and v.t == 8 and v.v.strip():
                stats['cmds'] += 1
                new = conv(v.v)
                if new != v.v:
                    parent[k] = Tag(8, new); stats['changed'] += 1; hit[0] = True
        walk(tag, visit)
        return hit[0]
    for f in glob.glob(world + '/region/*.mca') + glob.glob(world + '/dimensions/*/*/region/*.mca'):
        rewrite_region(f, fn)
    return stats

def remap_maps(world):
    n = [0]
    def fn(name, tag):
        hit = [False]
        def visit(k, v, parent, path):
            if k == 'minecraft:map_id' and v.t == 3:
                parent[k] = Tag(3, v.v + MAP_OFFSET); n[0] += 1; hit[0] = True
        walk(tag, visit)
        return hit[0]
    for f in glob.glob(world + '/dimensions/*/*/region/*.mca') + glob.glob(world + '/dimensions/*/*/entities/*.mca'):
        rewrite_region(f, fn)
    return n[0]

def copy_world(src, dst, drop):
    if os.path.exists(dst): shutil.rmtree(dst)
    shutil.copytree(src, dst)
    for d in drop:
        for p in glob.glob(os.path.join(dst, d)):
            shutil.rmtree(p) if os.path.isdir(p) else os.remove(p)

def main(SRC, OUT):
    os.makedirs(OUT, exist_ok=True)
    # 12 Droppers (1.10.2): alte Befehlssyntax übersetzen
    d = os.path.join(OUT, 'droppers')
    copy_world(os.path.join(SRC, '12 Droppers'), d, ['playerdata', 'session.lock', 'uid.dat', 'level.dat_old', 'data/villages*', 'data/Village.dat'])
    print('droppers', fix_commands(d, convert_old))
    # Parkour Travel (26.3): @a einschränken, Karten-IDs verschieben
    p = os.path.join(OUT, 'parkour')
    copy_world(os.path.join(SRC, 'Parkour Travel'), p, ['players', 'session.lock', 'uid.dat', 'level.dat_old'])
    def conv_new(cmd):
        return re.sub(r'@a(?![\[\w])', SAFE_A, cmd)
    print('parkour', fix_commands(p, conv_new), 'map_ids', remap_maps(p))
    mapsdir = os.path.join(OUT, 'lobby-maps'); os.makedirs(mapsdir, exist_ok=True)
    for f in glob.glob(os.path.join(p, 'data/minecraft/maps/*.dat')):
        base = os.path.basename(f)
        if base[:-4].isdigit():
            shutil.copy(f, os.path.join(mapsdir, f'{int(base[:-4]) + MAP_OFFSET}.dat'))
    print('maps', len(os.listdir(mapsdir)))
    # THE CUBE (vor 1.9): alte McRegion-Dateien weg, Rest unverändert
    c = os.path.join(OUT, 'thecube')
    copy_world(os.path.join(SRC, 'THE CUBE v 0.3'), c, ['session.lock', 'uid.dat', 'level.dat_old', 'level.dat_mcr', 'region/*.mcr'])
    print('thecube ok')

if __name__ == '__main__':
    main(sys.argv[1], sys.argv[2])
