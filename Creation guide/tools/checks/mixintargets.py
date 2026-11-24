import zipfile,os,sys,io,json,re,struct
sys.stdout.reconfigure(encoding='ascii', errors='replace')
MIX=b'Lorg/spongepowered/asm/mixin/Mixin;'
def targets(b):
    if MIX not in b: return set()
    pos=8; n=struct.unpack('>H',b[pos:pos+2])[0]; pos+=2; cp=[None]*n; i=1
    while i<n:
        t=b[pos]; pos+=1
        if t==1: l=struct.unpack('>H',b[pos:pos+2])[0]; cp[i]=b[pos+2:pos+2+l].decode('utf-8','replace'); pos+=2+l
        elif t in (3,4): pos+=4
        elif t in (5,6): pos+=8; i+=1
        elif t in (7,8,16,19,20): pos+=2
        elif t in (9,10,11,12,17,18): pos+=4
        elif t==15: pos+=3
        else: return set()
        i+=1
    pos+=6; ic=struct.unpack('>H',b[pos:pos+2])[0]; pos+=2+2*ic
    def skip(pos):
        c=struct.unpack('>H',b[pos:pos+2])[0]; pos+=2
        for _ in range(c): pos+=6+struct.unpack('>I',b[pos+2:pos+6])[0]
        return pos
    for _ in range(2):
        c=struct.unpack('>H',b[pos:pos+2])[0]; pos+=2
        for _ in range(c): pos=skip(pos+6)
    out=set(); c=struct.unpack('>H',b[pos:pos+2])[0]; pos+=2
    for _ in range(c):
        name=cp[struct.unpack('>H',b[pos:pos+2])[0]]; l=struct.unpack('>I',b[pos+2:pos+6])[0]; body=b[pos+6:pos+6+l]; pos+=6+l
        if name not in ('RuntimeInvisibleAnnotations','RuntimeVisibleAnnotations'): continue
        p=2
        def ev(p, collect):
            tag=chr(body[p]); p+=1
            if tag=='c':
                if collect: out.add(cp[struct.unpack('>H',body[p:p+2])[0]][1:-1].replace('/','.'))
                return p+2
            if tag=='s':
                if collect: out.add(cp[struct.unpack('>H',body[p:p+2])[0]].replace('/','.'))
                return p+2
            if tag=='e': return p+4
            if tag in 'BCDFIJSZ': return p+2
            if tag=='[':
                k=struct.unpack('>H',body[p:p+2])[0]; p+=2
                for _ in range(k): p=ev(p,collect)
                return p
            if tag=='@':
                k=struct.unpack('>H',body[p+2:p+4])[0]; p+=4
                for _ in range(k): p=ev(p+2,False)
                return p
            raise ValueError(tag)
        for _ in range(struct.unpack('>H',body[0:2])[0]):
            typ=cp[struct.unpack('>H',body[p:p+2])[0]]; k=struct.unpack('>H',body[p+2:p+4])[0]; p+=4
            for _ in range(k):
                en=cp[struct.unpack('>H',body[p:p+2])[0]]; p=ev(p+2, typ=='Lorg/spongepowered/asm/mixin/Mixin;' and en in ('value','targets'))
    return out
def scan(name,z,acc,over):
    for n in z.namelist():
        if n.endswith('.class'):
            b=z.read(n)
            if MIX in b:
                try: ts=targets(b)
                except Exception: ts=set()
                for t in ts: acc.setdefault(t,set()).add(name)
                if b'Lorg/spongepowered/asm/mixin/Overwrite;' in b: over.add((name,n.split('/')[-1],tuple(sorted(ts))[:2]))
    for n in z.namelist():
        if n.startswith('META-INF/jarjar/') and n.endswith('.jar'):
            try: scan(name, zipfile.ZipFile(io.BytesIO(z.read(n))), acc, over)
            except Exception: pass
I,D=sys.argv[1],sys.argv[2]
inst={}; o1=set()
for f in os.listdir(I):
    if f.endswith('.jar'):
        try: scan(f.split('-')[0][:28], zipfile.ZipFile(os.path.join(I,f)), inst, o1)
        except Exception: pass
for f in sorted(os.listdir(D)):
    if 'puzzleslib' in f or 'resourcefullib' in f: continue
    acc={}; over=set(); scan(f, zipfile.ZipFile(os.path.join(D,f)), acc, over)
    shared={t:sorted(inst[t]) for t in acc if t in inst}
    print(f'== {f}: {len(acc)} target classes, {len(shared)} also patched by installed mods; @Overwrite mixins: {len(over)}')
    for (_,cls,ts) in sorted(over): print('     OVERWRITE in', cls, '->', ts)
    for t,who in sorted(shared.items(), key=lambda kv:-len(kv[1]))[:12]:
        print(f'     {t.replace("net.minecraft.",""):70} also: {len(who)} ({", ".join(who[:5])})')
