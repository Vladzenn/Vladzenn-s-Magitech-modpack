#!/usr/bin/env python3
""""Cool mods Vlad found": catalog + downloads + jar inspection.

  python -I coolmods.py "R:\\modpack projects\\Creation guide\\cool-mods" [--targets neoforge:1.21.1,fabric:1.21.1]

Reads <dir>/coolmods.toml ([[mod]] entries: slug = Modrinth slug, or url = GitHub/CurseForge/Patreon link;
found_in = [...links], notes = "..."). For Modrinth mods it downloads the newest build per target into
<dir>/jars/<slug>/<loader>-<mc>/, for GitHub links the latest release's .jar assets into <dir>/jars/<repo>/github/.
Every jar is inspected (fabric.mod.json / META-INF/neoforge.mods.toml / mods.toml): declared dependencies with
version ranges, breaks/conflicts, mixin configs. Writes <dir>/README.md (readable catalog with images) + catalog.json.
CurseForge/Patreon files: download them yourself into <dir>/manual/; they get inspected too.
"""
import argparse, hashlib, json, re, sys, tomllib, urllib.parse, urllib.request, zipfile
from datetime import date
from pathlib import Path

UA = {"User-Agent": "modpack-planner/0.1 (personal use)"}


def get(url, raw=False):
    with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=180) as r:
        data = r.read()
    return data if raw else json.loads(data)


def fetch(url, dest, sha512=None):
    if dest.exists() and (sha512 is None or hashlib.sha512(dest.read_bytes()).hexdigest() == sha512):
        return
    dest.parent.mkdir(parents=True, exist_ok=True)
    data = get(url, raw=True)
    if sha512 and hashlib.sha512(data).hexdigest() != sha512:
        raise RuntimeError(f"hash mismatch {url}")
    dest.write_bytes(data)


def inspect_jar(path):
    """Declared metadata only (no code execution): deps, conflicts, mixins."""
    out = {"file": path.name, "loader_meta": None, "depends": {}, "conflicts": {}, "mixins": []}
    try:
        z = zipfile.ZipFile(path)
    except zipfile.BadZipFile:
        return out
    names = set(z.namelist())
    if "fabric.mod.json" in names:
        m = json.loads(z.read("fabric.mod.json").decode("utf-8", "ignore"), strict=False)
        out["loader_meta"] = "fabric"
        out["depends"] = {k: v for k, v in (m.get("depends") or {}).items()}
        out["conflicts"] = {**(m.get("breaks") or {}), **(m.get("conflicts") or {})}
        out["mixins"] = [x if isinstance(x, str) else x.get("config") for x in m.get("mixins", [])]
    for meta in ("META-INF/neoforge.mods.toml", "META-INF/mods.toml"):
        if meta in names:
            out["loader_meta"] = out["loader_meta"] or meta.split("/")[-1].split(".")[0]
            try:
                t = tomllib.loads(z.read(meta).decode("utf-8", "ignore"))
            except tomllib.TOMLDecodeError:
                continue
            for mod_id, deps in (t.get("dependencies") or {}).items():
                for d in deps if isinstance(deps, list) else []:
                    kind = str(d.get("type", "required" if d.get("mandatory", True) else "optional")).lower()
                    target = out["conflicts"] if kind in ("incompatible", "discouraged") else out["depends"]
                    if kind in ("required", "incompatible", "discouraged") or d.get("mandatory"):
                        target[d.get("modId")] = d.get("versionRange", "*")
            out["mixins"] += [m.get("config") for m in t.get("mixins", []) if isinstance(m, dict)]
    out["mixins"] = [m for m in out["mixins"] if m]
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("root")
    ap.add_argument("--targets", default="neoforge:1.21.1,fabric:1.21.1")
    a = ap.parse_args()
    root = Path(a.root)
    targets = [tuple(t.split(":")) for t in a.targets.split(",")]
    entries = tomllib.loads((root / "coolmods.toml").read_text(encoding="utf-8")).get("mod", [])
    cat = []
    for e in entries:
        item = dict(e, builds={}, jars=[])
        try:
            process(e, item, root, targets)
        except Exception as ex:  # bad slug, network error... keep going
            item["error"] = str(ex)
            item.setdefault("title", e.get("title") or e.get("slug"))
        cat.append(item)
        print(f"{item.get('title')}: {item['builds'] or ''} jars={len(item['jars'])} {item.get('error', '')}")
    write_catalog(root, cat, targets)


def process(e, item, root, targets):
    if True:
        if e.get("slug"):
            p = get(f"https://api.modrinth.com/v2/project/{e['slug']}")
            gal = sorted(p.get("gallery") or [], key=lambda g: (not g.get("featured"), g.get("ordering", 0)))
            item.update(title=p["title"], what=p["description"], icon=p.get("icon_url"),
                        image=gal[0]["url"] if gal else None, loaders=p["loaders"],
                        newest_mc=(p["game_versions"] or ["?"])[-1], updated=p["updated"][:10],
                        followers=p["followers"], downloads=p["downloads"], link=f"https://modrinth.com/mod/{p['slug']}")
            for loader, mc in targets:
                q = urllib.parse.urlencode({"loaders": json.dumps([loader]), "game_versions": json.dumps([mc])})
                vs = sorted(get(f"https://api.modrinth.com/v2/project/{p['id']}/version?{q}"),
                            key=lambda v: v["date_published"], reverse=True)
                if not vs:
                    item["builds"][f"{loader} {mc}"] = None
                    continue
                v = ([x for x in vs if x["version_type"] == "release"] or vs)[0]
                f = next((x for x in v["files"] if x["primary"]), v["files"][0])
                dest = root / "jars" / e["slug"] / f"{loader}-{mc}" / f["filename"]
                fetch(f["url"], dest, f["hashes"]["sha512"])
                item["builds"][f"{loader} {mc}"] = f"{v['version_number']}" + ("" if v["version_type"] == "release" else f" ({v['version_type']})")
                item["jars"].append(dict(inspect_jar(dest), target=f"{loader} {mc}"))
        elif e.get("url", "").startswith("https://github.com/"):
            owner_repo = "/".join(urllib.parse.urlparse(e["url"]).path.strip("/").split("/")[:2])
            item.update(title=e.get("title", owner_repo), link=e["url"], what=e.get("what", ""))
            try:
                rel = get(f"https://api.github.com/repos/{owner_repo}/releases/latest")
                for asset in rel.get("assets", []):
                    if asset["name"].endswith(".jar"):
                        dest = root / "jars" / owner_repo.replace("/", "_") / "github" / asset["name"]
                        fetch(asset["browser_download_url"], dest)
                        item["jars"].append(dict(inspect_jar(dest), target="github " + rel.get("tag_name", "")))
            except Exception as ex:  # no releases etc.
                item["error"] = f"github: {ex}"
        else:
            item.update(title=e.get("title", e.get("url", "?")), link=e.get("url"), what=e.get("what", ""))
            key = re.sub(r"[^a-z0-9]", "", (e.get("title") or "").lower())
            for jar in sorted((root / "manual").glob("*.jar")):
                if key and key[:6] in re.sub(r"[^a-z0-9]", "", jar.name.lower()):
                    item["jars"].append(dict(inspect_jar(jar), target="manual"))


def write_catalog(root, cat, targets):
    tk = [f"{l} {m}" for l, m in targets]
    L = ["# Cool mods Vlad found", "",
         f"Generated {date.today().isoformat()} by `tools/coolmods.py` from `coolmods.toml` (edit that, then re-run). "
         "Jars are in `jars/`; CurseForge/Patreon downloads go in `manual/`.", "",
         "| Mod | What it does | " + " | ".join(tk) + " | Newest MC | Updated | Followers | Found in |",
         "|---|---|" + "---|" * len(tk) + "---|---|---|---|"]
    for i in cat:
        b = [i["builds"].get(k) or ("—" if i.get("slug") else "manual") for k in tk]
        found = " ".join(f"[{n + 1}]({u})" for n, u in enumerate(i.get("found_in", [])))
        L.append(f"| [{i.get('title')}]({i.get('link')}) | {str(i.get('what', '')).replace('|', '/')[:140]} | "
                 + " | ".join(b) + f" | {i.get('newest_mc', '')} | {i.get('updated', '')} | {i.get('followers', '')} | {found} |")
    L += ["", "## Details", ""]
    for i in cat:
        L += [f"### {i.get('title')}", ""]
        if i.get("image") or i.get("icon"):
            L += [f"![{i.get('title')}]({i.get('image') or i.get('icon')})", ""]
        if i.get("notes"):
            L += [f"**Notes:** {i['notes']}", ""]
        for j in i["jars"]:
            deps = ", ".join(f"{k} {v}" for k, v in j["depends"].items() if k not in ("minecraft", "java", "fabricloader", "neoforge", "forge")) or "none"
            conf = ", ".join(f"{k} {v}" for k, v in j["conflicts"].items()) or "none"
            L.append(f"- `{j['file']}` ({j['target']}): needs {deps}; conflicts {conf}; {len(j['mixins'])} mixin configs")
        L.append("")
    (root / "README.md").write_text("\n".join(L), encoding="utf-8")
    (root / "catalog.json").write_text(json.dumps(cat, indent=1), encoding="utf-8")
    print(f"wrote README.md ({len(cat)} mods)")


if __name__ == "__main__":
    sys.exit(main())
