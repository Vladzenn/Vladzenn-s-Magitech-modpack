import sys, zipfile, io, os, re, tomllib, json
paths=[l.strip() for l in open(sys.argv[1],encoding='utf-8') if l.strip()]
mods={'minecraft':'1.21.1','neoforge':'21.1.267'}; deps=[]; owners={}
def manifest(z):
    try: t=z.read('META-INF/MANIFEST.MF').decode('utf-8','replace')
    except KeyError: return {}
    return {k.strip():v.strip() for k,v in (l.split(':',1) for l in t.splitlines() if ':' in l)}
def read(name,z):
    if 'META-INF/neoforge.mods.toml' not in z.namelist(): return
    try: t=tomllib.loads(z.read('META-INF/neoforge.mods.toml').decode('utf-8','replace'))
    except Exception as e: print('TOMLERR',name,e); return
    for m in t.get('mods') or []:
        v=str(m.get('version','0'))
        if '${file.jarVersion}' in v: v=v.replace('${file.jarVersion}',manifest(z).get('Implementation-Version','0'))
        mid=m['modId']
        if mid in mods and mid not in ('minecraft','neoforge'): pass
        mods[mid]=v; owners.setdefault(mid,[]).append(name)
    for owner,dl in (t.get('dependencies') or {}).items():
        if not isinstance(dl,list): continue
        for d in dl:
            if not isinstance(d,dict): continue
            typ=d.get('type')
            if typ is None: typ='required' if d.get('mandatory',False) else 'optional'
            deps.append((name,owner,d.get('modId'),str(typ).lower(),d.get('versionRange','*'),str(d.get('side','BOTH')).upper()))
for p in paths:
    z=zipfile.ZipFile(p); n=os.path.basename(p); read(n,z)
    nested=[nn for nn in z.namelist() if nn.startswith('META-INF/jarjar/') and nn.endswith('.jar')]
    if 'META-INF/jarjar/metadata.json' in z.namelist():
        nested+= [j['path'] for j in json.loads(z.read('META-INF/jarjar/metadata.json')).get('jars',[]) if j['path'] not in nested]
    def walk(n,z,nested):
      for nn in nested:
        try:
            zz=zipfile.ZipFile(io.BytesIO(z.read(nn))); read(n+'>'+nn.split('/')[-1], zz)
            sub=[]
            if 'META-INF/jarjar/metadata.json' in zz.namelist():
                sub=[j['path'] for j in json.loads(zz.read('META-INF/jarjar/metadata.json')).get('jars',[])]
            walk(n+'>'+nn.split('/')[-1], zz, sub)
        except Exception as e: print('NESTERR',n,nn,e)
    walk(n,z,nested)
    for nn in []:
        if True:
            try: read(n+'>'+nn.split('/')[-1], zipfile.ZipFile(io.BytesIO(z.read(nn))))
            except Exception as e: print('NESTERR',n,nn,e)
def key(v):
    v=re.split(r'[+]',v)[0]
    parts=re.findall(r'\d+|[a-zA-Z]+',v); out=[]
    for x in parts: out.append((0,int(x)) if x.isdigit() else (-1,x))
    return out
def inrange(v,r):
    r=r.strip()
    if r in ('','*'): return True
    for part in re.findall(r'[\[\(][^\]\)]*[\]\)]|[^,\s]+',r):
        if part[0] in '[(':
            lo,_,hi=part[1:-1].partition(',') if ',' in part else (part[1:-1],None,part[1:-1])
            ok=True; kv=key(v)
            if lo.strip(): ok&= kv>=key(lo) if part[0]=='[' else kv>key(lo)
            if hi is not None and hi.strip(): ok&= kv<=key(hi) if part[-1]==']' else kv<key(hi)
            if ok: return True
        else:
            if key(v)>=key(part): return True
    return False
issues=0
dups={m:o for m,o in owners.items() if len(set(o))>1 and not any('>' in x for x in o)}
for m,o in dups.items(): print('DUPLICATE modId',m,o); issues+=1
for name,owner,mid,typ,rng,side in deps:
    if side=='SERVER': continue
    if typ in ('required',):
        if mid not in mods: print(f'MISSING  {owner} ({name}) requires {mid} {rng}'); issues+=1
        elif not inrange(mods[mid],rng): print(f'RANGE?   {owner} requires {mid} {rng}, have {mods[mid]}'); issues+=1
    elif typ=='incompatible' and mid in mods and inrange(mods[mid],rng):
        print(f'INCOMPAT {owner} ({name}) is incompatible with {mid} {rng}, have {mods[mid]}'); issues+=1
    elif typ=='discouraged' and mid in mods and inrange(mods[mid],rng):
        print(f'DISCOURAGED {owner} vs {mid}')
print(len(paths),'jars,',len(mods),'mod ids,',issues,'issues')
