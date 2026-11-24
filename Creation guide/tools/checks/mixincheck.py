import sys, zipfile, io, os, json, re, tomllib
d=sys.argv[1]; problems=0; checked=0
def strip_json(b):
    t=b.decode('utf-8','replace')
    t=re.sub(r'//[^\n]*','',t)  # some configs have comments
    return json.loads(t)
def configs(z):
    names=set(z.namelist()); out=set()
    if 'META-INF/neoforge.mods.toml' in names:
        try:
            t=tomllib.loads(z.read('META-INF/neoforge.mods.toml').decode('utf-8','replace'))
            for m in t.get('mixins') or []:
                if isinstance(m,dict) and m.get('config'): out.add(m['config'])
        except Exception: pass
    mf=z.read('META-INF/MANIFEST.MF').decode('utf-8','replace') if 'META-INF/MANIFEST.MF' in names else ''
    m=re.search(r'MixinConfigs:\s*((?:.*\n(?: .*\n)*))', mf)
    if m:
        for c in re.sub(r'\r?\n ','',m.group(1)).split(','):
            if c.strip(): out.add(c.strip())
    return out
def check(name,z):
    global problems, checked
    names=set(z.namelist()); n_classes=sum(1 for x in names if x.endswith('.class')); n_java=sum(1 for x in names if x.endswith('.java'))
    if n_java and not n_classes:
        print(f'SOURCES-ONLY {name}: {n_java} .java files, 0 classes'); problems+=1
    for c in sorted(configs(z)):
        if c not in names:
            print(f'NOCONFIG {name}: mixin config {c} listed but not in jar'); problems+=1; continue
        try: cfg=strip_json(z.read(c))
        except Exception as e: print(f'BADJSON {name}: {c}: {e}'); problems+=1; continue
        pkg=(cfg.get('package') or '').replace('.','/')
        if cfg.get('plugin') is not None and not pkg: continue
        for side in ('mixins','client','server'):
            for m in cfg.get(side) or []:
                checked+=1
                p=f"{pkg}/{m.replace('.','/')}.class"
                if p not in names:
                    print(f"MISSING {name}: {c} [{side}] {m} (required={cfg.get('required')})"); problems+=1
def walk(name,z):
    check(name,z)
    paths=[x for x in z.namelist() if x.startswith('META-INF/jarjar/') and x.endswith('.jar')]
    if 'META-INF/jarjar/metadata.json' in z.namelist():
        try: paths+= [j['path'] for j in json.loads(z.read('META-INF/jarjar/metadata.json')).get('jars',[]) if j['path'] not in paths]
        except Exception: pass
    for p in paths:
        try: walk(name+'>'+p.split('/')[-1], zipfile.ZipFile(io.BytesIO(z.read(p))))
        except KeyError: pass
        except Exception as e: print('NESTERR',name,p,e)
for f in sorted(os.listdir(d)):
    if f.endswith('.jar'):
        try: walk(f, zipfile.ZipFile(os.path.join(d,f)))
        except Exception as e: print('BADJAR',f,e); problems+=1
print(f'{checked} mixin entries checked, {problems} problems')
