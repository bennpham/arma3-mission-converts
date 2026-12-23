"""How far above the ground Eden stores an object's position.

The 2D editor saves ground level; Eden saves the height of the model's centre. An object
written at ground level starts half buried. The difference is read here from the .p3d headers
in the installed PBOs (vanilla Arma 3 and CUP):

* buildings, props, crates, static weapons: the bounding centre above the model's origin;
* vehicles: the bounding centre above the model's lowest point, plus the suspension. Their
  origin isn't always at ground level.

Checked against objects saved by Eden: props within 1 cm, vehicles 0 to 17 cm too high.

The result is cached in modelheight_cache.json (gitignored; delete it to rebuild).

    py -3 scripts\\a2a3\\modelheight.py                     # rebuild the cache (a minute or two)
    py -3 scripts\\a2a3\\modelheight.py C_Offroad_01_F ...   # print heights
"""
from __future__ import annotations

import json
import math
import struct
import sys
from functools import lru_cache
from pathlib import Path
from typing import Dict, List, Optional, Tuple

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import a3cfg  # noqa: E402
from derap import Rap  # noqa: E402

CACHE = HERE / "modelheight_cache.json"
# Eden places vehicles on their unloaded suspension, up to 0.21 m above the lowest point. A few cm
# too high only means they settle; too low and they start in the ground.
SUSPENSION = 0.2
SUSPENSION_SIM = {"carx", "tankx", "motorcycle", "helicopterrtd", "helicopterx", "airplanex"}
# Heights the model header doesn't give, by part of the class name
KNOWN = {
    "boat_armed_01_": 3.32,      # floating, as saved by Eden
    "boat_transport_01_": 1.24,  # floating, as saved by Eden
    "rubberboat": 1.24,
    # the armed Wildcat's box reaches far below its wheels: the unarmed one's wheels instead
    "heli_light_03_f": 1.75,
    "heli_light_03_dynamicloadout_f": 1.75,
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
    for mod in a3cfg.MODS:
        pbos += sorted((a3cfg.WORKSHOP / mod / "addons").glob("*.pbo"))
    return pbos


def _entries(path: Path) -> Tuple[str, List[Tuple[str, int, int]]]:
    """(prefix, [(file name, packing method, offset)]) of a PBO."""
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
        out.append((name.lower().replace("/", "\\"), method, pos))
        pos += size
    return prefix.lower().replace("/", "\\").strip("\\"), out


def _heights(head: bytes) -> Optional[Tuple[float, float]]:
    """(centre above the model's origin, centre above its lowest visible point), from the start
    of an ODOL v73 .p3d."""
    if head[:4] != b"ODOL" or struct.unpack_from("<I", head, 4)[0] < 73:
        return None
    o = head.index(b"\0", 12) + 1                      # app id, muzzle flash
    o += 4 + 4 * struct.unpack_from("<I", head, o)[0]  # LOD resolutions
    f = struct.unpack_from("<28f", head, o + 4)
    lo, hi, y = f[20], f[23], f[26]                    # visual box min / max, bounding centre
    if not all(map(math.isfinite, (lo, hi, y))) or lo > hi or max(abs(lo), abs(y)) > 100:
        return None
    return round(y, 3), round(-lo, 3)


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
    wanted, heights = {m for m, _ in classes.values()}, {}
    for p in pbos:
        try:
            prefix, files = _entries(p)
        except Exception as e:  # noqa: BLE001 - encrypted or odd PBO
            print(f"  {p.name}: {e}", file=sys.stderr)
            continue
        hits = [(f"{prefix}\\{n}", pos) for n, method, pos in files if method == 0 and f"{prefix}\\{n}" in wanted]
        if hits:
            with open(p, "rb") as f:
                for model, pos in hits:
                    f.seek(pos)
                    try:
                        y = _heights(f.read(4096))
                    except (struct.error, ValueError):
                        y = None
                    if y is not None:
                        heights[model] = y

    def is_static_weapon(cls: str) -> bool:
        seen = set()
        while cls in vehicles and cls not in seen:
            if cls == "staticweapon":
                return True
            seen.add(cls)
            cls = (vehicles[cls].get("@base") or "").lower()
        return False

    return {c: [*(heights.get(m) or (None, None)), "staticweapon" if is_static_weapon(c) else sim]
            for c, (m, sim) in sorted(classes.items())}


@lru_cache(maxsize=1)
def table() -> dict:
    if not CACHE.exists():
        CACHE.write_text(json.dumps(build(), separators=(",", ":")), encoding="utf-8")
    return json.loads(CACHE.read_text(encoding="utf-8"))


def lift(cls: str) -> Optional[float]:
    """Metres to add to the ground height for this class, or None if its model can't be read."""
    origin, lowest, sim = table().get(cls.lower(), (None, None, ""))
    if sim.startswith("soldier"):
        return 0.0
    for part, y in KNOWN.items():
        if part in cls.lower():
            return y
    if origin is None:
        return None
    return round(max(origin, lowest) + SUSPENSION if sim in SUSPENSION_SIM else origin, 3)


def main():
    if len(sys.argv) > 1:
        for c in sys.argv[1:]:
            print(c, lift(c), table().get(c.lower()))
        return
    CACHE.unlink(missing_ok=True)
    t = table()
    print(f"{len(t)} classes, {sum(v[0] is not None for v in t.values())} with a height; {CACHE}")


if __name__ == "__main__":
    main()
