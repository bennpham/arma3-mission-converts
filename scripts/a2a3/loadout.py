"""Eden loadouts (mission.sqm `class Inventory`) and Equipment Storage
(`ammoBox` attribute) built offline from the real configs (a3cfg).

A unit starts from its class default loadout, the way the engine spawns it,
then the A2 init's gear operations are applied in order (see
sqf_xlate.gear_ops). Everything written is vanilla A3 / CUP: ACE extras are
added from init.sqf instead.
"""
from __future__ import annotations

from typing import Dict, List, Optional, Tuple

import a3cfg as C
from sqm_a3 import Cls, Items

WEAPON_SLOTS = ("primaryWeapon", "secondaryWeapon", "handgun", "binocular")
LINK_SLOTS = ("map", "compass", "watch", "radio", "gps", "hmd", "goggles", "headgear")
SKIP_WEAPONS = {"throw", "put"}


class Container:
    def __init__(self, typename: str, backpack: bool = False):
        self.type = typename
        self.backpack = backpack
        self.capacity = C.container_load(typename)
        self.mags: List[List] = []     # [name, count, ammo]
        self.items: List[List] = []    # [name, count]
        self.weapons: List[List] = []  # [name, count]

    def used(self) -> float:
        m = sum(C.mag_mass(n) * c for n, c, _ in self.mags)
        m += sum(C.item_mass(n) * c for n, c in self.items)
        m += sum(C.item_mass(n) * c for n, c in self.weapons)
        return m

    def fits(self, mass: float) -> bool:
        return self.used() + mass <= self.capacity + 1e-6

    def add_mag(self, name: str, ammo: int):
        for e in self.mags:
            if e[0] == name and e[2] == ammo:
                e[1] += 1
                return
        self.mags.append([name, 1, ammo])

    def add_list(self, lst: List[List], name: str):
        for e in lst:
            if e[0] == name:
                e[1] += 1
                return
        lst.append([name, 1])

    def take_mag(self, names: List[str]) -> Optional[Tuple[str, int]]:
        lo = [n.lower() for n in names]
        for want in lo:  # weapon's preferred order
            for e in self.mags:
                if e[0].lower() == want:
                    e[1] -= 1
                    if e[1] <= 0:
                        self.mags.remove(e)
                    return e[0], e[2]
        return None

    def cls(self) -> Cls:
        c = Cls(("typeName", self.type), ("isBackpack", 1 if self.backpack else 0))
        if self.mags:
            c.add("MagazineCargo", Cls(("items", Items(
                Cls(("name", n), ("count", k), ("ammoLeft", a)) for n, k, a in self.mags))))
        if self.items:
            c.add("ItemCargo", Cls(("items", Items(Cls(("name", n), ("count", k)) for n, k in self.items))))
        if self.weapons:
            c.add("WeaponCargo", Cls(("items", Items(Cls(("name", n), ("count", k)) for n, k in self.weapons))))
        return c


def attachment_slot(item: str) -> Optional[str]:
    t = C.item_info_type(item)
    return {201: "optics", 301: "flashlight", 101: "muzzle", 302: "underBarrel"}.get(t)


class Loadout:
    def __init__(self, unit: str):
        self.unit = unit
        self.weapons: Dict[str, dict] = {}
        self.links: Dict[str, str] = {}
        self.uniform: Optional[Container] = None
        self.vest: Optional[Container] = None
        self.backpack: Optional[Container] = None
        self.notes: List[str] = []

    # ---------------- construction ----------------
    @classmethod
    def from_class(cls, unit: str) -> "Loadout":
        lo = cls(unit)
        u = C.cls("CfgVehicles", unit)
        if u is None:
            lo.notes.append(f"unit class {unit} not found in the config")
            return lo
        uni = u.get("uniformClass")
        if uni and C.exists("CfgWeapons", uni):
            lo.uniform = Container(C.canonical("CfgWeapons", uni))
        for item in u.get("linkedItems") or []:
            lo.gear(item, initial=True)
        bag = u.get("backpack")
        if bag and C.exists("CfgVehicles", bag):
            lo.set_backpack(bag, with_cargo=True)
        for w in u.get("weapons") or []:
            if isinstance(w, str) and w.lower() not in SKIP_WEAPONS:
                lo.gear(w, initial=True)
        for m in u.get("magazines") or []:
            if isinstance(m, str):
                lo.add_mag(m, 1, quiet=True)
        for i in u.get("items") or []:
            if isinstance(i, str):
                lo.add_item(i, 1, quiet=True)
        lo.load_weapons()
        return lo

    def containers(self) -> List[Container]:
        return [c for c in (self.uniform, self.vest, self.backpack) if c is not None]

    def set_backpack(self, bag: str, with_cargo: bool = False):
        self.backpack = Container(C.canonical("CfgVehicles", bag), backpack=True)
        if with_cargo:
            cargo = C.transport_cargo(bag)
            for n, k in cargo["magazines"]:
                for _ in range(k):
                    self.backpack.add_mag(C.canonical("CfgMagazines", n) or n, C.mag_count(n))
            for n, k in cargo["items"]:
                for _ in range(k):
                    self.backpack.add_list(self.backpack.items, C.canonical("CfgWeapons", n) or n)
            for n, k in cargo["weapons"]:
                for _ in range(k):
                    self.backpack.add_list(self.backpack.weapons, C.canonical("CfgWeapons", n) or n)

    def _place(self, mass: float, what: str, quiet: bool) -> Optional[Container]:
        conts = self.containers()
        for c in conts:
            if c.fits(mass):
                return c
        if not conts:
            self.notes.append(f"{self.unit}: no uniform/vest/backpack to hold {what}; dropped")
            return None
        if not quiet:
            self.notes.append(f"{self.unit}: {what} overfills the {'backpack' if self.backpack else 'vest' if self.vest else 'uniform'}")
        return conts[-1]

    # ---------------- operations ----------------
    def add_mag(self, mag: str, n: int = 1, quiet: bool = False):
        name = C.canonical("CfgMagazines", mag)
        if not name:
            self.notes.append(f"magazine {mag} not in the config; dropped")
            return
        ammo = C.mag_count(name)
        for _ in range(n):
            c = self._place(C.mag_mass(name), name, quiet)
            if c is None:
                return
            c.add_mag(name, ammo)

    def add_item(self, item: str, n: int = 1, quiet: bool = False, weapon: bool = False):
        sec = C.find_any(item)
        if not sec:
            self.notes.append(f"item {item} not in the config; dropped")
            return
        name = C.canonical(sec, item)
        if sec == "CfgMagazines":
            self.add_mag(name, n, quiet)
            return
        for _ in range(n):
            c = self._place(C.item_mass(name), name, quiet)
            if c is None:
                return
            c.add_list(c.weapons if weapon else c.items, name)

    def gear(self, item: str, n: int = 1, attachments: Optional[List[str]] = None, initial: bool = False):
        """addWeapon / linkItem / addItem: route the class to its slot."""
        sec = C.find_any(item)
        if not sec:
            self.notes.append(f"class {item} not in the config; dropped")
            return
        if sec == "CfgMagazines":
            self.add_mag(item, n)
            return
        if sec == "CfgVehicles":  # a backpack
            self.set_backpack(item)
            return
        name = C.canonical(sec, item)
        slot = C.slot_of(name)
        if slot is None:
            self.add_item(name, n)
            return
        if slot == "uniform":
            old = self.uniform
            self.uniform = Container(name)
            if old:
                self.uniform.mags, self.uniform.items, self.uniform.weapons = old.mags, old.items, old.weapons
        elif slot == "vest":
            old = self.vest
            self.vest = Container(name)
            if old:
                self.vest.mags, self.vest.items, self.vest.weapons = old.mags, old.items, old.weapons
        elif slot in WEAPON_SLOTS:
            if slot in self.weapons and not initial and self.weapons[slot]["name"].lower() == name.lower():
                n -= 1  # A3 addWeapon of the same class: nothing new in the slot
            else:
                att = {} if slot == "binocular" else dict(C.linked_items(name))
                self.weapons[slot] = {"name": name, "att": att, "mags": {}}
                n -= 1
                self.load_weapons(only=slot)
            if n > 0:  # extra copies are carried
                self.add_item(name, n, weapon=True)
        else:
            self.links[slot] = name
        for a in attachments or []:
            self.attach(a)

    def attach(self, item: str, slot_weapon: str = "primaryWeapon"):
        w = self.weapons.get(slot_weapon)
        name = C.canonical("CfgWeapons", item)
        if w is None or not name:
            self.notes.append(f"attachment {item} has no {slot_weapon}; dropped")
            return
        s = attachment_slot(name)
        if s:
            w["att"][s] = name

    def goggles(self, g: str):
        name = C.canonical("CfgGlasses", g)
        if name:
            self.links["goggles"] = name
        else:
            self.notes.append(f"goggles {g} not in the config; dropped")

    def remove_all_weapons(self):
        """A3 removeAllWeapons: all weapons (binocular too) and all magazines."""
        self.weapons.clear()
        for c in self.containers():
            c.mags.clear()
            c.weapons.clear()

    def remove_all_items(self):
        for c in self.containers():
            c.items.clear()

    def remove_mag(self, names: List[str], n: int, what: str):
        """A3 removeMagazine, n times: one carried magazine of any of `names`
        (first in uniform, then vest, then backpack)."""
        want = [x.lower() for x in names]
        for _ in range(n):
            for c in self.containers():
                hit = next((e for e in c.mags if e[0].lower() in want), None)
                if hit:
                    hit[1] -= 1
                    if hit[1] <= 0:
                        c.mags.remove(hit)
                    break
            else:
                self.notes.append(f"{self.unit}: removeMagazine {what}: none left in the CUP default loadout")
                return

    def remove_weapon(self, name: str, what: str):
        for slot, w in list(self.weapons.items()):
            if w["name"].lower() == name.lower():
                del self.weapons[slot]
                return
        for c in self.containers():
            hit = next((e for e in c.weapons if e[0].lower() == name.lower()), None)
            if hit:
                hit[1] -= 1
                if hit[1] <= 0:
                    c.weapons.remove(hit)
                return
        self.notes.append(f"{self.unit}: removeWeapon {what}: not in the CUP default loadout")

    def clear_backpack_mags(self):
        if self.backpack is not None:
            self.backpack.mags.clear()

    def load_weapons(self, only: Optional[str] = None):
        """Load every empty muzzle with a carried compatible magazine."""
        for slot, w in self.weapons.items():
            if only and slot != only or slot == "binocular":
                continue
            muzzles = C.weapon_muzzles(w["name"])
            for i, mz in enumerate(muzzles[:2]):
                key = "primaryMuzzleMag" if i == 0 else "secondaryMuzzleMag"
                if key in w["mags"]:
                    continue
                compat = C.compatible_mags(w["name"], "" if i == 0 else "GL")
                for c in self.containers():
                    got = c.take_mag(compat) if compat else None
                    if got:
                        w["mags"][key] = got
                        break
                if key not in w["mags"] and i == 0:
                    # CBA disposable launcher (M136, Stinger, ...): comes loaded with CBA's fake magazine
                    own = C.muzzle_ref(w["name"]).get("magazines") or []
                    if any(isinstance(m, str) and m.lower() == "cba_fakelaunchermagazine" for m in own):
                        w["mags"][key] = ("CBA_FakeLauncherMagazine", 1)

    def apply(self, ops: List[tuple]):
        for op in ops:
            kind = op[0]
            if kind == "removeAllWeapons":
                self.remove_all_weapons()
            elif kind == "removeAllItems":
                self.remove_all_items()
            elif kind == "removeBackpack":
                self.backpack = None
            elif kind == "removeMag":
                self.remove_mag(op[1], op[2], op[3])
            elif kind == "removeWeapon":
                self.remove_weapon(op[1], op[2])
            elif kind == "clearBackpackMags":
                self.clear_backpack_mags()
            elif kind == "gear":
                _, cls_, n, att = op
                self.gear(cls_, n, att)
            elif kind == "mag":
                self.add_mag(op[1], op[2])
            elif kind == "item":
                self.add_item(op[1], op[2])
            elif kind == "goggles":
                self.goggles(op[1])
            elif kind == "backpack":
                self.set_backpack(op[1])
            elif kind == "attach":
                self.attach(op[1])
            else:
                raise ValueError(op)
        self.load_weapons()

    # ---------------- output ----------------
    def inventory(self) -> Cls:
        inv = Cls()
        for slot in WEAPON_SLOTS:
            w = self.weapons.get(slot)
            if not w:
                continue
            c = Cls(("name", w["name"]))
            for a in ("optics", "flashlight", "muzzle", "underBarrel"):
                if w["att"].get(a):
                    c.add(a, w["att"][a])
            for key in ("primaryMuzzleMag", "secondaryMuzzleMag"):
                if key in w["mags"]:
                    n, ammo = w["mags"][key]
                    c.add(key, Cls(("name", n), ("ammoLeft", ammo)))
            inv.add(slot, c)
        for key, cont in (("uniform", self.uniform), ("vest", self.vest), ("backpack", self.backpack)):
            if cont is not None:
                inv.add(key, cont.cls())
        for slot in LINK_SLOTS:
            if self.links.get(slot):
                inv.add(slot, self.links[slot])
        return inv

    def container_of(self, mass: float) -> str:
        """Which container command an extra item of this mass should use (init.sqf ACE block)."""
        for name, c in (("uniformContainer", self.uniform), ("vestContainer", self.vest),
                        ("backpackContainer", self.backpack)):
            if c is not None and c.fits(mass):
                return name
        for name, c in (("backpackContainer", self.backpack), ("vestContainer", self.vest),
                        ("uniformContainer", self.uniform)):
            if c is not None:
                return name
        return ""


# --------------------------------------------------------------------------
# Equipment storage (vehicles, crates)
# --------------------------------------------------------------------------
class Cargo:
    def __init__(self, veh: str):
        self.veh = veh
        self.lists: Dict[str, Dict[str, int]] = {"weapons": {}, "magazines": {}, "items": {}, "backpacks": {}}
        self.names: Dict[str, str] = {}
        self.notes: List[str] = []
        for key, entries in C.transport_cargo(veh).items():
            for n, k in entries:
                self.add(key, n, k)

    def add(self, key: str, name: str, n: int):
        sec = {"weapons": "CfgWeapons", "magazines": "CfgMagazines", "items": "CfgWeapons",
               "backpacks": "CfgVehicles"}[key]
        canon = C.canonical(sec, name) or C.canonical("CfgGlasses", name)
        if not canon:
            alt = C.find_any(name)
            if not alt:
                self.notes.append(f"{self.veh}: cargo class {name} not in the config; dropped")
                return
            canon = C.canonical(alt, name)
            key = {"CfgMagazines": "magazines", "CfgVehicles": "backpacks"}.get(alt, "items")
        if key == "weapons" and C.slot_of(canon) not in WEAPON_SLOTS:
            key = "items"
        d = self.lists[key]
        d[canon] = d.get(canon, 0) + n

    def clear(self, key: Optional[str] = None):
        for k in ([key] if key else list(self.lists)):
            self.lists[k].clear()

    def apply(self, ops: List[tuple]):
        for op in ops:
            kind = op[0]
            if kind == "clear":
                self.clear(op[1])
            elif kind == "cargo":
                _, key, name, n = op
                self.add(key, name, n)
            else:
                raise ValueError(op)

    def is_default(self) -> bool:
        return self.value() == Cargo(self.veh).value()

    def value(self) -> str:
        def part(d):
            names = ",".join('"' + k + '"' for k in d)
            counts = ",".join(str(v) for v in d.values())
            return f"[[{names}],[{counts}]]"
        inner = ",".join(part(self.lists[k]) for k in ("weapons", "magazines", "items", "backpacks"))
        return f"[[{inner}],false]"


def ammo_box_attribute(value: str) -> Cls:
    """One CustomAttributes entry for Eden's Equipment Storage."""
    return Cls(("property", "ammoBox"), ("expression", "[_this,_value] call bis_fnc_initAmmoBox;"),
               ("Value", Cls(("data", Cls(("type", Cls(("type", ["STRING"]))), ("value", value))))))
