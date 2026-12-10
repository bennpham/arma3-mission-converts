"""Static checks on converted missions.

    py -3 scripts\\a2a3\\check.py                 # every mission in paths.OUT
    py -3 scripts\\a2a3\\check.py <mission dir> ...  # e.g. @wip\\co10_scud_confiscation.ProvingGrounds_PMC
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import a2sqm  # noqa: E402
import classdb  # noqa: E402
import paths  # noqa: E402


def walk(node, path, out):
    """Yield every Item dict with its path."""
    if not isinstance(node, dict):
        return
    if "items" in node:
        kids = a2sqm.items(node)
        if len(kids) != node["items"]:
            out["errors"].append(f"{path}: items={node['items']} but {len(kids)} children")
    for k, v in node.items():
        if isinstance(v, dict):
            if re.fullmatch(r"Item\d+", k):
                out["items"].append((f"{path}/{k}", v))
            walk(v, f"{path}/{k}", out)


def check(mdir: Path) -> list:
    errs = []
    sqm = a2sqm.load(mdir / "mission.sqm")
    out = {"errors": errs, "items": []}
    walk(sqm.get("Mission", {}), "Mission", out)
    ids = {}
    mission_items = []
    for path, it in out["items"]:
        if "/Connections/" in path or "/CrewLinks/" in path or "/value/" in path:
            continue
        if "dataType" not in it:
            continue
        mission_items.append((path, it))
        if "id" in it:
            if it["id"] in ids:
                errs.append(f"duplicate id {it['id']} at {path} and {ids[it['id']]}")
            ids[it["id"]] = path
        if it["dataType"] in ("Object", "Logic"):
            if not classdb.vehicle(it["type"]):
                errs.append(f"{path}: class {it['type']} not a CUP/A3 class")
    nxt = sqm["EditorData"]["ItemIDProvider"]["nextID"]
    if ids and nxt <= max(ids):
        errs.append(f"ItemIDProvider.nextID {nxt} <= max id {max(ids)}")
    for path, it in out["items"]:
        if "/Connections/" in path or "/CrewLinks/" in path:
            for k in ("item0", "item1"):
                if k in it and it[k] not in ids:
                    errs.append(f"{path}: link {k}={it[k]} points to no entity")
    for a in sqm.get("addons", []):
        if not a.startswith(("CUP_", "A3_") + classdb.EXTRA_ADDON_PREFIXES):
            errs.append(f"addon {a} is not CUP/A3")

    markers = {it.get("name") for _, it in mission_items if it.get("dataType") == "Marker"}
    brief = (mdir / "scripts" / "briefing.sqf").read_text(encoding="utf-8")
    for m in set(re.findall(r"<marker name=''?([^'>]+)'?'?>", brief)) | set(re.findall(r'getmarkerpos "([^"]+)"', brief)):
        if m and '"' not in m and m not in markers:
            errs.append(f"briefing references marker '{m}' that is not in mission.sqm")
    tasks = set(re.findall(r'\[\s*"(task\w*)"\s*,\s*// Task name', brief)) | set(re.findall(r'\["(\w+)", // Task name', brief))
    tasks |= set(re.findall(r'^\s*\["?(\w+)"?,\s*// Task name', brief, re.M))
    text = (mdir / "mission.sqm").read_text(encoding="utf-8")
    for extra in mdir.glob("*.sqf"):
        text += extra.read_text(encoding="utf-8")
    for t in set(re.findall(r'\[""?(\w+)""?, ""?\w+""?\] call FHQ_fnc_ttSetTaskState', text)):
        if t not in tasks:
            errs.append(f"task '{t}' set in mission but not defined in briefing")
    for f in [mdir / "description.ext", mdir / "debriefing.hpp", mdir / "functions" / "common.hpp"]:
        t = f.read_text(encoding="utf-8")
        if t.count("{") != t.count("}"):
            errs.append(f"{f.name}: unbalanced braces")
    ours = list(mdir.glob("*.sqf")) + list((mdir / "scripts").glob("*.sqf")) + list((mdir / "functions" / "pht6v").glob("*.sqf"))
    for f in ours:
        t = re.sub(r'"(?:[^"]|"")*"', '""', f.read_text(encoding="latin-1"))
        t = re.sub(r"//[^\n]*|/\*.*?\*/", "", t, flags=re.S)
        for a, b in ("{}", "[]", "()"):
            if t.count(a) != t.count(b):
                errs.append(f"{f.relative_to(mdir)}: unbalanced {a}{b}")
    return errs


def main():
    dirs = [Path(a) for a in sys.argv[1:]] or sorted(p for p in paths.OUT.iterdir() if (p / "mission.sqm").exists())
    bad = 0
    for d in dirs:
        errs = check(d)
        bad += len(errs)
        print(f"{d.name}: {'OK' if not errs else str(len(errs)) + ' problem(s)'}")
        for e in errs:
            print("   ", e)
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
