"""Check every map target against the dump; print misses with close suggestions."""
import difflib, sys, glob, collections
import os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import maps, classdb, a2sqm, paths

V = classdb.vehicles()
W = classdb.weapons()
vnames = [r["classname"] for r in V.values()]
wnames = list(W.values())
bad = 0

def sugg(name, pool):
    return difflib.get_close_matches(name, pool, n=4, cutoff=0.6)

for table in ("UNITS", "VEHICLES", "NEST_GUNS"):
    for k, v in getattr(maps, table).items():
        if v is None: continue
        if v.lower() not in V:
            bad += 1
            print(f"{table}: {k} -> {v} MISSING; try {sugg(v, vnames)}")
for k, v in maps.WEAPONS.items():
    for c in ([v[0]] + list(v[1]) if isinstance(v, tuple) else [v]):
        if c and c.lower() not in W:
            bad += 1
            print(f"WEAPONS: {k} -> {c} MISSING; try {sugg(c, wnames)}")
for k, v in maps.BACKPACKS.items():
    if v.lower() not in V or (V[v.lower()].get("vehicleClass") or "") != "Backpacks":
        bad += 1
        print(f"BACKPACKS: {k} -> {v} MISSING; try {sugg(v, vnames)}")
for k, (ace, fb) in maps.ACE_ITEMS.items():
    if fb and fb.lower() not in W:
        bad += 1
        print(f"ACE_ITEMS: {k} fallback {fb} MISSING")

# every A2 weapon/magazine used in an init, script or gear pool must be mapped
import re
RE_W = re.compile(r'add(weapon|magazine)(?:cargo(?:global)?)?\s*(?:\[\s*)?""?([A-Za-z0-9_]+)""?', re.I)
RE_POOL = re.compile(r"class\s+(Weapons|Magazines)\s*\{(.*?)\n\s*\};", re.S | re.I)
gear = collections.Counter()
root = str(paths.SOURCE)
ONEOFF_DIRS = ["co09_humbug_thiefing.zargabad", "co10_scud_confiscation.provinggrounds_pmc"]
MISSION_DIRS = (glob.glob(root + r"\co@05_ace_versus_*.chernarus") + glob.glob(root + r"\co@05_ace_versus2_*.thirsk")
                + [root + "\\" + d for d in ONEOFF_DIRS])
for d in MISSION_DIRS:
    for f in glob.glob(d + r"\*.sq[mf]") + glob.glob(d + r"\scripts\*.sqf"):
        for kind, cls in RE_W.findall(open(f, encoding="latin-1").read()):
            gear[(kind.lower(), cls)] += 1
    try:
        desc = open(d + r"\description.ext", encoding="latin-1").read()
    except OSError:
        continue
    for sec, body in RE_POOL.findall(re.sub(r"//[^\n]*", "", desc)):
        for cls in re.findall(r"class\s+(\w+)\s*\{\s*count", body):
            gear[("weapon" if sec.lower() == "weapons" else "magazine", cls)] += 1
for (kind, cls), n in sorted(gear.items(), key=lambda x: x[0][1].lower()):
    lo = cls.lower()
    known = (lo in maps.MAGAZINES_CI or lo in maps.ACE_ITEMS_CI) if kind == "magazine" else \
            (lo in maps.WEAPONS_CI or lo in maps.ACE_ITEMS_CI or lo in maps.BACKPACKS_CI or lo in maps.GLASSES_CI or lo == "ir_strobe_marker")
    if not known:
        bad += 1
        print(f"UNMAPPED A2 {kind}: {cls} x{n}")
for k, v in maps.MAGAZINES.items():
    if isinstance(v, tuple) and v[0].lower() not in W:
        bad += 1
        print(f"MAGAZINES: {k} ref {v[0]} MISSING; try {sugg(v[0], wnames)}")

# every A2 entity class used must be mapped, kept verbatim (verified), or a dropped logic
seen = collections.Counter()
for f in [d + r"\mission.sqm" for d in MISSION_DIRS if os.path.exists(d + r"\mission.sqm")]:
    m = a2sqm.load(f)["Mission"]
    for g in a2sqm.items(m.get("Groups")):
        for u in a2sqm.items(g.get("Vehicles")): seen[u["vehicle"]] += 1
    for u in a2sqm.items(m.get("Vehicles")): seen[u["vehicle"]] += 1
for name in sorted(seen, key=str.lower):
    lo = name.lower()
    if lo in maps.UNITS_CI or lo in maps.VEHICLES_CI or name in maps.DROPPED_LOGICS or lo in V:
        continue
    bad += 1
    print(f"UNMAPPED A2 class: {name} x{seen[name]}")
print("problems:", bad)
for pair in list(maps.CREW_BY_FACTION.values()) + list(maps.CREW_BY_SIDE.values()):
    for c in pair:
        if c.lower() not in V:
            print("CREW missing", c); bad += 1
for c in maps.ZEUS_CLASSES + (maps.AMMO_CACHE_CLASS, "Logic"):
    if c.lower() not in V:
        print("EXTRA missing", c); bad += 1
print("problems after crew check:", bad)
