"""How far above the ground Eden stores an object's position.

The 2D editor saves ground level; Eden saves the height of the model's centre. An object
written at ground level starts half buried. The difference is read here from the .p3d headers
in the installed PBOs (vanilla Arma 3 and CUP):

* buildings and props: the bounding centre above the model's origin (file header);
* vehicles, boats, static weapons, crates: the centre above the lowest ground-contact point (the
  model's LandContact level, or Geometry if it has none). Wheeled vehicles add their suspension.

Checked against 40 classes saved by Eden: most within 2 cm, wheeled vehicles 4 cm low to 15 cm high.

The result is cached in modelheight_cache.json (gitignored; delete it to rebuild).

    py -3 scripts\\a2a3\\modelheight.py                     # rebuild the cache (a minute or two)
    py -3 scripts\\a2a3\\modelheight.py C_Offroad_01_F ...   # print heights
"""
from __future__ import annotations

import json
import math
import struct
import sys
from array import array
from functools import lru_cache
from pathlib import Path
from typing import Dict, List, Optional, Tuple

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import a3cfg  # noqa: E402
from derap import Rap  # noqa: E402

MODS = [*a3cfg.MODS,
        "583496184",   # CUP Terrains - Core (the Arma 2 props)
        "583544987",   # CUP Terrains - Maps
        "2316343124"]  # Cold War Rearmed III (the Scud)
CACHE = HERE / "modelheight_cache.json"
# Eden places wheeled vehicles on their unloaded suspension, 0.05 to 0.24 m above the contact
# points. A few cm too high only means they settle; too low and they start in the ground.
SUSPENSION = 0.2
CONTACT_SIM = {"carx", "tankx", "motorcycle", "helicopterrtd", "helicopterx", "airplane", "airplanex",
               "shipx", "staticweapon", "thingx"}
LAND_CONTACT, GEOMETRY = 2e15, 1e13  # LOD "resolutions"
# Floating heights saved by Eden, by part of the class name
KNOWN = {
    "boat_armed_01_": 3.32,
    "boat_transport_01_": 1.24,
    "rubberboat": 1.24,
    "cup_b_zodiac_": 1.18,
    "cup_c_zodiac_": 1.18,
    "cup_o_pbx_": 1.13,
    "cup_c_fishing_boat_": 6.63,
}


def _keep(path, kind, name):
    lo = name.lower()
    if not path:
        return lo in ("cfgpatches", "cfgvehicles")
    if path[0] == "cfgpatches":
        return kind != "value" or lo == "requiredaddons"
    if kind == "value":
        return len(path) == 2 and lo in ("model", "simulation")
    return len(path) == 1


def _pbos() -> List[Path]:
    pbos = sorted(p for p in a3cfg.ARMA.rglob("*.pbo") if "!workshop" not in str(p).lower())
    for mod in MODS:
        pbos += sorted((a3cfg.WORKSHOP / mod / "addons").glob("*.pbo"))
    return pbos


def _entries(path: Path) -> Tuple[str, List[Tuple[str, int, int, int]]]:
    """(prefix, [(file name, packing method, offset, size)]) of a PBO."""
    with open(path, "rb") as f:
        data, o, prefix, first, files = f.read(1 << 20), 0, "", True, []

        def text() -> str:
            nonlocal data, o
            while (e := data.find(b"\0", o)) < 0 or e + 21 > len(data):
                more = f.read(1 << 20)
                if not more:
                    break
                data += more
            s = data[o:e].decode("latin-1")
            o = e + 1
            return s

        while True:
            name = text()
            method, _orig, _res, _ts, size = struct.unpack_from("<5I", data, o)
            o += 20
            if first and not name and method == 0x56657273:  # product entry
                while key := text():
                    value = text()
                    if key.lower() == "prefix":
                        prefix = value
            elif not name:
                break
            else:
                files.append((name, method, size))
            first = False
    out, pos = [], o
    for name, method, size in files:
        out.append((name.lower().replace("/", "\\"), method, pos, size))
        pos += size
    return prefix.lower().replace("/", "\\").strip("\\"), out


def _header(data: bytes) -> Optional[Tuple[int, int]]:
    """(offset of the LOD count, number of LODs) of an ODOL .p3d (v73: vanilla, v75: CUP)."""
    start = {73: 12, 75: 20}.get(struct.unpack_from("<I", data, 4)[0]) if data[:4] == b"ODOL" else None
    if start is None:
        return None
    o = data.index(b"\0", start) + 1  # muzzle flash
    return o, struct.unpack_from("<I", data, o)[0]


def _centre(head: bytes) -> Optional[float]:
    """The bounding centre above the model's origin, from the start of a .p3d."""
    at = _header(head)
    if not at:
        return None
    y = struct.unpack_from("<f", head, at[0] + 4 + 4 * at[1] + 4 + 26 * 4)[0]
    return round(y, 3) if math.isfinite(y) and abs(y) < 100 else None


def _lod_starts(data: bytes, o: int, n: int) -> Optional[List[int]]:
    """Where each LOD starts. The list (n starts, n ends) comes after animation data of unknown
    length, so look for its pattern: every LOD but the first in the file starts where another ends."""
    size = len(data)
    for limit in (30_000, 700_000):
        for align in range(4):
            base = o + align
            words = array("I")
            words.frombytes(data[base:base + 4 * min((size - base) // 4, limit)])
            for i in range(len(words) - 2 * n):
                x, after = words[i], base + 4 * i + 9 * n
                if after <= x < size and x < words[i + n] <= size:
                    starts, ends = words[i:i + n], words[i + n:i + 2 * n]
                    first = min(starts)
                    if (all(a < b <= size for a, b in zip(starts, ends)) and first < after + 80 * n + 64
                            and len(set(starts)) == n and not set(starts) - {first} - set(ends)):
                        return list(starts)
    return None


def _contact(data: bytes) -> Optional[float]:
    """The bounding centre above the lowest ground-contact point of a whole .p3d."""
    at = _header(data)
    if not at:
        return None
    o, n = at
    res = struct.unpack_from(f"<{n}f", data, o + 4)
    starts = _lod_starts(data, o + 4 + 4 * n, n)
    for want in (LAND_CONTACT, GEOMETRY):
        for r, p in zip(res, starts or []):
            if abs(r / want - 1) > 0.01:
                continue
            count, p = struct.unpack_from("<I", data, p)[0], p + 4       # proxies
            for _ in range(count):
                p = data.index(b"\0", p) + 1 + 64
            p += 4 + 4 * struct.unpack_from("<I", data, p)[0]             # bones
            count, p = struct.unpack_from("<I", data, p)[0], p + 4
            for _ in range(count):
                p += 4 + 4 * struct.unpack_from("<I", data, p)[0]
            points, lo, hi = struct.unpack_from("<I", data, p)[0], *struct.unpack_from("<4xf8xf", data, p + 16)
            if points and -100 < lo <= hi < 100:
                return round(-lo, 3)
    return None


def build() -> dict:
    pbos, configs = _pbos(), []
    for p in pbos:
        try:
            configs += [Rap(b).tree(keep=_keep) for b in a3cfg.pbo_configs(p)]
        except Exception as e:  # noqa: BLE001 - report and continue
            print(f"  {p.name}: {e}", file=sys.stderr)
    root: dict = {"@base": "", "@body": True}
    for c in a3cfg._sort_configs(configs):
        c.pop("cfgpatches", None)
        a3cfg._merge(root, c)
    vehicles = root["cfgvehicles"]

    def value(cls: str, key: str) -> str:
        seen = set()
        while cls in vehicles and cls not in seen:
            seen.add(cls)
            if key in vehicles[cls]:
                return str(vehicles[cls][key])
            cls = (vehicles[cls].get("@base") or "").lower()
        return ""

    classes: Dict[str, list] = {}
    for cls, node in vehicles.items():
        if cls.startswith("@") or not isinstance(node, dict):
            continue
        model = value(cls, "model").lower().replace("/", "\\").lstrip("\\")
        if model:
            classes[cls] = [model if model.endswith(".p3d") else model + ".p3d", value(cls, "simulation").lower()]
    wanted, models = {m for m, _ in classes.values()}, {}
    for p in pbos:
        try:
            prefix, files = _entries(p)
        except Exception as e:  # noqa: BLE001 - encrypted or odd PBO
            print(f"  {p.name}: {e}", file=sys.stderr)
            continue
        hits = [(f"{prefix}\\{n}", pos, size) for n, method, pos, size in files
                if method == 0 and f"{prefix}\\{n}" in wanted]
        if hits:
            with open(p, "rb") as f:
                for model, pos, size in hits:
                    f.seek(pos)
                    try:
                        y = _centre(f.read(4096))
                    except (struct.error, ValueError):
                        y = None
                    models[model] = [y, str(p), pos, size]

    def is_static_weapon(cls: str) -> bool:
        seen = set()
        while cls in vehicles and cls not in seen:
            if cls == "staticweapon":
                return True
            seen.add(cls)
            cls = (vehicles[cls].get("@base") or "").lower()
        return False

    return {"classes": {c: [m, "staticweapon" if is_static_weapon(c) else sim]
                        for c, (m, sim) in sorted(classes.items())},
            "models": dict(sorted(models.items())),
            "contact": {}}  # filled as classes are asked for: finding the LODs takes a moment per model


def _save(t: dict):
    CACHE.write_text(json.dumps(t, separators=(",", ":")), encoding="utf-8")


@lru_cache(maxsize=1)
def table() -> dict:
    if not CACHE.exists():
        _save(build())
    return json.loads(CACHE.read_text(encoding="utf-8"))


def _model_contact(model: str) -> Optional[float]:
    t = table()
    if model not in t["contact"]:
        _, pbo, pos, size = t["models"][model]
        with open(pbo, "rb") as f:
            f.seek(pos)
            data = f.read(size)
        if data[:4] != b"ODOL":
            raise RuntimeError(f"{pbo} changed (mod update?): delete {CACHE.name} and run again")
        try:
            t["contact"][model] = _contact(data)
        except (struct.error, ValueError):
            t["contact"][model] = None
        _save(t)
    return t["contact"][model]


@lru_cache(maxsize=None)
def lift(cls: str) -> Optional[float]:
    """Metres to add to the ground height for this class, or None if its model can't be read."""
    model, sim = table()["classes"].get(cls.lower(), ("", ""))
    if sim.startswith(("soldier", "animal")):
        return 0.0
    for part, y in KNOWN.items():
        if part in cls.lower():
            return y
    if model not in table()["models"]:
        return None
    if sim in CONTACT_SIM:
        y = _model_contact(model)
        if y is not None:
            return round(y + (SUSPENSION if sim == "carx" else 0), 3)
    return table()["models"][model][0]


def main():
    if len(sys.argv) > 1:
        for c in sys.argv[1:]:
            print(c, lift(c), *table()["classes"].get(c.lower(), ("no such class",)))
        return
    CACHE.unlink(missing_ok=True)
    t = table()
    print(f"{len(t['classes'])} classes, {len(t['models'])} models; {CACHE}")


if __name__ == "__main__":
    main()
