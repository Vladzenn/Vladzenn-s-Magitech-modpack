import sys, runpy, re, io, contextlib, json
M=sys.argv[1]
sys.argv=[sys.argv[0], M, 'minecraft:plains,ars_nouveau:archwood_forest']
with contextlib.redirect_stdout(io.StringIO()):
    g=runpy.run_path(sys.argv[0].replace('cyclefix.py','featurecycle.py'))
files,builtin,mods,STEPS,BT,J,rid=g['files'],g['builtin'],g['mods'],g['STEPS'],g['BT'],g['J'],g['rid']
ENABLED=['natures_spirit-2.3.2-1.21.1.jar:modified_'+n for n in 'dark_forest swamp taiga plains flower_forest windswept_hills badlands birch_forest jungle desert savannas mountain_biomes'.split()]
def load(b):
    ns,path=b.split(':'); p=f'data/{ns}/worldgen/biome/{path}.json'; raw=files[p][-1][1] if p in files else None; src='base'
    for pk in ENABLED:
        if p in builtin.get(pk,{}): raw=builtin[pk][p]; src=pk.split(':')[1]
    j=J(raw) if raw else None
    if not isinstance(j,dict):
        print('  skipped (unparsed):',b); return src,None
    feats=[[rid(x) if isinstance(x,str) else '<inline>' for x in (s if isinstance(s,list) else [s])] for s in j.get('features',[])]
    while len(feats)<len(STEPS): feats.append([])
    return src,feats
biomes=sorted(set(re.sub(r'^data/([^/]+)/worldgen/biome/(.+)\.json$', r'\1:\2', p) for p in files if re.match(r'data/[^/]+/worldgen/biome/.+\.json$', p)))
over=g['resolve'](BT,'minecraft:is_overworld')|g['resolve'](BT,'c:is_overworld')
def build(fix=None):
    final={}
    for b in biomes:
        if not (b in over or (b.startswith('minecraft:') and not any(k in b for k in ('nether','end','basalt','crimson','warped','soul_sand','the_void')))): continue
        src,feats=load(b)
        if feats is None: continue
        if fix and b in fix: feats=fix[b](feats)
        for (mid,msrc,t,step,fs,bs,p) in mods:
            if b in bs and step in STEPS:
                i=STEPS.index(step)
                feats[i]= feats[i]+[f for f in fs if f not in feats[i]] if 'add' in t else [f for f in feats[i] if f not in fs]
        final[b]=feats
    return final
def cycles(final):
    adj={}; by={}
    for b,fe in final.items():
        seq=[(i,f) for i,st in enumerate(fe) for f in st]
        for x,y in zip(seq,seq[1:]): adj.setdefault(x,set()).add(y); by.setdefault((x,y),set()).add(b)
    sys.setrecursionlimit(100000); idx={}; low={}; st=[]; on=set(); out=[]; c=[0]
    def sc(v):
        idx[v]=low[v]=c[0]; c[0]+=1; st.append(v); on.add(v)
        for w in adj.get(v,()):
            if w not in idx: sc(w); low[v]=min(low[v],low[w])
            elif w in on: low[v]=min(low[v],idx[w])
        if low[v]==idx[v]:
            comp=[]
            while True:
                w=st.pop(); on.discard(w); comp.append(w)
                if w==v: break
            if len(comp)>1: out.append(comp)
    for v in list(adj):
        if v not in idx: sc(v)
    return out,adj,by
f0=build(); c0,adj,by=cycles(f0)
print(f'as shipped: {len(f0)} overworld biomes, {len(c0)} cycle group(s)')
for comp in c0:
    cs=set(comp); single=[(x[1],y[1],sorted(by[(x,y)])) for x in comp for y in adj.get(x,()) if y in cs and len(by[(x,y)])==1]
    print('  features in cycle:', len(comp), '| edges used by a single biome:', [(a,b,c[0]) for a,b,c in single][:12])
src,arch=load('ars_nouveau:archwood_forest'); veg=arch[STEPS.index('vegetal_decoration')]
print('archwood_forest vegetal_decoration as shipped:', veg)
def fix_arch(feats):
    v=feats[STEPS.index('vegetal_decoration')]
    if 'minecraft:forest_flowers' in v and 'minecraft:trees_plains' in v:
        v.remove('minecraft:forest_flowers'); v.insert(v.index('minecraft:trees_plains')+1,'minecraft:forest_flowers')
    return feats
f1=build({'ars_nouveau:archwood_forest':fix_arch}); c1,_,_=cycles(f1)
print('archwood_forest vegetal_decoration fixed:', f1['ars_nouveau:archwood_forest'][STEPS.index('vegetal_decoration')][:len(veg)])
print(f'after fix: {len(c1)} cycle group(s)')
