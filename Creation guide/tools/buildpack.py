#!/usr/bin/env python3
"""Build an importable modpack (.mrpack) from a pack.toml.

  python -I buildpack.py "<pack folder>"            build (reuses pack.lock.json so versions stay put)
  python -I buildpack.py "<pack folder>" --update   re-resolve everything to the newest builds
  python -I buildpack.py "<pack folder>" --check    resolve and report only; write nothing

What it does:
  1. Reads <pack>/pack.toml and, if it says `starter = "1.21.1"`, Creation guide/starter/1.21.1/starter.toml.
  2. Finds the newest release (falls back to beta) of every mod / resource pack / shader for the pack's
     Minecraft version + loader on Modrinth, and adds every required library automatically.
  3. Checks: missing builds, Modrinth "incompatible" flags, two mods doing the same job.
  4. Writes <pack>/pack.lock.json, <pack>/mods.md (the ledger) and <pack>/exports/<name>-<version>.mrpack
     with overrides merged from starter/<mc>/overrides[-<loader>] and <pack>/overrides[-<loader>],
     plus a generated options.txt (resource packs switched on) and config/iris.properties.

The .mrpack imports into SKlauncher (Import modpack), Prism, Modrinth App, ATLauncher.
"""
import argparse, io, json, re, sys, time, tomllib, zipfile
import urllib.error, urllib.parse, urllib.request
import xml.etree.ElementTree as ET
from datetime import date
from pathlib import Path

API = "https://api.modrinth.com/v2"
UA = "modpack-planner/0.1 (personal use)"
STARTER_ROOT = Path(__file__).resolve().parent.parent / "starter"
ASSET_PACKS = Path(__file__).resolve().parent.parent / "assets" / "resourcepacks"
META = {"name", "version", "summary", "minecraft", "loader", "loader_version", "starter", "exclude", "pins",
        "options_txt", "iris", "allow_blocked", "ignore_deps", "fabric_via_connector"}
# resource pack format per Minecraft version; local packs get their pack.mcmeta retargeted so the game keeps them on
PACK_FORMAT = {"1.20": 15, "1.20.1": 15, "1.20.2": 18, "1.20.3": 22, "1.20.4": 22, "1.20.5": 32, "1.20.6": 32,
               "1.21": 34, "1.21.1": 34, "1.21.2": 42, "1.21.3": 42, "1.21.4": 46, "1.21.5": 55}
# Refused unless listed in a pack's `allow_blocked`. Reason is shown in the error.
BLOCKLIST = {
    **{s: "backports an unreleased feature (throwing discs) with guessed stats" for s in
       ("throwing-disc-backport", "rightsthrowingdiscs", "throwing-disks", "throwing_discs_backport",
        "voids-throwing-discs")},
    "backport-copper-age": "copper armor has no durability up to 0.1.4 (not vanilla-accurate); "
                           "use vanillabackport's Copper Age instead",
}
# mods that backport new enchantments: an enchanted-book retexture pack made for the old version won't cover them
ADDS_ENCHANTMENTS = {"vanillabackport": "Lunge (spears)"}
LOADERS = {"fabric", "neoforge", "forge", "quilt"}
LOADER_KEY = {"fabric": "fabric-loader", "neoforge": "neoforge", "forge": "forge", "quilt": "quilt-loader"}
BUILTIN_PACK = {"fabric": "fabric", "quilt": "fabric", "neoforge": "mod_resources", "forge": "mod_resources"}
FOLDER = {"mod": "mods", "resourcepack": "resourcepacks", "shader": "shaderpacks"}
# [datapacks] entries: Modrinth's datapack file, installed where a global-datapack mod loads it into every world
# (Moonlight Lib, which Supplementaries already brings, reads this folder). Their datapack dependencies follow.
DATAPACK_FOLDER = "moonlight-global-datapacks"
DATAPACK_GROUPS = {"datapacks"}
SKIP_OVERRIDE = re.compile(r"(\.bak|\.part|Thumbs\.db|desktop\.ini)$", re.I)
# Files that are never the runnable mod, even when an author marks one "primary" on Modrinth
# (Forgematica 0.4.3's primary file is its -sources.jar: .java files, no classes -> mixin crash).
NOT_RUNTIME = re.compile(r"-(sources|javadoc|dev|dev-shadow|api-sources)\.jar$", re.I)
# "One mod per job": warn when a pack has more than one of these.
ONE_PER_JOB = [
    ("renderer", {"sodium", "embeddium", "rubidium", "optifine", "optifabric"}),
    ("shader loader", {"iris", "oculus"}),
    ("dynamic lights", {"lambdynamiclights", "sodium-dynamic-lights", "ryoamiclights", "dynamiclights-reforged"}),
    ("recipe viewer", {"emi", "jei", "rei"}),
    ("zoom", {"zoomify", "zume", "ok-zoomer", "logical-zoom", "wi-zoom"}),
    ("minimap", {"xaeros-minimap", "journeymap", "voxelmap-updated", "ftb-chunks"}),
    ("block entity rendering", {"better-block-entities", "enhanced-block-entities"}),
    ("look-at info", {"jade", "wthit", "the-one-probe"}),
    ("inventory sorting", {"inventory-profiles-next", "inventory-sorter", "mouse-wheelie"}),
    ("LOD renderer", {"distanthorizons", "voxy"}),
    ("Flywheel shader bridge (conflicting mixins)", {"iris-flw-compat", "colorwheel"}),
    ("default options", {"default-options", "yosbr", "yosbs", "options-enforcer", "keybind-overrides", "dovetail"}),
    ("borderless fullscreen", {"cubes-without-borders", "borderless-mining", "borderless-fullscreen",
                               "fullscreen-tweaks", "borderless-window", "borderless-windowed", "concentration"}),
    ("vanilla backports", {"vanillabackport", "copper-tools-armor-backport", "copper-backport", "backport-copper-age"}),
]


# ------------------------------------------------------------------ http
def http(url, data=None, tries=4):
    headers = {"User-Agent": UA}
    body = None
    if data is not None:
        body = json.dumps(data).encode()
        headers["Content-Type"] = "application/json"
    for i in range(tries):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, data=body, headers=headers), timeout=120) as r:
                return r.read()
        except urllib.error.HTTPError as e:
            if e.code == 404:
                return None
            if e.code == 429 and i < tries - 1:
                time.sleep(int(e.headers.get("X-Ratelimit-Reset", "10")) + 1)
                continue
            raise
        except urllib.error.URLError:
            if i < tries - 1:
                time.sleep(3)
                continue
            raise


def api(path, **params):
    url = API + path
    if params:
        url += "?" + urllib.parse.urlencode({k: json.dumps(v) if isinstance(v, (list, dict)) else v
                                            for k, v in params.items()})
    raw = http(url)
    return json.loads(raw) if raw is not None else None


# ------------------------------------------------------------------ pack definition
def add_sections(doc, loader, out, source):
    for group, table in doc.items():
        if group in META:
            continue
        if not isinstance(table, dict):
            raise SystemExit(f"[{source}] '{group}' should be a [section] of slug = \"why\" lines")
        for key, val in table.items():
            if isinstance(val, str):
                out[key] = dict(why=val, group=group, source=source, datapack=group in DATAPACK_GROUPS)
            elif isinstance(val, dict) and key in LOADERS:
                if key == loader:
                    for slug, why in val.items():
                        out[slug] = dict(why=why, group=group, source=source)
            else:
                raise SystemExit(f"[{source}] {group}.{key}: expected a string (why) or a [{group}.<loader>] table")


def merge_ignore_deps(starter, pack, loader):
    """`ignore_deps`: Modrinth dependencies the builder must not follow, as {mod slug: [dep slugs]}.
    For multi-loader files whose shared listing names a dependency of the other loader (LambDynamicLights'
    one file is tagged Fabric + NeoForge and lists Fabric API, which only its Fabric side needs).
    A [ignore_deps.<loader>] table applies to that loader only."""
    out = {}
    for doc in (starter, pack):
        for key, val in doc.items():
            if isinstance(val, dict):
                if key == loader:
                    for slug, deps in val.items():
                        out.setdefault(slug, set()).update(deps)
            else:
                out.setdefault(key, set()).update(val)
    return out


def load_definition(pack_dir):
    pack = tomllib.loads((pack_dir / "pack.toml").read_text(encoding="utf-8"))
    for k in ("name", "version", "minecraft", "loader"):
        if k not in pack:
            raise SystemExit(f"pack.toml is missing `{k}`")
    loader = pack["loader"]
    if loader not in LOADERS:
        raise SystemExit(f"loader must be one of {sorted(LOADERS)}")
    wanted, overrides, options, iris = {}, [], {}, {}
    s = {}
    if pack.get("starter"):
        sdir = STARTER_ROOT / str(pack["starter"])
        if not (sdir / "starter.toml").exists():
            raise SystemExit(f"starter '{pack['starter']}' not found at {sdir}")
        s = tomllib.loads((sdir / "starter.toml").read_text(encoding="utf-8"))
        add_sections(s, loader, wanted, "starter")
        pack["pins"] = {**s.get("pins", {}), **pack.get("pins", {})}
        options.update(s.get("options_txt", {}))
        iris.update(s.get("iris", {}))
        overrides += [sdir / "overrides", sdir / f"overrides-{loader}"]
    pack["ignore_deps"] = merge_ignore_deps(s.get("ignore_deps", {}), pack.get("ignore_deps", {}), loader)
    for slug in pack.get("exclude", []):
        if wanted.pop(slug, None) is None:
            print(f"  note: exclude '{slug}' isn't in the starter")
    add_sections(pack, loader, wanted, "pack")
    options.update(pack.get("options_txt", {}))
    iris.update(pack.get("iris", {}))
    overrides += [pack_dir / "overrides", pack_dir / f"overrides-{loader}"]
    return pack, wanted, overrides, options, iris


# ------------------------------------------------------------------ resolution
class Resolver:
    def __init__(self, mc, loader, lock, update, pins, ignore_deps=None, fabric_via_connector=()):
        self.mc, self.loader, self.update, self.pins = mc, loader, update, pins
        self.ignore_deps = ignore_deps or {}
        self.fabric_via_connector = set(fabric_via_connector)
        if self.fabric_via_connector and loader != "neoforge":
            raise SystemExit("fabric_via_connector requires a NeoForge pack")
        same = lock and lock.get("minecraft") == mc and lock.get("loader") == loader
        self.locked = lock.get("entries", {}) if (same and not update) else {}
        self.projects = {}
        self.chosen = {}
        self.soft_pins = {}  # project id -> version id a dependent asked for (used if it exists for our target)
        self.datapacks = set()  # project ids resolved as datapacks ([datapacks] entries and their dependencies)
        self.errors, self.warnings = [], []

    def prefetch(self, refs):
        refs = [r for r in refs if r not in self.projects]
        for i in range(0, len(refs), 80):
            for p in api("/projects", ids=refs[i:i + 80]) or []:
                self._remember(p)

    def _remember(self, p):
        info = dict(id=p["id"], slug=p["slug"], title=p["title"], type=p["project_type"],
                    client=p.get("client_side"), server=p.get("server_side"), categories=p.get("categories", []),
                    loaders=p.get("loaders", []), game_versions=p.get("game_versions", []))
        self.projects[p["id"]] = self.projects[p["slug"]] = info
        return info

    def project(self, ref):
        if ref not in self.projects:
            p = api(f"/project/{ref}")
            if p is None:
                return None
            self._remember(p)
        return self.projects[ref]

    def pick(self, proj):
        as_datapack = proj["id"] in self.datapacks
        via_connector = proj["type"] == "mod" and proj["slug"] in self.fabric_via_connector and not as_datapack
        mod_loader = "fabric" if via_connector else self.loader
        ltype = ["datapack"] if as_datapack else \
            {"mod": [mod_loader], "resourcepack": ["minecraft"], "shader": ["iris"]}.get(proj["type"])
        if ltype is None:
            self.errors.append(f"{proj['title']}: project type '{proj['type']}' isn't supported by the builder")
            return None
        pin = self.pins.get(proj["slug"])
        lk = self.locked.get(proj["id"])
        if (lk and lk.get("via_connector", False) == via_connector and lk.get("datapack", False) == as_datapack
                and (not pin or pin in (lk["version_number"], lk["version_id"]))
                and not NOT_RUNTIME.search(lk["file"])):
            return {k: lk[k] for k in ("version_id", "version_number", "version_type", "date", "file", "url",
                                       "sha1", "sha512", "size", "deps")}
        vs = api(f"/project/{proj['id']}/version", loaders=ltype, game_versions=[self.mc]) or []
        if not vs:
            return None
        vs.sort(key=lambda v: v["date_published"], reverse=True)
        if pin:
            v = next((v for v in vs if pin in (v["version_number"], v["id"])), None)
            if v is None:
                self.errors.append(f"{proj['title']}: pinned version '{pin}' not found for {ltype[0]} {self.mc}")
                return None
        else:
            soft = self.soft_pins.get(proj["id"])
            v = next((x for x in vs if x["id"] == soft), None) if soft else None
            if v is None:
                rel = [x for x in vs if x["version_type"] == "release"]
                v = (rel or vs)[0]
        files = [x for x in v["files"] if not NOT_RUNTIME.search(x["filename"])] or v["files"]
        f = next((x for x in files if x["primary"]), files[0])
        listed = next((x for x in v["files"] if x["primary"]), v["files"][0])
        if f is not listed:
            self.warnings.append(f"{proj['title']}: Modrinth's primary file is {listed['filename']} "
                                 f"(not a runnable jar); using {f['filename']}")
        return dict(version_id=v["id"], version_number=v["version_number"], version_type=v["version_type"],
                    date=v["date_published"][:10], file=f["filename"], url=f["url"], sha1=f["hashes"]["sha1"],
                    sha512=f["hashes"]["sha512"], size=f["size"],
                    deps=[dict(project_id=d.get("project_id"), version_id=d.get("version_id"),
                               type=d["dependency_type"]) for d in v.get("dependencies", [])])

    def add(self, proj, why, group, source, required_by=None):
        if proj["id"] in self.chosen:
            if required_by:
                self.chosen[proj["id"]]["required_by"].append(required_by)
            return
        v = self.pick(proj)
        if v is None:
            if not any(proj["title"] in e for e in self.errors):
                hint = f"has builds for {', '.join(proj['loaders'])} on {', '.join(proj['game_versions'][-4:])}"
                who = f" (required by {required_by})" if required_by else ""
                self.errors.append(f"{proj['title']}{who}: no {self.loader} {self.mc} build; it {hint}")
            return
        if v["version_type"] != "release":
            self.warnings.append(f"{proj['title']}: newest {self.loader} {self.mc} build is {v['version_type']} "
                                 f"({v['version_number']})")
        as_datapack = proj["id"] in self.datapacks
        via_connector = proj["type"] == "mod" and proj["slug"] in self.fabric_via_connector and not as_datapack
        self.chosen[proj["id"]] = dict(proj=proj, why=why, group=group, source=source, required_by=
                                       [required_by] if required_by else [], via_connector=via_connector,
                                       datapack=as_datapack, **v)

    def resolve(self, wanted, allow_blocked=()):
        wanted = {s: w for s, w in wanted.items() if not s.startswith("file:")}  # local packs handled in main()
        self.prefetch(list(wanted))
        for slug, w in wanted.items():
            if slug in BLOCKLIST and slug not in allow_blocked:
                self.errors.append(f"'{slug}' is blocked: {BLOCKLIST[slug]} (override with allow_blocked)")
                continue
            proj = self.project(slug)
            if proj is None:
                self.errors.append(f"'{slug}' ({w['group']}): not found on Modrinth")
                continue
            if w.get("datapack"):
                self.datapacks.add(proj["id"])
            self.add(proj, w["why"], w["group"], w["source"])
        # required libraries, breadth-first
        done = set()
        while True:
            todo = [e for pid, e in self.chosen.items() if pid not in done]
            if not todo:
                break
            for e in todo:
                done.add(e["proj"]["id"])
                for d in e["deps"]:
                    if d["type"] != "required":
                        continue
                    pid = d["project_id"]
                    if not pid and d["version_id"]:
                        pid = (api(f"/version/{d['version_id']}") or {}).get("project_id")
                    dep = self.project(pid) if pid else None
                    if dep is None:
                        continue
                    if dep["slug"] in self.ignore_deps.get(e["proj"]["slug"], ()):
                        print(f"  note: not adding {dep['title']} for {e['proj']['title']} (ignore_deps)")
                        continue
                    if dep["slug"] in BLOCKLIST and dep["slug"] not in allow_blocked:
                        self.errors.append(f"{e['proj']['title']} requires blocked '{dep['slug']}': "
                                           f"{BLOCKLIST[dep['slug']]}")
                        continue
                    if d["version_id"]:
                        self.soft_pins.setdefault(dep["id"], d["version_id"])
                    if e.get("datapack"):
                        self.datapacks.add(dep["id"])  # a datapack's dependency is the other datapack, not its mod build
                    self.add(dep, "Library", "datapacks (auto)" if e.get("datapack") else "libraries (auto)", "auto",
                             required_by=e["proj"]["title"])
        # incompatibilities
        for e in self.chosen.values():
            for d in e["deps"]:
                if d["type"] == "incompatible" and d["project_id"] in self.chosen:
                    other = self.chosen[d["project_id"]]["proj"]["title"]
                    self.errors.append(f"{e['proj']['title']} is marked incompatible with {other}")
        # Fabric mods running on NeoForge through Sinytra Connector: allowed, but always flagged
        conn = self.chosen.get("u58R1TMW")
        bridged = sorted(e["proj"]["title"] for e in self.chosen.values() if e["via_connector"])
        if bridged and not conn:
            self.errors.append(f"{', '.join(bridged)}: fabric_via_connector requires Sinytra Connector in the pack")
        if conn and self.loader in ("neoforge", "forge"):
            dependents = set(conn["required_by"]) | set(bridged)
            self.warnings.append("Sinytra Connector is in (Fabric mods on NeoForge), pulled in by "
                                 + ", ".join(sorted(dependents) or ["the pack"])
                                 + ". These are the first suspects if anything breaks")
        # known cross-mod problems (see known-issues.md)
        names = {e["proj"]["slug"]: e for e in self.chosen.values()}
        if "create" in names and "iris" in names and not ({"iris-flw-compat", "colorwheel"} & set(names)):
            self.warnings.append("Create + Iris: add iris-flw-compat OR colorwheel (never both) or moving contraptions "
                                 "render wrong with shaders; test a moving contraption with shaders on")
        if "distanthorizons" in names:
            bad = sorted(set(names) & {"oculus", "embeddium"})
            if bad:
                self.errors.append(f"Distant Horizons conflicts with {', '.join(bad)}")
            wg = sorted(e["proj"]["title"] for s, e in names.items() if s != "distanthorizons"
                        and e["source"] != "starter" and "worldgen" in e["proj"].get("categories", []))
            if wg:
                self.warnings.append("Distant Horizons + worldgen mods (" + ", ".join(wg) + "): check DH's Mod Support "
                                     "wiki / search '<mod> distant horizons' for conflicts or bridge addons")
        # one mod per job
        slugs = {e["proj"]["slug"] for e in self.chosen.values()}
        for job, group in ONE_PER_JOB:
            hit = sorted(slugs & group)
            if len(hit) > 1:
                self.warnings.append(f"two mods for one job ({job}): {', '.join(hit)}")


def latest_loader(loader, mc):
    if loader == "neoforge":
        m = re.fullmatch(r"1\.(\d+)(?:\.(\d+))?", mc)
        if not m:
            raise SystemExit("set loader_version in pack.toml (can't derive NeoForge version for this MC version)")
        prefix = f"{m[1]}.{m[2] or 0}."
        root = ET.fromstring(http("https://maven.neoforged.net/releases/net/neoforged/neoforge/maven-metadata.xml"))
        vs = [v.text for v in root.iter("version") if v.text.startswith(prefix) and not re.search("beta|alpha", v.text)]
        return max(vs, key=lambda s: [int(x) for x in re.findall(r"\d+", s)])
    if loader == "fabric":
        return next(x["version"] for x in json.loads(http("https://meta.fabricmc.net/v2/versions/loader"))
                    if x.get("stable"))
    raise SystemExit(f"set loader_version in pack.toml for {loader}")


# ------------------------------------------------------------------ outputs
def env_of(e):
    p = e["proj"]
    if e.get("datapack"):
        return {"client": "required", "server": "required"}  # singleplayer runs the world on the client
    if p["type"] != "mod":
        return {"client": "required", "server": "unsupported"}
    return {"client": "unsupported" if p["client"] == "unsupported" else "required",
            "server": "unsupported" if p["server"] == "unsupported" else "required"}


def merge_overrides(dirs):
    files = {}
    for d in dirs:
        if d.is_dir():
            for f in d.rglob("*"):
                if f.is_file() and not SKIP_OVERRIDE.search(f.name):
                    files[f.relative_to(d).as_posix()] = f
    return files


def fmt_opt(v):
    return "true" if v is True else "false" if v is False else str(v)


def build_options(existing, options, rpacks, loader, has_continuity):
    lines, keys = [], {}
    if existing:
        for line in existing.read_text(encoding="utf-8").splitlines():
            if ":" in line:
                k = line.split(":", 1)[0]
                keys[k] = len(lines)
            lines.append(line)
    packs = ["vanilla", BUILTIN_PACK[loader]]
    if has_continuity:
        packs += ["continuity:default", "continuity:glass_pane_culling_fix"]
    packs += [f"file/{f}" for f in reversed(rpacks)]  # options.txt lists lowest priority first
    updates = {k: fmt_opt(v) for k, v in options.items()}
    if rpacks or has_continuity:
        updates["resourcePacks"] = json.dumps(packs, separators=(",", ":"), ensure_ascii=False)
    for k, v in updates.items():
        if k in keys:
            lines[keys[k]] = f"{k}:{v}"
        else:
            lines.append(f"{k}:{v}")
    return "\n".join(lines) + "\n"


def build_iris(existing, iris, shader_file):
    props = {}
    if existing:
        for line in existing.read_text(encoding="utf-8").splitlines():
            if "=" in line and not line.startswith("#"):
                k, v = line.split("=", 1)
                props[k] = v
    props.update({k: fmt_opt(v) for k, v in iris.items()})
    if shader_file:
        props["shaderPack"] = shader_file
    return "\n".join(f"{k}={v}" for k, v in props.items()) + "\n"


def retarget_pack(data, fmt):
    """Rewrite a resource pack zip's pack_format so the target Minecraft version accepts it."""
    if not fmt:
        return data
    src = zipfile.ZipFile(io.BytesIO(data))
    try:
        meta = json.loads(src.read("pack.mcmeta").decode("utf-8-sig"))
    except KeyError:
        return data
    if meta.get("pack", {}).get("pack_format") == fmt:
        return data
    meta["pack"]["pack_format"] = fmt
    meta["pack"].pop("supported_formats", None)
    out = io.BytesIO()
    with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as z:
        for info in src.infolist():
            z.writestr(info, json.dumps(meta, indent=2) if info.filename == "pack.mcmeta" else src.read(info))
    return out.getvalue()


def write_ledger(path, pack, loader_version, res, local=()):
    order = ["core", "supporting", "content", "performance", "visuals", "qol", "resourcepacks", "shaders"]
    groups = sorted({e["group"] for e in res.chosen.values()},
                    key=lambda g: (g == "libraries (auto)", order.index(g) if g in order else 50, g))
    L = [f"# {pack['name']} {pack['version']}: mod ledger", "",
         f"Minecraft {pack['minecraft']} · {pack['loader']} {loader_version} · built {date.today().isoformat()} · "
         f"{len(res.chosen)} files. Generated by tools/buildpack.py from pack.toml; edit pack.toml, not this file.", ""]
    if res.warnings:
        L += ["## Warnings", ""] + [f"- {w}" for w in res.warnings] + [""]
    for g in groups:
        es = sorted((e for e in res.chosen.values() if e["group"] == g), key=lambda e: e["proj"]["title"].lower())
        L += [f"## {g} ({len(es)})", "", "| Mod | Why | Version | Client/Server | Notes |", "|---|---|---|---|---|"]
        for e in es:
            p = e["proj"]
            notes = []
            if e["version_type"] != "release":
                notes.append(f"⚠ {e['version_type']}")
            if e["required_by"]:
                notes.append("required by " + ", ".join(sorted(set(e["required_by"]))))
            if e["source"] == "starter":
                notes.append("starter")
            if e["via_connector"]:
                notes.append("Fabric via Sinytra Connector")
            why = e["why"].replace("|", "\\|")
            L.append(f"| [{p['title']}](https://modrinth.com/project/{p['slug']}) | {why} | {e['version_number']} | "
                     f"{p['client']}/{p['server']} | {'; '.join(notes)} |")
        L.append("")
    if local:
        L += [f"## local resource packs ({len(local)})", "", "| File | Why | Source |", "|---|---|---|"]
        L += [f"| {name} | {why} | `{src}` |" for name, why, src in local]
        L.append("")
    path.write_text("\n".join(L), encoding="utf-8")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("pack_dir")
    ap.add_argument("--update", action="store_true")
    ap.add_argument("--check", action="store_true")
    a = ap.parse_args()
    pack_dir = Path(a.pack_dir).resolve()
    pack, wanted, override_dirs, options, iris = load_definition(pack_dir)
    mc, loader = pack["minecraft"], pack["loader"]
    lock_path = pack_dir / "pack.lock.json"
    lock = json.loads(lock_path.read_text(encoding="utf-8")) if lock_path.exists() else {}

    print(f"{pack['name']} {pack['version']}: {loader} {mc}, {len(wanted)} requested")
    res = Resolver(mc, loader, lock, a.update, pack.get("pins", {}), pack.get("ignore_deps", {}),
                   pack.get("fabric_via_connector", ()))
    res.resolve(wanted, pack.get("allow_blocked", []))

    # local resource packs ("file:<name>" keys): look in the overrides folders, then Creation guide/assets
    search = [d / "resourcepacks" for d in override_dirs] + [ASSET_PACKS]
    local = []
    for key, w in wanted.items():
        if key.startswith("file:"):
            name = key[5:]
            src = next((d / name for d in search if (d / name).is_file()), None)
            if src is None:
                res.errors.append(f"local resource pack '{name}' not found (put it in {ASSET_PACKS})")
            else:
                local.append((name, w["why"], src))
    # backported enchantments vs enchanted-book retexture packs made for the old version
    rp_names = [n for n, _, _ in local] + [e["proj"]["title"] for e in res.chosen.values()
                                           if e["proj"]["type"] == "resourcepack"]
    for slug, ench in ADDS_ENCHANTMENTS.items():
        books = [n for n in rp_names if re.search(r"enchant", n, re.I)]
        if books and any(e["proj"]["slug"] == slug for e in res.chosen.values()):
            res.warnings.append(f"{slug} adds {ench}: check {', '.join(books)} has a texture for it, "
                                f"or that book will look vanilla next to the retextured ones")
    lv = pack.get("loader_version", "latest")
    if lv == "latest":
        lv = lock.get("loader_version") if (lock.get("loader") == loader and lock.get("minecraft") == mc
                                            and not a.update and lock.get("loader_version")) else latest_loader(loader, mc)

    n_auto = sum(1 for e in res.chosen.values() if e["source"] == "auto")
    print(f"resolved {len(res.chosen)} files ({n_auto} libraries added automatically), {loader} {lv}")
    for w in res.warnings:
        print("  WARN ", w)
    for err in res.errors:
        print("  ERROR", err)
    if a.check:
        return 1 if res.errors else 0
    if res.errors:
        print("not writing anything until the errors are fixed")
        return 1

    lock_path.write_text(json.dumps(dict(
        minecraft=mc, loader=loader, loader_version=lv, generated=date.today().isoformat(),
        entries={pid: dict(slug=e["proj"]["slug"], title=e["proj"]["title"], type=e["proj"]["type"],
                           group=e["group"], **({"via_connector": True} if e["via_connector"] else {}),
                           **({"datapack": True} if e.get("datapack") else {}),
                           **{k: e[k] for k in ("version_id", "version_number", "version_type",
                                                                  "date", "file", "url", "sha1", "sha512", "size",
                                                                  "deps")})
                 for pid, e in sorted(res.chosen.items(), key=lambda kv: kv[1]["proj"]["slug"])}),
        indent=1), encoding="utf-8")
    write_ledger(pack_dir / "mods.md", pack, lv, res, local)

    entries = list(res.chosen.values())
    local_names = {n for n, _, _ in local}
    rpacks = []  # in the order listed (highest priority first)
    for key in wanted:
        if key.startswith("file:"):
            if key[5:] in local_names:
                rpacks.append(key[5:])
        elif key in res.projects and res.projects[key]["type"] == "resourcepack" and res.projects[key]["id"] in res.chosen:
            rpacks.append(res.chosen[res.projects[key]["id"]]["file"])
    shaders = [e["file"] for e in entries if e["proj"]["type"] == "shader"]
    slugs = {e["proj"]["slug"] for e in entries}
    files = {rel: src for rel, src in merge_overrides(override_dirs).items()
             if rel not in {f"resourcepacks/{n}" for n in local_names}}

    if any(e.get("datapack") for e in entries) and "moonlight" not in slugs:
        print(f"  ERROR [datapacks] need Moonlight Lib, which loads {DATAPACK_FOLDER}/ into every world")
        return 1
    index = dict(formatVersion=1, game="minecraft", versionId=str(pack["version"]), name=pack["name"],
                 summary=pack.get("summary", ""),
                 files=[dict(path=f"{DATAPACK_FOLDER if e.get('datapack') else FOLDER[e['proj']['type']]}/{e['file']}",
                             hashes=dict(sha1=e["sha1"], sha512=e["sha512"]), env=env_of(e),
                             downloads=[e["url"]], fileSize=e["size"])
                        for e in sorted(entries, key=lambda e: (e["proj"]["type"], e["file"].lower()))],
                 dependencies={"minecraft": mc, LOADER_KEY[loader]: lv})
    for f in index["files"]:
        if not f["downloads"][0].startswith("https://cdn.modrinth.com/"):
            raise SystemExit(f"unexpected download host for {f['path']}")

    out_dir = pack_dir / "exports"
    out_dir.mkdir(exist_ok=True)
    out = out_dir / f"{re.sub(r'[^A-Za-z0-9._-]+', '-', pack['name']).strip('-')}-{pack['version']}.mrpack"
    with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as z:
        z.writestr("modrinth.index.json", json.dumps(index, indent=1, ensure_ascii=False))
        for rel, src in sorted(files.items()):
            if rel in ("options.txt", "config/iris.properties"):
                continue
            z.write(src, f"overrides/{rel}")
        for name, _, src in local:
            z.writestr(f"overrides/resourcepacks/{name}", retarget_pack(src.read_bytes(), PACK_FORMAT.get(mc)))
        if "default-options" in slugs:
            # Default Options applies these only on first launch, so updates never reset the player's settings
            keys = {k: v for k, v in options.items() if k.startswith("key_")}
            rest = {k: v for k, v in options.items() if not k.startswith("key_")}
            z.writestr("overrides/config/defaultoptions/options.txt",
                       build_options(files.get("options.txt"), rest, [], loader, False))
            z.writestr("overrides/config/defaultoptions/keybindings.txt",
                       "".join(f"{k}:{fmt_opt(v)}\n" for k, v in keys.items()))
            packs = ["vanilla", BUILTIN_PACK[loader]]
            if "continuity" in slugs:
                packs += ["continuity:default", "continuity:glass_pane_culling_fix"]
            packs += [f"file/{f}" for f in reversed(rpacks)]
            z.writestr("overrides/config/defaultoptions-common.toml",
                       'defaultDifficulty = "NORMAL"\nlockDifficulty = false\n'
                       f"defaultResourcePacks = {json.dumps(packs, ensure_ascii=False)}\n")
        elif options or rpacks or "continuity" in slugs:
            z.writestr("overrides/options.txt",
                       build_options(files.get("options.txt"), options, rpacks, loader, "continuity" in slugs))
        if "iris" in slugs:
            # [iris] shader = "<slug>" picks the default pack; otherwise the first shader listed
            want_shader = iris.pop("shader", None)
            shader_file = next((e["file"] for e in entries if e["proj"]["type"] == "shader"
                                and e["proj"]["slug"] == want_shader), shaders[0] if shaders else None)
            if want_shader and not any(e["proj"]["slug"] == want_shader for e in entries):
                print(f"  WARN  [iris] shader '{want_shader}' isn't in the pack; using {shader_file}")
            z.writestr("overrides/config/iris.properties",
                       build_iris(files.get("config/iris.properties"), iris, shader_file))
    print(f"wrote {out} ({len(index['files'])} downloads, {len(files)} override files), mods.md, pack.lock.json")
    return 0


if __name__ == "__main__":
    sys.exit(main())
