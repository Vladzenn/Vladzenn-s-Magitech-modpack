import zipfile, io, os, sys, json, re
VAN='C:/Users/VladCodes/AppData/Roaming/.minecraft/libraries/net/minecraft/client/1.21.1-20240808.144430/client-1.21.1-20240808.144430-extra.jar'
M=sys.argv[1]; TARGETS=sys.argv[2].split(',')
files={}   # path -> list of (source, bytes)  (data/... paths)
builtin={} # pack name -> {path: bytes}
def add(src, z):
    for n in z.namelist():
        if n.startswith('data/') and n.endswith('.json'):
            files.setdefault(n,[]).append((src, z.read(n)))
        m=re.match(r'(?:resourcepacks|datapacks)/([^/]+)/(data/.+\.json)$', n)
        if m: builtin.setdefault(src+':'+m.group(1),{})[m.group(2)]=z.read(n)
    for n in z.namelist():
        if n.startswith('META-INF/jarjar/') and n.endswith('.jar'):
            try: add(src+'>'+n.split('/')[-1], zipfile.ZipFile(io.BytesIO(z.read(n))))
            except Exception: pass
add('vanilla', zipfile.ZipFile(VAN))
for _d in M.split(';'):
    for f in sorted(os.listdir(_d)):
        if f.endswith('.jar'): add(f, zipfile.ZipFile(os.path.join(_d,f)))
def J(b):
    try: return json.loads(b)
    except Exception: pass
    try:
        s=b.decode('utf-8','replace').lstrip('\ufeff')
        s=re.sub(r'(?m)//[^\n]*$','',s); s=re.sub(r',\s*([\]}])',r'\1',s)
        return json.loads(s)
    except Exception:
        return None
def rid(s): return s if ':' in s else 'minecraft:'+s
# tags
def tagfiles(kind):
    out={}
    for p,srcs in files.items():
        m=re.match(r'data/([^/]+)/tags/'+kind+r'/(.+)\.json$', p)
        if m:
            key=m.group(1)+':'+m.group(2); vals=[]
            for src,b in srcs:
                j=J(b) or {}
                if j.get('replace'): vals=[]
                for v in j.get('values',[]): vals.append(v['id'] if isinstance(v,dict) else v)
            out[key]=vals
    return out
BT=tagfiles('worldgen/biome'); FT=tagfiles('worldgen/placed_feature')
def resolve(tags, t, seen=None):
    seen=seen or set(); out=set()
    for v in tags.get(t,[]):
        if v.startswith('#'):
            if v[1:] not in seen: seen.add(v[1:]); out|=resolve(tags, rid(v[1:]), seen)
        else: out.add(rid(v))
    return out
def holderset(spec, tags):
    if spec is None: return set()
    if isinstance(spec,str): return resolve(tags, rid(spec[1:])) if spec.startswith('#') else {rid(spec)}
    if isinstance(spec,list): 
        s=set()
        for x in spec: s|=holderset(x,tags)
        return s
    if isinstance(spec,dict) and spec.get('type'): return {'<%s>'%spec.get('type')}
    return set()
def flist(spec):
    if isinstance(spec,str):
        if spec.startswith('#'): return sorted(resolve(FT, rid(spec[1:])))
        return [rid(spec)]
    if isinstance(spec,list): return [x for s in spec for x in flist(s)]
    if isinstance(spec,dict): return ['<inline feature>']
    return []
STEPS=['raw_generation','lakes','local_modifications','underground_structures','surface_structures','strongholds','underground_ores','underground_decoration','fluid_springs','vegetal_decoration','top_layer_modification']
def biome_features(b, override_pack=None):
    ns,path=b.split(':'); p=f'data/{ns}/worldgen/biome/{path}.json'
    src,raw = (override_pack, builtin[override_pack][p]) if override_pack and p in builtin.get(override_pack,{}) else files[p][-1]
    j=J(raw); feats=[[rid(x) if isinstance(x,str) else '<inline>' for x in (step if isinstance(step,list) else [step])] for step in j.get('features',[])]
    while len(feats)<len(STEPS): feats.append([])
    return src, feats
# modifiers
mods=[]
for p,srcs in sorted(files.items()):
    m=re.match(r'data/([^/]+)/neoforge/biome_modifier/(.+)\.json$', p) or re.match(r'data/([^/]+)/lithostitched/worldgen_modifier/(.+)\.json$', p)
    if not m: continue
    src,b=srcs[-1]; j=J(b)
    if not isinstance(j,dict): continue
    t=j.get('type','')
    if 'add_feature' in t or 'remove_feature' in t:
        step=j.get('step','?'); fs=flist(j.get('features', j.get('feature')))
        bs=holderset(j.get('biomes'),BT)
        mods.append((m.group(1)+':'+m.group(2), src.split('>')[0], t, step, fs, bs, p))
for pack_variant in [None]+[k for k in builtin if any('worldgen/biome/plains.json' in x for x in builtin[k])]:
    print('\n######## plains from', pack_variant or 'base data')
    final={}
    for b in TARGETS:
        src,feats=biome_features(b, pack_variant)
        applied=[]
        for (mid,msrc,t,step,fs,bs,p) in mods:
            if b in bs:
                i=STEPS.index(step) if step in STEPS else None
                if i is None: continue
                if 'add' in t:
                    feats[i]+= [f for f in fs if f not in feats[i]]
                else:
                    feats[i]=[f for f in feats[i] if f not in fs]
                applied.append((mid,msrc,t.split(':')[-1],step,fs[:4]))
        final[b]=feats
        print(f'== {b} (json from {src}); {len(applied)} modifiers apply')
        for a in applied: print('    ',a)
    A,B=TARGETS[:2]
    for i,st in enumerate(STEPS):
        fa,fb=final[A][i],final[B][i]; common=[f for f in fa if f in fb]
        for x in range(len(common)):
            for y in range(x+1,len(common)):
                f1,f2=common[x],common[y]
                if fb.index(f1)>fb.index(f2): print(f'CONFLICT step {st}: {A} has {f1} before {f2}; {B} has the reverse')
