import zlib, gzip, struct, sys, os, io

# ---------- NBT lesen/schreiben (Tag-Typen erhalten) ----------
class Tag:
    __slots__=('t','v')
    def __init__(s,t,v): s.t=t; s.v=v
def read_nbt(d):
    p=[0]
    def u(fmt,n):
        v=struct.unpack('>'+fmt,d[p[0]:p[0]+n])[0]; p[0]+=n; return v
    def s():
        n=u('H',2); v=d[p[0]:p[0]+n].decode('utf-8','replace'); p[0]+=n; return v
    def pay(t):
        if t==1: return u('b',1)
        if t==2: return u('h',2)
        if t==3: return u('i',4)
        if t==4: return u('q',8)
        if t==5: return u('f',4)
        if t==6: return u('d',8)
        if t==7: n=u('i',4); v=d[p[0]:p[0]+n]; p[0]+=n; return v
        if t==8: return s()
        if t==9:
            et=u('b',1); n=u('i',4); return (et,[Tag(et,pay(et)) for _ in range(n)])
        if t==10:
            o={}
            while True:
                tt=u('b',1)
                if tt==0: return o
                k=s(); o[k]=Tag(tt,pay(tt))
        if t==11: n=u('i',4); return list(struct.unpack('>%di'%n,d[p[0]:p[0]+4*n])) if not p.__setitem__(0,p[0]+0) else None
        if t==12: n=u('i',4); return list(struct.unpack('>%dq'%n,d[p[0]:p[0]+8*n]))
        raise ValueError(t)
    def pay11():
        pass
    t=u('b',1); name=s()
    # Sonderfall int/long arrays: Position nachziehen
    def fix():
        pass
    root=Tag(t, None)
    # einfache Neu-Implementierung für Arrays mit Positionsfortschritt
    return name, root, (p, u, s, pay)
def parse(d):
    p=[0]
    def u(fmt,n):
        v=struct.unpack('>'+fmt,d[p[0]:p[0]+n])[0]; p[0]+=n; return v
    def s():
        n=u('H',2); v=d[p[0]:p[0]+n].decode('utf-8','replace'); p[0]+=n; return v
    def pay(t):
        if t==1: return u('b',1)
        if t==2: return u('h',2)
        if t==3: return u('i',4)
        if t==4: return u('q',8)
        if t==5: return u('f',4)
        if t==6: return u('d',8)
        if t==7: n=u('i',4); v=d[p[0]:p[0]+n]; p[0]+=n; return v
        if t==8: return s()
        if t==9:
            et=u('b',1); n=u('i',4); return (et,[Tag(et,pay(et)) for _ in range(n)])
        if t==10:
            o={}
            while True:
                tt=u('b',1)
                if tt==0: return o
                k=s(); o[k]=Tag(tt,pay(tt))
        if t==11:
            n=u('i',4); v=list(struct.unpack('>%di'%n,d[p[0]:p[0]+4*n])); p[0]+=4*n; return v
        if t==12:
            n=u('i',4); v=list(struct.unpack('>%dq'%n,d[p[0]:p[0]+8*n])); p[0]+=8*n; return v
        raise ValueError(t)
    t=u('b',1); name=s(); return name, Tag(t,pay(t))
def write(name, tag):
    out=io.BytesIO()
    def w(fmt,v): out.write(struct.pack('>'+fmt,v))
    def ws(x):
        b=x.encode('utf-8'); w('H',len(b)); out.write(b)
    def pay(t,v):
        if t==1: w('b',v)
        elif t==2: w('h',v)
        elif t==3: w('i',v)
        elif t==4: w('q',v)
        elif t==5: w('f',v)
        elif t==6: w('d',v)
        elif t==7: w('i',len(v)); out.write(v)
        elif t==8: ws(v)
        elif t==9:
            et,items=v; w('b',et if items else (et or 0)); w('i',len(items))
            for it in items: pay(it.t,it.v)
        elif t==10:
            for k,it in v.items(): w('b',it.t); ws(k); pay(it.t,it.v)
            w('b',0)
        elif t==11: w('i',len(v)); out.write(struct.pack('>%di'%len(v),*v))
        elif t==12: w('i',len(v)); out.write(struct.pack('>%dq'%len(v),*v))
    w('b',tag.t); ws(name); pay(tag.t,tag.v)
    return out.getvalue()

# ---------- Regionsdateien ----------
def chunks(path):
    data=open(path,'rb').read()
    if len(data)<8192: return
    for i in range(1024):
        off=int.from_bytes(data[i*4:i*4+3],'big'); cnt=data[i*4+3]
        if off==0: continue
        start=off*4096
        ln=int.from_bytes(data[start:start+4],'big'); comp=data[start+4]
        raw=data[start+5:start+4+ln]
        if comp==2: d=zlib.decompress(raw)
        elif comp==1: d=gzip.decompress(raw)
        elif comp==3: d=raw
        else: continue
        yield i, comp, d
def rewrite_region(path, fn):
    """fn(name, tag) -> True wenn geändert. Schreibt die Datei neu (alle Chunks zlib)."""
    data=open(path,'rb').read()
    if len(data)<8192: return 0
    ts=data[4096:8192]
    entries={}; changed=0
    for i,comp,d in chunks(path):
        name,tag=parse(d)
        if fn(name,tag):
            changed+=1; d=write(name,tag)
        entries[i]=zlib.compress(d)
    if not changed: return 0
    header=bytearray(4096); body=bytearray(); sector=2
    for i in range(1024):
        if i not in entries: continue
        payload=len(entries[i])+1
        blob=payload.to_bytes(4,'big')+bytes([2])+entries[i]
        pad=(-len(blob))%4096; blob+=b'\0'*pad
        n=len(blob)//4096
        header[i*4:i*4+3]=sector.to_bytes(3,'big'); header[i*4+3]=n
        body+=blob; sector+=n
    open(path,'wb').write(bytes(header)+ts+bytes(body))
    return changed
def walk(tag, fn, path=''):
    """fn(key, tag, parent_dict) für jeden Eintrag in Compounds."""
    if tag.t==10:
        for k,v in list(tag.v.items()):
            fn(k,v,tag.v,path); walk(v,fn,path+'/'+k)
    elif tag.t==9:
        for it in tag.v[1]: walk(it,fn,path+'[]')
