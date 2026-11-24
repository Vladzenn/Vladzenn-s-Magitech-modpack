import sys, zipfile, io, os, json, struct, tomllib
MODDESC=b'Lnet/neoforged/fml/common/Mod;'
def mod_value(b):
    """Return the value of @net.neoforged.fml.common.Mod on a class file, or None."""
    if MODDESC not in b: return None
    pos=8; n=struct.unpack('>H',b[pos:pos+2])[0]; pos+=2; cp=[None]*n; i=1
    while i<n:
        t=b[pos]; pos+=1
        if t==1:
            l=struct.unpack('>H',b[pos:pos+2])[0]; cp[i]=b[pos+2:pos+2+l].decode('utf-8','replace'); pos+=2+l
        elif t in (3,4): pos+=4
        elif t in (5,6): pos+=8; i+=1
        elif t in (7,8,16,19,20): pos+=2
        elif t in (9,10,11,12,17,18): pos+=4
        elif t==15: pos+=3
        else: return '?'
        i+=1
    pos+=6; ic=struct.unpack('>H',b[pos:pos+2])[0]; pos+=2+2*ic
    def skip_attrs(pos):
        c=struct.unpack('>H',b[pos:pos+2])[0]; pos+=2
        for _ in range(c):
            l=struct.unpack('>I',b[pos+2:pos+6])[0]; pos+=6+l
        return pos
    for _ in range(2):  # fields, methods
        c=struct.unpack('>H',b[pos:pos+2])[0]; pos+=2
        for _ in range(c): pos=skip_attrs(pos+6)
    c=struct.unpack('>H',b[pos:pos+2])[0]; pos+=2
    for _ in range(c):
        name=cp[struct.unpack('>H',b[pos:pos+2])[0]]; l=struct.unpack('>I',b[pos+2:pos+6])[0]; body=b[pos+6:pos+6+l]; pos+=6+l
        if name!='RuntimeVisibleAnnotations': continue
        p=2
        for _ in range(struct.unpack('>H',body[0:2])[0]):
            typ=cp[struct.unpack('>H',body[p:p+2])[0]]; pairs=struct.unpack('>H',body[p+2:p+4])[0]; p+=4
            val=None
            def ev(p):
                tag=chr(body[p]); p+=1
                if tag=='e': return p+4, None
                if tag in 'BCDFIJSZcs': return p+2, (cp[struct.unpack('>H',body[p:p+2])[0]] if tag=='s' else None)
                if tag=='[':
                    for _ in range(struct.unpack('>H',body[p:p+2])[0]): p=ev(p+2 if False else p+0)[0] if False else p
                    n=struct.unpack('>H',body[p:p+2])[0]; p+=2
                    for _ in range(n): p=ev(p)[0]
                    return p, None
                if tag=='@':
                    n=struct.unpack('>H',body[p+2:p+4])[0]; p+=4
                    for _ in range(n): p=ev(p+2)[0]
                    return p, None
                raise ValueError(tag)
            for _ in range(pairs):
                en=cp[struct.unpack('>H',body[p:p+2])[0]]; p, v = ev(p+2)
                if en=='value' and v is not None: val=v
            if typ=='Lnet/neoforged/fml/common/Mod;': return val
    return '?'
issues=0
def check(name,z):
    global issues
    names=z.namelist(); declared=set(); loader=None
    if 'META-INF/neoforge.mods.toml' in names:
        try:
            t=tomllib.loads(z.read('META-INF/neoforge.mods.toml').decode('utf-8','replace')); loader=t.get('modLoader')
            declared={m.get('modId') for m in t.get('mods') or []}
        except Exception as e: print('TOMLERR',name,e)
    entry={}
    for x in names:
        if x.endswith('.class'):
            b=z.read(x)
            if MODDESC in b:
                v=mod_value(b)
                if v: entry.setdefault(v,[]).append(x)
    for v,cls in entry.items():
        if v not in declared:
            print(f'DANGLING {name}: @Mod("{v}") in {cls[0]} but the jar declares {sorted(declared) or "nothing"}'); issues+=1
    if loader=='javafml':
        for m in declared - set(entry):
            print(f'info: {name}: declares {m} with no @Mod class (fine for data/asset-only mods)')
def walk(name,z):
    check(name,z)
    paths=[x for x in z.namelist() if x.startswith('META-INF/jarjar/') and x.endswith('.jar')]
    if 'META-INF/jarjar/metadata.json' in z.namelist():
        try: paths+=[j['path'] for j in json.loads(z.read('META-INF/jarjar/metadata.json')).get('jars',[]) if j['path'] not in paths]
        except Exception: pass
    for p in paths:
        try: walk(name+'>'+p.split('/')[-1], zipfile.ZipFile(io.BytesIO(z.read(p))))
        except KeyError: pass
for d in sys.argv[1:]:
    for f in sorted(os.listdir(d)):
        if f.endswith('.jar'): walk(f, zipfile.ZipFile(os.path.join(d,f)))
print(issues,'dangling entry points')
