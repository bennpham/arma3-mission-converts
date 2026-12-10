"""Offline Arma 3 config database (CfgVehicles / CfgWeapons / CfgMagazines /
CfgMagazineWells / CfgGlasses) read straight from the installed PBOs: vanilla
Arma 3, CBA_A3 and CUP Weapons/Units/Vehicles. ACE is left out on purpose: the
Eden loadouts written from this data must load without ACE.

The merged, pruned tree is cached in a3cfg_cache.json (gitignored; delete it to
rebuild). Install and workshop locations come from paths.py.

    py -3 scripts\\a2a3\\a3cfg.py            # (re)build the cache and print stats
"""
from __future__ import annotations

import json
import struct
import sys
from functools import lru_cache
from pathlib import Path
from typing import Dict, List, Optional

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from derap import Rap  # noqa: E402

import paths  # noqa: E402
CACHE = paths.CFG_CACHE
ARMA = paths.ARMA
WORKSHOP = paths.WORKSHOP
MODS = ["450814997",   # CBA_A3 (magazine wells)
        "497660133",   # CUP Weapons
        "497661914",   # CUP Units
        "541888371"]   # CUP Vehicles

SECTIONS = {"cfgpatches", "cfgvehicles", "cfgweapons", "cfgmagazines", "cfgmagazinewells", "cfgglasses"}
VALUES = {"scope", "type", "magazines", "magazinewell", "muzzles", "mass", "maximumload", "containerclass",
          "uniformclass", "backpack", "weapons", "items", "linkeditems", "displayname", "count", "name",
          "magazine", "weapon", "item", "slot", "simulation", "vehicleclass", "isbackpack",
          "requiredaddons", "allowedslots"}


# --------------------------------------------------------------------------
# PBO reading
# --------------------------------------------------------------------------
def pbo_configs(path: Path) -> List[bytes]:
    """All config.bin files inside a PBO (uncompressed entries only)."""
    out = []
    with open(path, "rb") as f:
        data = f.read(4 * 1024 * 1024)
        entries = []
        o = 0
        first = True
        while True:
            if o + 1 >= len(data):
                data += f.read(4 * 1024 * 1024)
            e = data.index(b"\0", o)
            name = data[o:e].decode("latin-1")
            o = e + 1
            method, orig, _res, _ts, size = struct.unpack_from("<5I", data, o)
            o += 20
            if first and not name and method == 0x56657273:  # product entry
                while True:
                    e = data.index(b"\0", o)
                    s = data[o:e]
                    o = e + 1
                    if not s:
                        break
                first = False
                continue
            first = False
            if not name:
                break
            entries.append((name, method, orig, size))
        pos = o
        for name, method, orig, size in entries:
            if name.lower().replace("/", "\\").split("\\")[-1] == "config.bin":
                f.seek(pos)
                blob = f.read(size)
                if method == 0 and blob[:4] == b"\0raP":
                    out.append(blob)
                else:
                    print(f"  skipped packed config in {path.name}: {name}", file=sys.stderr)
            pos += size
    return out


def _keep(path, kind, name):
    lo = name.lower()
    if not path:
        return lo in SECTIONS
    sec = path[0]
    if kind == "value":
        if sec == "cfgmagazinewells":
            return True
        return lo in VALUES
    # classes
    if sec == "cfgvehicles" and len(path) == 2:
        return lo.startswith("transport")
    if sec == "cfgpatches" and len(path) >= 2:
        return False
    return True


# --------------------------------------------------------------------------
# merging
# --------------------------------------------------------------------------
def _merge(dst: dict, src: dict):
    if src.get("@body"):
        dst["@base"] = src.get("@base", "")
        dst["@body"] = True
    for k, v in src.items():
        if k.startswith("@"):
            continue
        if isinstance(v, dict) and v.get("@delete"):
            dst.pop(k, None)
        elif isinstance(v, dict) and "@append" in v:
            cur = dst.get(k)
            if isinstance(cur, list):
                dst[k] = cur + v["@append"]
            elif isinstance(cur, dict) and "@append" in cur:
                cur["@append"] = cur["@append"] + v["@append"]
            else:
                dst[k] = {"@append": list(v["@append"])}
        elif isinstance(v, dict):
            cur = dst.get(k)
            if not isinstance(cur, dict) or "@append" in cur:
                cur = {"@name": v.get("@name", k), "@base": "", "@body": False}
                dst[k] = cur
            _merge(cur, v)
        else:
            dst[k] = v


def _sort_configs(configs: List[dict]) -> List[dict]:
    """Order configs by CfgPatches requiredAddons (stable topological sort)."""
    owner: Dict[str, int] = {}
    for i, c in enumerate(configs):
        for k, p in (c.get("cfgpatches") or {}).items():
            if not k.startswith("@"):
                owner.setdefault(k, i)
    deps = []
    for c in configs:
        d = set()
        for k, p in (c.get("cfgpatches") or {}).items():
            if k.startswith("@") or not isinstance(p, dict):
                continue
            for r in p.get("requiredaddons") or []:
                if isinstance(r, str) and r.lower() in owner:
                    d.add(owner[r.lower()])
        deps.append(d)
    done, order, state = set(), [], {}

    def visit(i):
        stack = [(i, iter(sorted(deps[i])))]
        state[i] = 1
        while stack:
            n, it = stack[-1]
            nxt = next(it, None)
            if nxt is None:
                stack.pop()
                state[n] = 2
                order.append(n)
                continue
            if state.get(nxt, 0) == 0 and nxt != n:
                state[nxt] = 1
                stack.append((nxt, iter(sorted(deps[nxt]))))

    for i in range(len(configs)):
        if state.get(i, 0) == 0:
            visit(i)
    return [configs[i] for i in order]


def build() -> dict:
    pbos = sorted(p for p in ARMA.rglob("*.pbo") if "!workshop" not in str(p).lower())
    for mod in MODS:
        pbos += sorted((WORKSHOP / mod / "addons").glob("*.pbo"))
    configs = []
    for p in pbos:
        try:
            for blob in pbo_configs(p):
                configs.append(Rap(blob).tree(keep=_keep))
        except Exception as e:  # noqa: BLE001 - report and continue
            print(f"  {p}: {e}", file=sys.stderr)
    root: dict = {"@base": "", "@body": True}
    for c in _sort_configs(configs):
        c.pop("cfgpatches", None)
        _merge(root, c)
    root.pop("cfgpatches", None)
    print(f"a3cfg: {len(pbos)} PBOs, {len(configs)} configs merged", file=sys.stderr)
    return root


@lru_cache(maxsize=1)
def tree() -> dict:
    if CACHE.exists():
        return json.loads(CACHE.read_text(encoding="utf-8"))
    t = build()
    CACHE.write_text(json.dumps(t, separators=(",", ":")), encoding="utf-8")
    return t


# --------------------------------------------------------------------------
# lookups with inheritance
# --------------------------------------------------------------------------
class Ref:
    """A config class with its enclosing scope, for inheritance lookups."""

    def __init__(self, node: dict, parent: Optional["Ref"], key: str):
        self.node, self.parent, self.key = node, parent, key

    @property
    def name(self) -> str:
        return self.node.get("@name", self.key)

    def base(self) -> Optional["Ref"]:
        b = (self.node.get("@base") or "").lower()
        if not b or self.parent is None:
            return None
        scope = self.parent
        while scope is not None:
            own = scope.node.get(b)
            if isinstance(own, dict) and "@append" not in own and own is not self.node:
                return Ref(own, scope, b)
            sb = scope.base()
            while sb is not None:
                c = sb.node.get(b)
                if isinstance(c, dict) and "@append" not in c:
                    return Ref(c, sb, b)
                sb = sb.base()
            scope = scope.parent
        return None

    def chain(self):
        r, seen = self, 0
        while r is not None and seen < 64:
            yield r
            r, seen = r.base(), seen + 1

    def get(self, key: str, default=None):
        key = key.lower()
        extra: List = []
        for r in self.chain():
            v = r.node.get(key)
            if v is None or isinstance(v, dict) and "@append" not in v:
                continue
            if isinstance(v, dict):  # += array: collect, keep looking for the base value
                extra = v["@append"] + extra
                continue
            return (v + extra) if isinstance(v, list) else v
        return extra if extra else default

    def child(self, name: str) -> Optional["Ref"]:
        lo = name.lower()
        for r in self.chain():
            c = r.node.get(lo)
            if isinstance(c, dict) and "@append" not in c:
                return Ref(c, self, lo)
        return None

    def children(self) -> List["Ref"]:
        seen, out = set(), []
        for r in self.chain():
            for k, v in r.node.items():
                if k.startswith("@") or k in seen or not isinstance(v, dict) or "@append" in v:
                    continue
                seen.add(k)
                out.append(Ref(v, self, k))
        return out

    def num(self, key: str, default=0.0) -> float:
        v = self.get(key, default)
        try:
            return float(v)
        except (TypeError, ValueError):
            return default


@lru_cache(maxsize=None)
def section(name: str) -> Ref:
    t = tree()
    root = Ref(t, None, "")
    return Ref(t.get(name.lower(), {}), root, name.lower())


def cls(sec: str, name: str) -> Optional[Ref]:
    if not name:
        return None
    s = section(sec)
    c = s.node.get(name.lower())
    if isinstance(c, dict) and c.get("@body"):
        return Ref(c, s, name.lower())
    return None


def exists(sec: str, name: str) -> bool:
    return cls(sec, name) is not None


def canonical(sec: str, name: str) -> Optional[str]:
    c = cls(sec, name)
    return c.name if c else None


def find_any(name: str) -> Optional[str]:
    """Which section holds a class: CfgWeapons, CfgMagazines, CfgVehicles or CfgGlasses."""
    for sec in ("CfgWeapons", "CfgMagazines", "CfgVehicles", "CfgGlasses"):
        if exists(sec, name):
            return sec
    return None


# --------------------------------------------------------------------------
# weapons / magazines
# --------------------------------------------------------------------------
def _scoped_mag(m: str) -> bool:
    c = cls("CfgMagazines", m)
    return c is not None and c.num("scope") >= 2


def muzzle_ref(weapon: str, muzzle: str = "") -> Optional[Ref]:
    """The weapon itself (muzzle "") or its first secondary muzzle ("GL")."""
    w = cls("CfgWeapons", weapon)
    if w is None:
        return None
    if not muzzle:
        return w
    names = [m for m in (w.get("muzzles") or []) if isinstance(m, str) and m.lower() not in ("this", "safe")]
    if not names:
        return None
    return w.child(names[0])


def compatible_mags(weapon: str, muzzle: str = "") -> List[str]:
    """Same rule as PHT6V_fnc_mag: own magazines[], then the magazine wells."""
    m = muzzle_ref(weapon, muzzle)
    if m is None:
        return []
    mags = [x for x in (m.get("magazines") or []) if isinstance(x, str)]
    wells = section("CfgMagazineWells")
    for wname in m.get("magazineWell") or []:
        if not isinstance(wname, str):
            continue
        well = wells.child(wname)
        if well is None:
            continue
        for k, v in well.node.items():
            if k.startswith("@"):
                continue
            if isinstance(v, list):
                mags += [x for x in v if isinstance(x, str)]
            elif isinstance(v, dict) and "@append" in v:
                mags += [x for x in v["@append"] if isinstance(x, str)]
    out, seen = [], set()
    for x in mags:
        if x.lower() not in seen and _scoped_mag(x):
            seen.add(x.lower())
            out.append(canonical("CfgMagazines", x))
    return out


def resolve_mag(weapon: str, muzzle: str = "", hint: str = "") -> Optional[str]:
    mags = compatible_mags(weapon, muzzle)
    if not mags:
        return None
    if hint:
        match = [m for m in mags if hint.lower() in m.lower()]
        if match:
            return match[0]
    return mags[0]


def weapon_muzzles(weapon: str) -> List[str]:
    """Muzzle names: "this" first, then the secondary ones."""
    w = cls("CfgWeapons", weapon)
    if w is None:
        return []
    names = [m for m in (w.get("muzzles") or ["this"]) if isinstance(m, str) and m.lower() != "safe"]
    return names or ["this"]


def mag_count(mag: str) -> int:
    c = cls("CfgMagazines", mag)
    return int(c.num("count", 1)) if c else 1


def mag_mass(mag: str) -> float:
    c = cls("CfgMagazines", mag)
    return c.num("mass", 0) if c else 0


def item_mass(item: str) -> float:
    c = cls("CfgWeapons", item)
    if c is not None:
        for sub in ("ItemInfo", "WeaponSlotsInfo"):
            s = c.child(sub)
            if s is not None and s.get("mass") is not None:
                return s.num("mass", 0)
        return 0
    c = cls("CfgMagazines", item)
    if c is not None:
        return c.num("mass", 0)
    c = cls("CfgGlasses", item)
    if c is not None:
        return c.num("mass", 0)
    c = cls("CfgVehicles", item)
    return c.num("mass", 0) if c else 0


# weapon type bits (CfgWeapons type)
PRIMARY, HANDGUN, LAUNCHER, BINOCULAR = 1, 2, 4, 4096


def weapon_type(weapon: str) -> int:
    c = cls("CfgWeapons", weapon)
    return int(c.num("type", 0)) if c else 0


def item_info_type(item: str) -> int:
    c = cls("CfgWeapons", item)
    if c is None:
        return 0
    ii = c.child("ItemInfo")
    return int(ii.num("type", 0)) if ii is not None else 0


def slot_of(item: str) -> Optional[str]:
    """Eden slot for a CfgWeapons/CfgGlasses class (or None for a plain item)."""
    if exists("CfgGlasses", item) and not exists("CfgWeapons", item):
        return "goggles"
    if exists("CfgWeapons", item) and (cls("CfgWeapons", item).get("simulation") or "").lower() == "nvgoggles":
        return "hmd"
    t = weapon_type(item)
    if t == BINOCULAR:
        return "binocular"
    if t in (PRIMARY,):
        return "primaryWeapon"
    if t == HANDGUN:
        return "handgun"
    if t == LAUNCHER:
        return "secondaryWeapon"
    it = item_info_type(item)
    if it == 801:
        return "uniform"
    if it == 701:
        return "vest"
    if it == 605:
        return "headgear"
    if it == 616:
        return "hmd"
    lo = item.lower()
    sim = (cls("CfgWeapons", item).get("simulation") or "").lower() if exists("CfgWeapons", item) else ""
    if sim == "itemmap" or it == 608 and "map" in lo:
        return "map"
    if sim == "itemcompass":
        return "compass"
    if sim == "itemwatch":
        return "watch"
    if sim == "itemradio":
        return "radio"
    if sim == "itemgps" or it == 621:
        return "gps"
    if sim == "nvgoggles":
        return "hmd"
    return None


def container_load(cls_name: str) -> float:
    """maximumLoad of a uniform/vest (via its container class) or a backpack."""
    c = cls("CfgWeapons", cls_name)
    if c is not None:
        ii = c.child("ItemInfo")
        cc = ii.get("containerClass") if ii is not None else None
        v = cls("CfgVehicles", cc) if cc else None
        return v.num("maximumLoad", 0) if v is not None else 0
    v = cls("CfgVehicles", cls_name)
    return v.num("maximumLoad", 0) if v is not None else 0


def uniform_for_unit(unit: str) -> Optional[str]:
    u = cls("CfgVehicles", unit)
    return u.get("uniformClass") if u is not None else None


def linked_items(weapon: str) -> Dict[str, str]:
    """Built-in attachments of a CfgWeapons class: {"optics": cls, "flashlight": ..}."""
    w = cls("CfgWeapons", weapon)
    out: Dict[str, str] = {}
    li = w.child("LinkedItems") if w is not None else None
    if li is None:
        return out
    for c in li.children():
        slot = (c.get("slot") or "").lower()
        item = c.get("item") or ""
        if not item:
            continue
        key = {"linkeditemsoptic": "optics", "linkeditemsacc": "flashlight",
               "linkeditemsmuzzle": "muzzle", "linkeditemsunder": "underBarrel"}.get(c.key)
        if key is None:
            if any(s in slot for s in ("optic", "cows", "top", "dovetail", "perch")):
                key = "optics"
            elif any(s in slot for s in ("pointer", "flash", "side")):
                key = "flashlight"
            elif "muzzle" in slot:
                key = "muzzle"
            elif "bipod" in slot or "under" in slot:
                key = "underBarrel"
            else:
                continue
        out[key] = canonical("CfgWeapons", item) or item
    return out


def transport_cargo(veh: str) -> Dict[str, List]:
    """Default cargo of a vehicle/backpack: {"weapons": [(cls, n)], "magazines": .., "items": .., "backpacks": ..}."""
    v = cls("CfgVehicles", veh)
    out = {"weapons": [], "magazines": [], "items": [], "backpacks": []}
    if v is None:
        return out
    for sec, key, field_ in (("TransportWeapons", "weapons", "weapon"),
                             ("TransportMagazines", "magazines", "magazine"),
                             ("TransportItems", "items", "name"),
                             ("TransportBackpacks", "backpacks", "backpack")):
        s = v.child(sec)
        if s is None:
            continue
        for c in s.children():
            name = c.get(field_) or c.get("name") or c.get("magazine") or c.get("weapon") or c.get("backpack")
            n = int(c.num("count", 1))
            if name and n > 0:
                out[key].append((name, n))
    return out


def main():
    if CACHE.exists():
        CACHE.unlink()
    tree.cache_clear()
    t = tree()
    for sec in ("cfgvehicles", "cfgweapons", "cfgmagazines", "cfgmagazinewells", "cfgglasses"):
        print(sec, len([k for k in t.get(sec, {}) if not k.startswith("@")]))
    print("cache", CACHE, round(CACHE.stat().st_size / 1e6, 1), "MB")


if __name__ == "__main__":
    main()
