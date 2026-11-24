import sys, zipfile, os, io, tomllib, re
d=sys.argv[1]
def manifest(z):
    try: t=z.read('META-INF/MANIFEST.MF').decode('utf-8','replace')
    except KeyError: return {}
    out={}
    for line in t.splitlines():
        if ':' in line: k,v=line.split(':',1); out[k.strip()]=v.strip()
    return out
def ver(name,z):
    for m in ('META-INF/neoforge.mods.toml',):
        if m in z.namelist():
            try: t=tomllib.loads(z.read(m).decode('utf-8','replace'))
            except Exception as e: print('TOMLERR\t'+name+'\t'+str(e)[:80], file=sys.stderr); return
            mods=t.get('mods') or []
            if not mods: return
            v=str(mods[0].get('version','1'))
            if '${file.jarVersion}' in v: v=v.replace('${file.jarVersion}', manifest(z).get('Implementation-Version','0.0NONE'))
            print(name+'\t'+v)
for f in sorted(os.listdir(d)):
    if not f.endswith('.jar'): continue
    z=zipfile.ZipFile(os.path.join(d,f)); ver(f,z)
    for n in z.namelist():
        if n.startswith('META-INF/jarjar/') and n.endswith('.jar'):
            ver(f+'>'+n.split('/')[-1], zipfile.ZipFile(io.BytesIO(z.read(n))))
