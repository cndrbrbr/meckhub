import sys, glob, os, collections
sys.path.insert(0, os.path.dirname(__file__))
from mca import chunks, parse, walk
world=sys.argv[1]
files=glob.glob(world+'/region/*.mca')+glob.glob(world+'/dimensions/*/*/region/*.mca')+glob.glob(world+'/DIM*/region/*.mca')
efiles=glob.glob(world+'/entities/*.mca')+glob.glob(world+'/dimensions/*/*/entities/*.mca')
cmds=[]; maps=collections.Counter(); frames=0
for f in files+efiles:
    for i,comp,d in chunks(f):
        try: name,tag=parse(d)
        except Exception as e: print('ERR',f,i,e); continue
        def fn(k,v,parent,path):
            global frames
            if k=='Command' and v.t==8 and v.v.strip(): cmds.append(v.v)
            if k in('minecraft:map_id','map') and v.t==3: maps[v.v]+=1
        walk(tag,fn)
print(world, 'Befehlsblöcke mit Befehl:', len(cmds), 'Map-Referenzen:', dict(sorted(maps.items())))
sel=collections.Counter()
for c in cmds:
    for s in ['@a','@e','@p','@r','@s']:
        if s in c: sel[s]+=1
print('Selektoren:', dict(sel))
risky=[c for c in cmds if ('@a' in c or '@e' in c)]
for c in sorted(set(risky))[:40]: print('  ', c[:160])
