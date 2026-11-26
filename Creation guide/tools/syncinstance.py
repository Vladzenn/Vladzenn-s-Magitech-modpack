"""Bring an installed SKlauncher instance up to a pack's latest build, without reimporting.

  python -I syncinstance.py "<pack folder>" "<instance folder>"            dry run: show what would change
  python -I syncinstance.py "<pack folder>" "<instance folder>" --apply    do it
  ... --overrides config/fancymenu config/drippyloadingscreen             also sync these override folders

Uses <pack>/exports/<name>-<version>.mrpack (the version in pack.toml). Modrinth files are downloaded from the
index's URLs and checked against its sha512. Jars in mods/ that the build no longer has are moved (not deleted) to
<instance>/sync-backup/<timestamp>/, as are any override files and the old modrinth.index.json it replaces.
Override files are only touched under the folders named with --overrides (and overrides/mods jars), so configs
you've tuned in-game stay as they are.
"""
import argparse, hashlib, json, re, shutil, sys, tomllib, urllib.request, zipfile
from datetime import datetime
from pathlib import Path

UA = "modpack-planner/0.1 (personal use)"
SYNCED = ("mods/", "resourcepacks/", "shaderpacks/", "moonlight-global-datapacks/")
DATAPACKS = "moonlight-global-datapacks"  # buildpack.py's [datapacks] land here (Moonlight loads them into every world)


def sha512(p):
    return hashlib.sha512(p.read_bytes()).hexdigest()


TEXT = (".txt", ".json", ".json5", ".toml", ".cfg", ".properties", ".js", ".md", ".mcmeta", ".snbt")


def same(path, data):
    """True if the file on disk matches the shipped bytes (text files: ignoring CRLF/LF and a trailing newline,
    because mods often rewrite their own config files with different line endings)."""
    disk = path.read_bytes()
    if disk == data:
        return True
    if path.suffix.lower() in TEXT:
        norm = lambda b: b.replace(b"\r\n", b"\n").rstrip(b"\n")
        return norm(disk) == norm(data)
    return False


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("pack_dir")
    ap.add_argument("instance_dir")
    ap.add_argument("--apply", action="store_true")
    ap.add_argument("--overrides", nargs="*", default=[], help="override folders to sync, e.g. config/fancymenu")
    a = ap.parse_args()
    pack_dir, inst = Path(a.pack_dir).resolve(), Path(a.instance_dir).resolve()
    pack = tomllib.loads((pack_dir / "pack.toml").read_text(encoding="utf-8"))
    mrpack = pack_dir / "exports" / f"{re.sub(r'[^A-Za-z0-9._-]+', '-', pack['name'])}-{pack['version']}.mrpack"
    if not mrpack.exists():
        sys.exit(f"{mrpack.name} not found: build the pack first")
    if not (inst / "mods").is_dir():
        sys.exit(f"{inst} has no mods/ folder: is this an instance?")
    z = zipfile.ZipFile(mrpack)
    idx = json.loads(z.read("modrinth.index.json"))
    backup = inst / "sync-backup" / datetime.now().strftime("%Y%m%d-%H%M%S")
    plan = []  # (action, relative path, detail)

    want = {}
    for f in idx["files"]:
        if f["path"].startswith(SYNCED):
            want[f["path"]] = f
    for n in z.namelist():
        if n.startswith("overrides/mods/") and n.endswith(".jar"):
            want[n[len("overrides/"):]] = n
    for rel, f in want.items():
        p = inst / rel
        if isinstance(f, str):  # override jar
            if not p.exists() or p.read_bytes() != z.read(f):
                plan.append(("copy", rel, "override jar"))
        elif not p.exists() or sha512(p) != f["hashes"]["sha512"]:
            plan.append(("download", rel, f["downloads"][0]))
    for p in sorted((inst / "mods").glob("*.jar")):
        if f"mods/{p.name}" not in want:
            plan.append(("remove", f"mods/{p.name}", "not in this build"))
    if (inst / DATAPACKS).is_dir():
        for p in sorted((inst / DATAPACKS).glob("*.zip")):
            if f"{DATAPACKS}/{p.name}" not in want:
                plan.append(("remove", f"{DATAPACKS}/{p.name}", "not in this build"))
    prefixes = [o.strip("/\\").replace("\\", "/") + "/" for o in a.overrides]
    for n in z.namelist():
        if n.startswith("overrides/") and not n.endswith("/"):
            rel = n[len("overrides/"):]
            if any(rel.startswith(px) or rel == px.rstrip("/") for px in prefixes):  # folder or single file
                p = inst / rel
                if not p.exists() or not same(p, z.read(n)):
                    plan.append(("override", rel, "changed" if p.exists() else "new"))
    old_idx = json.loads((inst / "modrinth.index.json").read_text(encoding="utf-8")) if (inst / "modrinth.index.json").exists() else {}
    print(f"{inst.name}: {old_idx.get('versionId', '?')} -> {idx['versionId']} ({mrpack.name})")
    for act, rel, det in plan:
        print(f"  {act:9} {rel}  ({det})")
    if not plan:
        print("  mods and selected overrides already match")
    if not a.apply:
        print("dry run: add --apply to make these changes")
        return

    def stash(p):
        dst = backup / p.relative_to(inst)
        dst.parent.mkdir(parents=True, exist_ok=True)
        shutil.move(str(p), dst)

    for act, rel, det in plan:
        p = inst / rel
        if act == "remove":
            stash(p)
        elif act == "download":
            req = urllib.request.Request(det, headers={"User-Agent": UA})
            if not det.startswith("https://cdn.modrinth.com/"):
                sys.exit(f"refusing unexpected download host: {det}")
            data = urllib.request.urlopen(req, timeout=120).read()
            if hashlib.sha512(data).hexdigest() != want[rel]["hashes"]["sha512"]:
                sys.exit(f"hash mismatch for {rel}; nothing more changed")
            if p.exists():
                stash(p)
            p.parent.mkdir(parents=True, exist_ok=True)
            p.write_bytes(data)
        else:  # copy / override
            if p.exists():
                stash(p)
            p.parent.mkdir(parents=True, exist_ok=True)
            p.write_bytes(z.read("overrides/" + rel))
    if (inst / "modrinth.index.json").exists():
        stash(inst / "modrinth.index.json")
    (inst / "modrinth.index.json").write_text(json.dumps(idx, indent=1), encoding="utf-8")
    print(f"applied {len(plan)} changes; replaced files are in {backup}" if plan else "index updated")


if __name__ == "__main__":
    main()
