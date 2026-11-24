#!/usr/bin/env python3
"""Fetch reference modpacks and build per-pack mod lists plus a cross-pack overview.

Usage (always run with -I so nothing is imported from the downloaded folders):
  python -I refpacks.py "<reference-packs dir>" [--mc 1.21.1] [--targets neoforge:1.21.1,fabric:1.21.1]
                        [--no-latest] [--offline]

Reads <dir>/packs.txt (see the header of that file).
  * Modrinth packs: the newest release + the newest build per loader for each --mc version
    are downloaded to <dir>/<slug>/ (hash-checked, skipped if already present).
  * CurseForge packs: can't be fetched (no API key). Drop the exported .zip into <dir>/<slug>/.
Outputs:
  <dir>/<slug>/<version>.md        mod list for that pack version
  <dir>/<slug>/<version>/...       non-jar override files (configs, options.txt, kubejs ...) for reference
  <dir>/overview.md                every mod across all packs, how many packs use it, and whether
                                   it has a build for each --targets loader:version
  <dir>/catalog.json               raw data
"""
import argparse, hashlib, html, json, re, sys, time, zipfile
import urllib.error, urllib.parse, urllib.request
from datetime import date
from pathlib import Path

API = "https://api.modrinth.com/v2"
UA = "modpack-planner/0.1 (personal use)"
OVERRIDE_DIRS = ("overrides", "client-overrides", "server-overrides")
SKIP_EXTRACT_EXT = (".jar", ".zip", ".mrpack", ".exe", ".dll", ".so", ".dylib")
MAX_EXTRACT = 5 * 1024 * 1024
# Modrinth project ids: Fabric API, Sinytra Connector, Forgified Fabric API
FABRIC_ON_NEOFORGE = {"P7dR8mSH", "u58R1TMW", "Aqlf1Shp"}


# ---------------------------------------------------------------- http helpers
def http(url, data=None, tries=4):
    headers = {"User-Agent": UA}
    body = None
    if data is not None:
        body = json.dumps(data).encode()
        headers["Content-Type"] = "application/json"
    for i in range(tries):
        try:
            req = urllib.request.Request(url, data=body, headers=headers)
            with urllib.request.urlopen(req, timeout=120) as r:
                return r.read()
        except urllib.error.HTTPError as e:
            if e.code == 429 and i < tries - 1:
                time.sleep(int(e.headers.get("X-Ratelimit-Reset", "10")) + 1)
                continue
            raise
        except urllib.error.URLError:
            if i < tries - 1:
                time.sleep(3)
                continue
            raise


def api(path, data=None, **params):
    url = API + path
    if params:
        url += "?" + urllib.parse.urlencode(
            {k: json.dumps(v) if isinstance(v, (list, dict)) else v for k, v in params.items()})
    return json.loads(http(url, data))


def file_sha512(p):
    h = hashlib.sha512()
    with open(p, "rb") as f:
        while chunk := f.read(1 << 20):
            h.update(chunk)
    return h.hexdigest()


def download(url, dest, sha512):
    if not url.startswith("https://cdn.modrinth.com/"):
        raise RuntimeError(f"refusing non-Modrinth download: {url}")
    if dest.exists() and file_sha512(dest) == sha512:
        return False
    tmp = dest.with_name(dest.name + ".part")
    h = hashlib.sha512()
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    with urllib.request.urlopen(req, timeout=600) as r, open(tmp, "wb") as f:
        while chunk := r.read(1 << 20):
            f.write(chunk)
            h.update(chunk)
    if h.hexdigest() != sha512:
        tmp.unlink()
        raise RuntimeError(f"hash mismatch for {url}")
    tmp.replace(dest)
    return True


def safe_name(s):
    return re.sub(r'[<>:"/\\|?*]+', "_", s)


# ---------------------------------------------------------------- packs.txt
def read_packs(root):
    packs = []
    for line in (root / "packs.txt").read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if not line or line.startswith("#"):
            continue
        parts = [p.strip() for p in line.split("|")]
        ref = parts[0]
        slug = ref.rstrip("/").split("/")[-1]
        packs.append(dict(
            ref=ref, slug=slug,
            source="curseforge" if "curseforge.com" in ref else "modrinth",
            favored=len(parts) > 1 and parts[1].lower() == "favored",
            note=parts[2] if len(parts) > 2 else "",
            options=set((parts[3] if len(parts) > 3 else "").lower().split())))
    return packs


# ---------------------------------------------------------------- version choice
def pick_versions(vs, mcs, include_latest):
    vs = sorted(vs, key=lambda v: v["date_published"], reverse=True)
    picked = {}

    def best(cands):
        rel = [v for v in cands if v["version_type"] == "release"]
        return (rel or cands)[0] if cands else None

    def add(v, why):
        if v["id"] in picked:
            picked[v["id"]]["why"].append(why)
        else:
            picked[v["id"]] = {"v": v, "why": [why]}

    if include_latest and vs:
        add(best(vs), "newest release")
    for mc in mcs:
        loaders = sorted({l for v in vs if mc in v["game_versions"] for l in v["loaders"]})
        for l in loaders:
            v = best([v for v in vs if mc in v["game_versions"] and l in v["loaders"]])
            add(v, f"newest {l} {mc}")
    return list(picked.values())


# ---------------------------------------------------------------- pack parsing
def extract_overrides(z, base):
    base = base.resolve()
    n = 0
    for info in z.infolist():
        name = info.filename
        top = name.split("/", 1)[0]
        if top not in OVERRIDE_DIRS or name.endswith("/"):
            continue
        if name.lower().endswith(SKIP_EXTRACT_EXT) or info.file_size > MAX_EXTRACT:
            continue
        dest = (base / name).resolve()
        if base not in dest.parents:
            continue  # path traversal guard
        dest.parent.mkdir(parents=True, exist_ok=True)
        if not dest.exists() or dest.stat().st_size != info.file_size:
            dest.write_bytes(z.read(info))
        n += 1
    return n


def parse_mrpack(path, extract_to):
    with zipfile.ZipFile(path) as z:
        idx = json.loads(z.read("modrinth.index.json"))
        entries = []
        for f in idx.get("files", []):
            url = (f.get("downloads") or [""])[0]
            m = re.search(r"cdn\.modrinth\.com/data/([A-Za-z0-9]+)/versions/([A-Za-z0-9]+)/", url)
            entries.append(dict(
                path=f["path"], file=f["path"].rsplit("/", 1)[-1], sha1=f["hashes"].get("sha1"),
                pid=m.group(1) if m else None, url=url, env=f.get("env"), origin="index"))
        overrides = []
        for info in z.infolist():
            name = info.filename
            top = name.split("/", 1)[0]
            if top not in OVERRIDE_DIRS or name.endswith("/"):
                continue
            rel = name.split("/", 1)[1]
            item = dict(path=rel, top=top, size=info.file_size)
            if re.match(r"(mods|resourcepacks|shaderpacks)/[^/]+\.(jar|zip)$", rel):
                item["sha1"] = hashlib.sha1(z.read(info)).hexdigest()
            overrides.append(item)
        n_extracted = extract_overrides(z, extract_to)
    return idx, entries, overrides, n_extracted


def parse_cf_zip(path, extract_to):
    with zipfile.ZipFile(path) as z:
        man = json.loads(z.read("manifest.json"))
        mods = []
        if "modlist.html" in z.namelist():
            h = z.read("modlist.html").decode("utf-8", "replace")
            for href, name in re.findall(r'<a href="([^"]+)">([^<]+)</a>', h):
                mods.append(dict(name=html.unescape(name.strip()), cf_slug=href.rstrip("/").split("/")[-1], url=href))
        overrides = []
        odir = man.get("overrides", "overrides")
        for info in z.infolist():
            if info.filename.startswith(odir + "/") and not info.filename.endswith("/"):
                overrides.append(dict(path=info.filename.split("/", 1)[1], top=odir, size=info.file_size))
        n_extracted = extract_overrides(z, extract_to)
    return man, mods, overrides, n_extracted


# ---------------------------------------------------------------- main
def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("root")
    ap.add_argument("--mc", default="1.21.1", help="comma list of MC versions to fetch reference builds for")
    ap.add_argument("--targets", default="neoforge:1.21.1,fabric:1.21.1",
                    help="loader:version pairs to check every mod against")
    ap.add_argument("--no-latest", action="store_true", help="don't fetch each pack's newest release")
    ap.add_argument("--offline", action="store_true", help="don't download, only re-analyse what's on disk")
    a = ap.parse_args()
    root = Path(a.root)
    mcs = [m.strip() for m in a.mc.split(",") if m.strip()]
    targets = [tuple(t.split(":")) for t in a.targets.split(",") if t.strip()]

    packs = read_packs(root)
    builds = []      # one per downloaded pack version
    for p in packs:
        pdir = root / p["slug"]
        pdir.mkdir(parents=True, exist_ok=True)
        if p["source"] == "modrinth":
            chosen = []
            p["title"] = api(f"/project/{p['slug']}")["title"]
            if not a.offline:
                vs = api(f"/project/{p['slug']}/version")
                for c in pick_versions(vs, mcs, not (a.no_latest or "no-latest" in p["options"])):
                    v = c["v"]
                    f = next((x for x in v["files"] if x["primary"]), v["files"][0])
                    stem = safe_name(f"{v['version_number']}-{'+'.join(v['loaders'])}")
                    dest = pdir / f"{stem}.mrpack"
                    got = download(f["url"], dest, f["hashes"]["sha512"])
                    print(f"[{p['slug']}] {stem}: {'downloaded' if got else 'up to date'} ({f['size'] // 1024} KB) <- {', '.join(c['why'])}")
                    chosen.append((dest, stem, c["why"], v))
                (pdir / "versions.json").write_text(json.dumps(
                    [{"file": d.name, "why": w, "version_number": v["version_number"], "loaders": v["loaders"],
                      "game_versions": v["game_versions"], "date": v["date_published"][:10],
                      "type": v["version_type"]} for d, s, w, v in chosen], indent=2), encoding="utf-8")
            else:
                meta = json.loads((pdir / "versions.json").read_text(encoding="utf-8")) if (pdir / "versions.json").exists() else []
                for m in meta:
                    d = pdir / m["file"]
                    chosen.append((d, d.stem, m["why"], {"version_number": m["version_number"], "loaders": m["loaders"],
                                                          "game_versions": m["game_versions"], "date_published": m["date"],
                                                          "version_type": m["type"]}))
            for dest, stem, why, v in chosen:
                idx, entries, overrides, nx = parse_mrpack(dest, pdir / stem)
                builds.append(dict(pack=p, stem=stem, why=why, mc=idx.get("dependencies", {}).get("minecraft"),
                                   loaders={k: v2 for k, v2 in idx.get("dependencies", {}).items() if k != "minecraft"},
                                   date=v["date_published"][:10], vtype=v["version_type"],
                                   entries=entries, overrides=overrides, extracted=nx, kind="mrpack"))
        else:
            zips = sorted(pdir.glob("*.zip"))
            if not zips:
                print(f"[{p['slug']}] CurseForge pack: no .zip in {pdir} yet - add it manually")
                continue
            for zp in zips:
                man, mods, overrides, nx = parse_cf_zip(zp, pdir / zp.stem)
                ml = man.get("minecraft", {})
                builds.append(dict(pack=p, stem=zp.stem, why=["manual CurseForge zip"], mc=ml.get("version"),
                                   loaders={l["id"]: "" for l in ml.get("modLoaders", [])}, date="", vtype="",
                                   entries=[dict(file=m["name"], cf_slug=m["cf_slug"], url=m["url"], pid=None,
                                                 sha1=None, origin="curseforge") for m in mods],
                                   overrides=overrides, extracted=nx, kind="curseforge",
                                   cf_file_count=len(man.get("files", []))))

    # identify jars bundled in overrides by hash
    ov_hashes = sorted({o["sha1"] for b in builds for o in b["overrides"] if o.get("sha1")})
    ov_found = {}
    for i in range(0, len(ov_hashes), 200):
        ov_found.update(api("/version_files", {"hashes": ov_hashes[i:i + 200], "algorithm": "sha1"}))
    for b in builds:
        for o in b["overrides"]:
            v = ov_found.get(o.get("sha1"))
            if v:
                b["entries"].append(dict(path=o["path"], file=o["path"].rsplit("/", 1)[-1], sha1=o["sha1"],
                                         pid=v["project_id"], url="", env=None, origin="override (bundled jar)"))
                o["identified"] = v["project_id"]

    # match CurseForge mods to Modrinth by slug (best effort)
    cf_slugs = sorted({e["cf_slug"] for b in builds for e in b["entries"] if e.get("cf_slug")})
    cf_map = {}
    for i in range(0, len(cf_slugs), 80):
        for proj in api("/projects", ids=cf_slugs[i:i + 80]):
            cf_map[proj["slug"]] = proj["id"]
    for b in builds:
        for e in b["entries"]:
            if e.get("cf_slug") and e["cf_slug"] in cf_map:
                e["pid"] = cf_map[e["cf_slug"]]
                e["origin"] = "curseforge (matched on Modrinth by slug)"

    # project metadata
    pids = sorted({e["pid"] for b in builds for e in b["entries"] if e.get("pid")})
    projects = {}
    for i in range(0, len(pids), 80):
        for proj in api("/projects", ids=pids[i:i + 80]):
            projects[proj["id"]] = dict(
                slug=proj["slug"], title=proj["title"], type=proj["project_type"],
                categories=proj.get("categories", []), client=proj.get("client_side"),
                server=proj.get("server_side"), loaders=proj.get("loaders", []),
                game_versions=proj.get("game_versions", []), updated=proj.get("updated", "")[:10],
                description=proj.get("description", ""))

    # compatibility: does each mod have a build for loader:version?
    sha_for_pid = {}
    for b in builds:
        for e in b["entries"]:
            if e.get("pid") and e.get("sha1"):
                sha_for_pid.setdefault(e["pid"], e["sha1"])
    avail = {pid: {} for pid in pids}
    for loader, mc in targets:
        key = f"{loader} {mc}"
        hashes = list(sha_for_pid.values())
        found = {}
        for i in range(0, len(hashes), 200):
            found.update(api("/version_files/update", {"hashes": hashes[i:i + 200], "algorithm": "sha1",
                                                         "loaders": [loader], "game_versions": [mc]}))
        for pid, sha in sha_for_pid.items():
            v = found.get(sha)
            if not v:
                avail[pid][key] = None
                continue
            req = {d.get("project_id") for d in v.get("dependencies", []) if d["dependency_type"] == "required"}
            # a "NeoForge" build that needs Fabric API / Connector is really a Fabric mod run through Sinytra Connector
            needs_connector = loader in ("neoforge", "forge") and bool(req & FABRIC_ON_NEOFORGE)
            avail[pid][key] = dict(version=v["version_number"],
                                   type="connector" if needs_connector else v["version_type"])
        for pid in pids:
            if pid not in sha_for_pid:  # CurseForge-matched: project-level guess only
                pr = projects.get(pid, {})
                ok = loader in pr.get("loaders", []) and mc in pr.get("game_versions", [])
                avail[pid][key] = dict(version="~ (project lists it)", type="guess") if ok else None

    write_outputs(root, packs, builds, projects, avail, targets)


# ---------------------------------------------------------------- output
def cell(x):
    return str(x).replace("|", "\\|").replace("\n", " ")


def avail_mark(a, ptype):
    if ptype not in ("mod", None):
        return "n/a"
    if a is None:
        return "NO"
    if a["type"] == "connector":
        return "Connector"
    return "beta" if a["type"] in ("beta", "alpha") else ("~" if a["type"] == "guess" else "yes")


def write_outputs(root, packs, builds, projects, avail, targets):
    tkeys = [f"{l} {m}" for l, m in targets]
    today = date.today().isoformat()
    for b in builds:
        p = b["pack"]
        lines = [f"# {p.get('title', p['slug'])} {b['stem']}", "",
                 f"- Minecraft {b['mc']} · loaders {', '.join(f'{k} {v}' for k, v in b['loaders'].items())}"
                 f" · published {b['date']} {b['vtype']}",
                 f"- Fetched because: {', '.join(b['why'])}",
                 f"- {len(b['entries'])} files from Modrinth/CF; {len(b['overrides'])} override files"
                 f" ({b['extracted']} non-jar files extracted to `{b['stem']}/`)", "",
                 "| Mod | Type | Categories | Client/Server | " + " | ".join(tkeys) + " | Source |",
                 "|---|---|---|---|" + "---|" * len(tkeys) + "---|"]
        rows = []
        for e in b["entries"]:
            pr = projects.get(e.get("pid"), {})
            name = f"[{pr['title']}](https://modrinth.com/project/{pr['slug']})" if pr else cell(e["file"])
            marks = [avail_mark(avail.get(e.get("pid"), {}).get(k), pr.get("type")) if pr else "?" for k in tkeys]
            rows.append((pr.get("type", "?"), (pr.get("title") or e["file"]).lower(),
                         f"| {name} | {pr.get('type', '?')} | {cell(', '.join(pr.get('categories', [])))} | "
                         f"{pr.get('client', '?')}/{pr.get('server', '?')} | " + " | ".join(marks) + f" | {e['origin']} |"))
        lines += [r[2] for r in sorted(rows)]
        unk = [o for o in b["overrides"] if o.get("sha1") and not o.get("identified")]
        if unk:
            lines += ["", "## Bundled files not found on Modrinth (likely CurseForge-only or custom)", ""]
            lines += [f"- `{o['path']}` ({o['size'] // 1024} KB)" for o in unk]
        tops = {}
        for o in b["overrides"]:
            seg = o["path"].split("/")[0]
            tops[seg] = tops.get(seg, 0) + 1
        if tops:
            lines += ["", "## Override folders (configs etc.)", ""]
            lines += [f"- `{k}` — {v} files" for k, v in sorted(tops.items())]
        (root / p["slug"] / f"{b['stem']}.md").write_text("\n".join(lines) + "\n", encoding="utf-8")

    # cross-pack overview: count distinct packs per project
    usage = {}
    for b in builds:
        for e in b["entries"]:
            if e.get("pid"):
                usage.setdefault(e["pid"], {}).setdefault(b["pack"]["slug"], set()).add(b["stem"])
    short = {p["slug"]: (p["slug"][:14] + ("★" if p["favored"] else "")) for p in packs}
    lines = [f"# Reference packs overview ({today})", "",
             "Every project used by the reference packs, sorted by how many packs use it.",
             f"Availability columns = a build exists for that loader + Minecraft version (checked {today} via Modrinth). "
             "`NO` = no build: needs an alternative or a port. `beta` = the newest build for that target is a beta/alpha "
             "(an older stable one may exist). `Connector` = the NeoForge build needs Fabric API / Sinytra Connector, i.e. it's a "
             "Fabric mod in disguise. `n/a` = not a mod (resource pack, shader, datapack).", "",
             "Packs: " + ", ".join(f"{short[p['slug']]} = {p.get('title', p['slug'])}" for p in packs), "",
             "## Builds analysed", ""]
    for b in builds:
        lines.append(f"- {b['pack']['slug']} `{b['stem']}` — MC {b['mc']}, {', '.join(b['loaders'])}, "
                     f"{len(b['entries'])} files ({', '.join(b['why'])})")
    for ptype in ("mod", "resourcepack", "shader", "datapack"):
        items = [pid for pid in usage if projects.get(pid, {}).get("type") == ptype]
        if not items:
            continue
        items.sort(key=lambda pid: (-len(usage[pid]), projects[pid]["title"].lower()))
        lines += ["", f"## {ptype}s ({len(items)})", "",
                  "| # | Project | Used by | Categories | Client/Server | " + " | ".join(tkeys) + " | Updated |",
                  "|---|---|---|---|---|" + "---|" * len(tkeys) + "---|"]
        for pid in items:
            pr = projects[pid]
            marks = [avail_mark(avail[pid].get(k), ptype) for k in tkeys]
            lines.append(f"| {len(usage[pid])} | [{cell(pr['title'])}](https://modrinth.com/project/{pr['slug']}) | "
                         f"{', '.join(short[s] for s in usage[pid])} | {cell(', '.join(pr['categories']))} | "
                         f"{pr['client']}/{pr['server']} | " + " | ".join(marks) + f" | {pr['updated']} |")
    (root / "overview.md").write_text("\n".join(lines) + "\n", encoding="utf-8")

    cat = dict(generated=today, targets=tkeys, projects=projects,
               avail=avail, usage={k: {s: sorted(v) for s, v in d.items()} for k, d in usage.items()},
               builds=[{k: v for k, v in b.items() if k != "pack"} | {"pack": b["pack"]["slug"]} for b in builds])
    (root / "catalog.json").write_text(json.dumps(cat, indent=1), encoding="utf-8")
    print(f"wrote overview.md ({len(usage)} projects across {len(builds)} builds) and catalog.json")


if __name__ == "__main__":
    sys.exit(main())
