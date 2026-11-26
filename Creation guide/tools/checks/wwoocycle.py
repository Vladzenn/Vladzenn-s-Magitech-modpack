"""Feature-order cycle check for a pack that uses WWOO (and no Nature's Spirit).

  python -I wwoocycle.py "<mods dir>[;<more dirs>]" "<pack>/overrides/kubejs/data"

Builds every overworld biome's feature list the way the game would: vanilla data, every mod jar's data (via
featurecycle.py), then WWOO's built-in packs (resources/wwoo_main and resources/vanilla_backport_compat, which it
enables itself), then the pack's KubeJS data overrides on top, then NeoForge biome modifiers / Lithostitched worldgen
modifiers. Prints the number of cycle groups (0 = no "Feature order cycle found" crash) and the edges involved.
"""
import io, json, os, re, runpy, sys, contextlib, zipfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
mods_dir, kjs = sys.argv[1], Path(sys.argv[2])
sys.argv = [str(HERE / "featurecycle.py"), mods_dir, "minecraft:plains,minecraft:forest"]
with contextlib.redirect_stdout(io.StringIO()):
    g = runpy.run_path(str(HERE / "featurecycle.py"))
files, mods, STEPS, BT, J, rid, resolve = g["files"], g["mods"], g["STEPS"], g["BT"], g["J"], g["rid"], g["resolve"]

# WWOO's built-in packs (loaded by the mod itself, above mod data)
over = {}
wwoo = [os.path.join(d, f) for d in mods_dir.split(";") for f in os.listdir(d) if f.startswith("wwoo") and f.endswith(".jar")]
if not wwoo:
    sys.exit("no WWOO jar in the mods folder")
z = zipfile.ZipFile(wwoo[0])
for pack in ("wwoo_main", "vanilla_backport_compat"):
    for n in z.namelist():
        m = re.match(rf"resources/{pack}/(data/.+\.json)$", n)
        if m:
            over[m.group(1)] = z.read(n)
# the pack's own KubeJS data overrides win over everything
for p in kjs.rglob("*.json"):
    over["data/" + p.relative_to(kjs).as_posix()] = p.read_bytes()


def raw(path):
    if path in over:
        return over[path]
    return files[path][-1][1] if path in files else None


biomes = sorted({re.sub(r"^data/([^/]+)/worldgen/biome/(.+)\.json$", r"\1:\2", p) for p in list(files) + list(over)
                 if re.match(r"data/[^/]+/worldgen/biome/.+\.json$", p)})
overworld = resolve(BT, "minecraft:is_overworld") | resolve(BT, "c:is_overworld")
final = {}
for b in biomes:
    if not (b in overworld or (b.startswith("minecraft:") and not any(k in b for k in ("nether", "end", "basalt", "crimson", "warped", "soul_sand", "the_void")))):
        continue
    ns, path = b.split(":")
    j = J(raw(f"data/{ns}/worldgen/biome/{path}.json") or b"")
    if not isinstance(j, dict):
        continue
    feats = [[rid(x) if isinstance(x, str) else "<inline>" for x in (s if isinstance(s, list) else [s])] for s in j.get("features", [])]
    while len(feats) < len(STEPS):
        feats.append([])
    for (mid, msrc, t, step, fs, bs, p) in mods:
        if b in bs and step in STEPS:
            i = STEPS.index(step)
            feats[i] = feats[i] + [f for f in fs if f not in feats[i]] if "add" in t else [f for f in feats[i] if f not in fs]
    final[b] = feats

adj, by = {}, {}
for b, fe in final.items():
    seq = [(i, f) for i, st in enumerate(fe) for f in st]
    for x, y in zip(seq, seq[1:]):
        adj.setdefault(x, set()).add(y)
        by.setdefault((x, y), set()).add(b)
sys.setrecursionlimit(100000)
idx, low, st, on, out, c = {}, {}, [], set(), [], [0]


def sc(v):
    idx[v] = low[v] = c[0]; c[0] += 1; st.append(v); on.add(v)
    for w in adj.get(v, ()):
        if w not in idx:
            sc(w); low[v] = min(low[v], low[w])
        elif w in on:
            low[v] = min(low[v], idx[w])
    if low[v] == idx[v]:
        comp = []
        while True:
            w = st.pop(); on.discard(w); comp.append(w)
            if w == v:
                break
        if len(comp) > 1:
            out.append(comp)


for v in list(adj):
    if v not in idx:
        sc(v)
wwoo_b = sum(1 for p in over if re.match(r"data/minecraft/worldgen/biome/", p))
print(f"{len(final)} overworld biomes ({wwoo_b} vanilla biomes rewritten by WWOO/KubeJS), {len(out)} cycle group(s)")
for comp in out:
    cs = set(comp)
    edges = [(x[1], y[1], sorted(by[(x, y)])[:3]) for x in comp for y in adj.get(x, ()) if y in cs]
    print("  cycle of", len(comp), "features; edges:", edges[:10])
