"""Convert Fuiba's Arma 3 "PMC Versus Cronos" missions (2D editor, loadout scripts) to
Phantom Six's Eden mission style: Eden loadouts, the loader's FHQ TaskTracker and init.sqf.

    py -3 scripts\\a2a3\\convert_a3.py              # all ten
    py -3 scripts\\a2a3\\convert_a3.py --only 1,7

Input: paths.SOURCE\\arma3\\co@10_pmcvcro_*.altis (already on CUP/vanilla gear, no AIS).
Output: paths.OUT\\<mission>\\ and paths.OUT\\CONVERSION_REPORT_pmcvcro.md

It reuses convert.py's Converter. The differences: classes are Arma 3 ones already, gear comes
from the loadouts\\novNN.sqf scripts and Arma 3 gear commands, END1 is the real win (END2 the
loss), the HQ module is kept (the radio messages come from it), and so is the weather.
"""
from __future__ import annotations

import argparse
import re
import shutil
from pathlib import Path
from typing import Dict, List, Optional, Tuple

import convert as V
import modelheight
from convert import (BriefingEntry, Cls, Converter, DebriefEntry, Items, LO, MissionConfig, Report, X,
                     a2sqm, a3cfg, attributes_block, classdb, maps, paa, paths)

SRC = paths.SOURCE / "arma3"
PREFIX = "co@10_pmcvcro_"
WORLD = "Altis"
SERIES = "PMC Versus Cronos"
AUTHOR = "Fuiba (CUP port: Phantom Six)"
REPORT = "CONVERSION_REPORT_pmcvcro.md"

# Not placeable any more (scope 1): the same helicopter with dynamic pylons
RENAMED = {"i_heli_light_03_f": "I_Heli_light_03_dynamicLoadout_F"}
# the crew each vehicle's own config names (the converter seats one, PHT6V_fnc_crewVehicle the rest)
CREW = {"i_apc_wheeled_03_cannon_f": "I_crew_F", "i_apc_tracked_03_cannon_f": "I_crew_F",
        "i_heli_light_03_dynamicloadout_f": "I_helipilot_F", "i_heli_transport_02_f": "I_helipilot_F"}
CREW_DEFAULT = "I_soldier_F"  # Strider, Zamak, speedboat
maps.CREW_BY_FACTION["ind_f"] = ("I_crew_F", "I_helipilot_F")
maps.WAYPOINT_TYPES["LOITER"] = "Loiter"  # new in Arma 3

# Players keep the kit in their unit inits, not the loadout script's (the user's call): mission 09's
# AK kit, which the scripts replaced with HK416s although the briefing says "older small arms"
INIT_KIT = {"09"}
ENEMY = {"East", "Independent"}

NOV = "__loadout_script"
_Q = r'"([^"]+)"'


def read(path: Path) -> str:
    raw = path.read_bytes()
    try:
        return raw.decode("utf-8-sig")
    except UnicodeDecodeError:
        return raw.decode("cp1252")


# --------------------------------------------------------------------------
# Arma 3 gear commands -> Eden loadout
# --------------------------------------------------------------------------
class Gear(LO.Loadout):
    """Runs gear statements the way the game does. `strict` containers: what doesn't fit isn't added."""

    ASSIGNED = ("map", "compass", "watch", "radio", "gps", "hmd")

    def load_weapons(self, only: Optional[str] = None):
        super().load_weapons(only)
        # magazines the weapon lists itself but a3cfg hides (scope 1: CUP's 75-round RPK drum)
        for slot, w in self.weapons.items():
            if (only and slot != only) or slot == "binocular" or "primaryMuzzleMag" in w["mags"]:
                continue
            own = [m for m in a3cfg.muzzle_ref(w["name"]).get("magazines") or [] if isinstance(m, str)]
            for c in self.containers():
                got = c.take_mag(own)
                if got:
                    w["mags"]["primaryMuzzleMag"] = got
                    break

    def put(self, cont: Optional[LO.Container], cls: str, n: int = 1, force: bool = False):
        sec = a3cfg.find_any(cls)
        if not sec:
            raise ValueError(f"{cls} is not in the config")
        name = a3cfg.canonical(sec, cls)
        if cont is None:
            self.notes.append(f"nothing to put {n} x {name} in; the game drops it too")
            return
        mag = sec == "CfgMagazines"
        weapon = sec == "CfgWeapons" and a3cfg.slot_of(name) in LO.WEAPON_SLOTS
        for i in range(n):
            if not force and not cont.fits(a3cfg.mag_mass(name) if mag else a3cfg.item_mass(name)):
                self.notes.append(f"{n - i} x {name} doesn't fit in {cont.type}; left out, as in the game")
                return
            if mag:
                cont.add_mag(name, a3cfg.mag_count(name))
            else:
                cont.add_list(cont.weapons if weapon else cont.items, name)

    def anywhere(self, cls: str, n: int = 1):
        mass = a3cfg.mag_mass(cls) if a3cfg.find_any(cls) == "CfgMagazines" else a3cfg.item_mass(cls)
        for _ in range(n):
            c = next((c for c in self.containers() if c.fits(mass)), None)
            if c is None:
                self.notes.append(f"{cls} doesn't fit anywhere; left out, as in the game")
            else:
                self.put(c, cls)

    def take_item(self, cls: str) -> bool:
        for c in self.containers():
            for lst in (c.items, c.weapons):
                hit = next((e for e in lst if e[0].lower() == cls.lower()), None)
                if hit:
                    hit[1] -= 1
                    if not hit[1]:
                        lst.remove(hit)
                    return True
        return False

    def weapon_item(self, slot: str, cls: str):
        if a3cfg.find_any(cls) == "CfgMagazines":
            name = a3cfg.canonical("CfgMagazines", cls)
            self.weapons[slot]["mags"]["primaryMuzzleMag"] = (name, a3cfg.mag_count(name))
        else:
            self.attach(cls, slot)

    def run(self, s: str, me: str) -> bool:
        """One statement on unit `me`; False if it isn't a gear command."""
        m = re.fullmatch(r'for\s+"?_\w+"?\s+from\s+(\d+)\s+to\s+(\d+)\s+do\s*\{(.*)\}', s, re.I | re.S)
        if m:
            body = X.split_statements(m[3])
            for _ in range(int(m[2]) - int(m[1]) + 1):
                if not all([self.run(b, me) for b in body]):
                    raise ValueError(f"mixed loop: {s}")
            return True
        m = re.fullmatch(rf"(remove\w+|reload|clear\w+)\s+\(?\s*(?:unitbackpack\s+)?({me}|_backpack)\s*\)?", s, re.I)
        if m:
            cmd = m[1].lower()
            if cmd == "removeallweapons":
                self.remove_all_weapons()
            elif cmd == "removeallitems":
                self.remove_all_items()
            elif cmd == "removeallassigneditems":
                self.weapons.pop("binocular", None)
                for k in self.ASSIGNED:
                    self.links.pop(k, None)
            elif cmd in ("removeuniform", "removevest", "removebackpack"):
                setattr(self, cmd[6:], None)
            elif cmd in ("removeheadgear", "removegoggles"):
                self.links.pop(cmd[6:], None)
            elif cmd == "clearmagazinecargoglobal":
                self.backpack.mags.clear()
            elif cmd == "clearweaponcargoglobal":
                self.backpack.weapons.clear()
            elif cmd != "reload":
                raise ValueError(s)
            return True
        m = re.fullmatch(rf'(_vest|_uniform|_backpack)\s+add(magazine|item|weapon)cargoglobal\s*\[\s*{_Q}\s*,\s*(\d+)\s*\]',
                         s, re.I)
        if m:
            self.put(getattr(self, m[1][1:].lower()), m[3], int(m[4]), force=True)
            return True
        m = re.fullmatch(rf"{me}\s+(\w+)\s+(?:{_Q}|\[\s*{_Q}\s*,\s*(?:{_Q}|(\d+))\s*\])", s, re.I)
        if not m:
            return False
        cmd, cls = m[1].lower(), m[2] or m[3]
        if cmd in ("adduniform", "forceadduniform", "addvest"):
            setattr(self, "vest" if cmd == "addvest" else "uniform",
                    LO.Container(a3cfg.canonical("CfgWeapons", cls)))
        elif cmd == "addbackpack":
            self.set_backpack(cls, with_cargo=True)
        elif cmd == "addheadgear":
            self.links["headgear"] = a3cfg.canonical("CfgWeapons", cls)
        elif cmd == "addgoggles":
            self.goggles(cls)
        elif cmd == "addmagazine":
            self.anywhere(cls)
        elif cmd in ("addweapon", "linkitem"):
            self.gear(cls)
        elif cmd == "additem":
            slot = a3cfg.slot_of(cls) if a3cfg.find_any(cls) == "CfgWeapons" else None
            if slot in self.ASSIGNED and slot not in self.links:
                self.gear(cls)  # an assignItem follows: straight to its slot, however full he is
            else:
                self.anywhere(cls)
        elif cmd == "assignitem":
            if self.take_item(cls):
                self.gear(cls)
        elif cmd == "unassignitem":
            for k, v in list(self.links.items()):
                if v.lower() == cls.lower():
                    del self.links[k]
                    n = len(self.notes)
                    self.anywhere(cls)
                    del self.notes[n:]  # no room: just gone (a removeItem follows every time)
        elif cmd == "removeitem":
            self.take_item(cls)
        elif cmd in ("additemtouniform", "additemtovest", "additemtobackpack"):
            self.put(getattr(self, cmd[9:]), cls)
        elif cmd in ("addprimaryweaponitem", "addsecondaryweaponitem", "addhandgunitem"):
            self.weapon_item({"p": "primaryWeapon", "s": "secondaryWeapon", "h": "handgun"}[cmd[3]], cls)
        elif cmd == "addweaponitem":
            slot = next(k for k, w in self.weapons.items() if w["name"].lower() == cls.lower())
            self.weapon_item(slot, m[4])
        elif cmd != "selectweapon":
            return False
        return True


def script_statements(path: Path) -> List[str]:
    """The gear statements of a loadouts\\novNN.sqf (one `if (!isNull _unit) then {...}` block)."""
    body = V.strip_sqf_comments(read(path))
    m = re.search(r"then\s*\{(.*)\}\s*;?\s*$", body, re.S)
    out = []
    for s in X.split_statements(m.group(1) if m else body):
        if re.match(r"private\b|_unit\s*=|_(vest|uniform)\s*=\s*\w+Container\s+_unit$|_backpack\s*=\s*unitBackPack\s+_unit$",
                    s, re.I):
            continue
        out.append(s)
    return out


# --------------------------------------------------------------------------
# mission.sqm
# --------------------------------------------------------------------------
class ConverterA3(Converter):
    def __init__(self, a2: dict, rep: Report, task_map: Dict[str, str], title: str, src: Path):
        super().__init__(a2, rep, task_map, title, author=AUTHOR, want_cache=False)
        self.src = src
        self.modules: List[Cls] = []
        self._prepare()

    def _prepare(self):
        nov = 0
        typo = 0
        for g in a2sqm.items(self.m.get("Groups")):
            units = a2sqm.items(g.get("Vehicles"))
            lead = next((i for i, u in enumerate(units) if u.get("leader")), 0)
            if lead:  # Eden's leader is the group's first unit
                units.insert(0, units.pop(lead))
                g["Vehicles"] = {"items": len(units), **{f"Item{i}": u for i, u in enumerate(units)}}
            for u in units:
                init = u.get("init", "")
                if re.search(r"\bperdistussquad\b", init, re.I):
                    typo += 1
                    init = re.sub(r"\bperdistussquad\b", "perditussquad", init, flags=re.I)
                if u.get("player") in V.PLAYABLE_KINDS:
                    nov += 1
                    # last, as in the game: init.sqf ran the script after the unit's init
                    init = init.rstrip().rstrip(";") + (";" if init.strip() else "") + f' {NOV} "nov{nov:02d}"'
                if init:
                    u["init"] = init
        if nov != 10:
            raise RuntimeError(f"{nov} playable units, expected 10")
        if typo:
            self.note("unit inits", f"perdistussquad -> perditussquad ({typo} inits): the triggers read "
                                    "perditussquad, so the original's typo broke the \"cannot raise Perditus\" check")
        self._sync_links()
        ends = " ".join(s.get("expActiv", "") for s in a2sqm.items(self.m.get("Sensors")) if s.get("type") == "END1")
        flag_loss = any(re.match(r"end1 == 1;?$", s.get("expCond", "")) for s in a2sqm.items(self.m.get("Sensors")))
        assert "BIS_fnc_endMission" in ends
        # triggers named like the flag they set (alarm): the name is the trigger object until the flag
        # is set, so `alarm == 1` compares an object with a number
        code = " ".join(str(v) for g in a2sqm.items(self.m.get("Groups"))
                        for kind in ("Vehicles", "Waypoints") for u in a2sqm.items(g.get(kind)) for v in u.values())
        code += " ".join(str(v) for s in a2sqm.items(self.m.get("Sensors")) for k, v in s.items() if k != "name")
        flags = {f.lower() for f, _ in V.FLAG_ASSIGN.findall(code)}
        renamed = []
        for s in a2sqm.items(self.m.get("Sensors")):
            if s.get("name", "").lower() in flags:
                renamed.append(s.pop("name"))
        if renamed:
            self.note("triggers", f"names {', '.join(renamed)} removed: flags have the same names, and the conditions "
                                  "read the flag")
        for s in a2sqm.items(self.m.get("Sensors")):
            act = s.get("expActiv", "")
            if s.get("type") == "END1":  # the script call ends the mission, with Fuiba's own ending
                if "BIS_fnc_endMission" not in act:
                    raise RuntimeError("END1 trigger without an endMission call")
                del s["type"]
                s["text"] = "Mission win" if '"end1"' in act else "Mission fail"
            elif s.get("type") == "LOOSE" and flag_loss and re.search(r"\bend1 = 1\b", act):
                del s["type"]
                self.note(f"trigger {s.get('expCond')}", "LOOSE type removed: it also sets end1, whose trigger ends "
                                                         "the mission as failed 10-30 s later, after the radio call")

    def _sync_links(self):
        """Here a sync lists the other ends' syncId; the base class wants A2's form, one link
        number written at both ends."""
        ends = {}
        nodes = [w for g in a2sqm.items(self.m.get("Groups")) for w in a2sqm.items(g.get("Waypoints"))]
        nodes += a2sqm.items(self.m.get("Sensors"))
        nodes = [n for n in nodes if "syncId" in n]
        for n in nodes:
            ends[n["syncId"]] = n
        pairs = sorted({tuple(sorted((n["syncId"], o))) for n in nodes for o in n["synchronizations"]})
        for n in nodes:
            n["synchronizations"] = []
        for i, (a, b) in enumerate(pairs):
            ends[a]["synchronizations"].append(i)
            ends[b]["synchronizations"].append(i)

    # ---------------- classes ----------------
    def map_class(self, cls: str) -> Tuple[str, Optional[str]]:
        if cls == "MartaManager":
            return "logic-drop", None
        if cls in ("Logic", "ModuleHQ_F"):
            return "logic", cls
        cls = RENAMED.get(cls.lower(), cls)
        rec = classdb.vehicle(cls)
        if not rec:
            return "unmapped", None
        return ("man" if (rec["vehicleClass"] or "").lower().startswith("men") else "vehicle"), rec["classname"]

    def logic(self, u: dict) -> Cls:
        if u["vehicle"] != "ModuleHQ_F":
            return super().logic(u)
        eid = self.id()
        self.a2id[int(u["id"])] = eid
        args = {a["typeName"]: a["value"] for a in a2sqm.items(u["args"])}
        attrs = attributes_block([
            ("ModuleHQ_F_Side", "_this setVariable ['Side',_value,true];", "SCALAR", int(args["Side"])),
            ("ModuleHQ_F_Callsign", "_this setVariable ['Callsign',_value,true];", "STRING", args["Callsign"]),
            ("ModuleHQ_F_CallsignCustom", "_this setVariable ['CallsignCustom',_value,true];", "STRING",
             args["CallsignCustom"]),
            ("ModuleHQ_F_Identity", "_this setVariable ['Identity',_value,true];", "SCALAR", int(args["Identity"])),
        ])
        self.rep.counts_out["logics"] += 1
        return Cls(("dataType", "Logic"), ("PositionInfo", Cls(("position", V.pos3(u["position"])))),
                   ("name", self.var_name(u)), ("id", eid), ("type", self.use("ModuleHQ_F")),
                   ("CustomAttributes", attrs))

    # ---------------- objects ----------------
    def unit_attrs(self, u: dict, init: str, name: Optional[str], skill: bool = True) -> Cls:
        a = super().unit_attrs(u, init, name, skill)
        if u.get("lock") == "UNLOCKED":
            a.add("lock", "UNLOCKED")
        if u.get("placement"):
            a.add("placementRadius", u["placement"])
        return a

    def object_entity(self, u, a3cls, side, flags, attrs, pos=None, extra=None):
        p = pos or V.pos3(u["position"])
        if p[1] < -1:  # on the sea bed in the 2D editor; they board their helicopter from the init
            p[1] = 0.0
        up = modelheight.lift(a3cls)
        if up is None:
            self.note(a3cls, "no height for its model: it's placed at ground level and may start in the ground")
        p[1] = round(p[1] + (up or 0), 3)
        return super().object_entity(u, a3cls, side, flags, attrs, pos=p, extra=extra)

    # ---------------- gear ----------------
    def xl_eden(self, code, where, unit: bool) -> X.EdenGear:
        g = X.EdenGear()
        g.a3cls, g.lo = None, None
        g.src = code or ""
        return g

    def unit_loadout(self, a3: str, g: X.EdenGear, where: str):
        return (g.lo.inventory(), g.lo) if g.lo else None

    def convert_group(self, g: dict, gi: int, side: str, units: List[dict]) -> List[Cls]:
        # the base class asks for the init's gear without naming the unit class: do it up front
        done: Dict[str, X.EdenGear] = {}
        for u in units:
            if self.map_class(u["vehicle"])[0] == "man":
                key = f"\0{u['id']}"
                done[key] = self.unit_gear(u, f"group {gi} {u.get('text') or u['vehicle']}")
                u["init"] = (u.get("init", "") + key)
        keep_xl = self.xl_eden

        def lookup(code, where, unit):
            i = code.find("\0")
            return done[code[i:]] if i >= 0 else keep_xl(code, where, unit)
        self.xl_eden = lookup
        try:
            out = super().convert_group(g, gi, side, units)
        finally:
            del self.xl_eden
        self.fix_crews(out)
        for e in out:
            if e.get("dataType") == "Group" and e.get("side") in ENEMY:
                self.start_safe(e, f"group {gi}")
        return out

    def start_safe(self, grp: Cls, where: str):
        """Enemy groups start SAFE (the user's call): patrols walk, and don't spot players at once.
        SAFE carries over to later waypoints, so a group that is called in, runs or hunts gets
        AWARE there (what it had before), unless the original sets a behaviour first."""
        grp.get("Attributes").add("behaviour", "SAFE")
        called = False
        for i, w in enumerate(e for e in grp.get("Entities").get("items") if e.get("dataType") == "Waypoint"):
            if w.get("combat"):
                return
            if called or w.get("speed") == "FULL" or w.get("type") == "SeekAndDestroy":
                w.add("combat", "AWARE")
                self.note(f"{where} wp{i + 1}", "set to AWARE: the group starts SAFE and would walk from here")
                return
            called = bool(w.get("expCond")) or w.get("type") == "Load"

    def unit_gear(self, u: dict, where: str) -> X.EdenGear:
        a3 = self.map_class(u["vehicle"])[1]
        lo: Optional[Gear] = None
        kept, script = [], None
        for s in X.split_statements(u.get("init", "")):
            if re.match(r"comment\b", s, re.I):
                continue
            m = re.fullmatch(rf'{NOV} "(\w+)"', s)
            if m:
                script = m[1]
                continue
            trial = lo or Gear.from_class(a3)
            if not lo:
                trial.notes.clear()
            if trial.run(s, "this"):
                lo = trial
            else:
                kept.append(s)
        if script and self.rep.episode in INIT_KIT:
            if not lo:
                raise RuntimeError(f"{where}: no gear in its init")
            self.note(where, f"keeps the kit from its init; loadouts\\{script}.sqf not used")
            script = None
            if not any("BIS_enableRandomization" in s for s in kept):
                kept.append('this setVariable ["BIS_enableRandomization", false]')
        if script:
            if lo:
                self.note(where, f"its init gear was replaced at mission start by loadouts\\{script}.sqf; "
                                 "the Eden loadout is the script's")
            lo = Gear.from_class(a3)
            lo.notes.clear()
            for s in script_statements(self.src / "loadouts" / f"{script}.sqf"):
                if not lo.run(s, "_unit"):
                    raise ValueError(f"{script}: {s}")
            # FIA classes pick random headgear at mission start, over the loadout's
            if not any("BIS_enableRandomization" in s for s in kept):
                kept.append('this setVariable ["BIS_enableRandomization", false]')
        flown = [v for v, pid in self.fly_pilot.items() if pid == int(u["id"])]
        if flown:  # Eden crew (a crew link) instead
            kept = [s for s in kept if not re.fullmatch(rf"this\s+moveindriver\s+{flown[0]}", s, re.I)]
        if lo:
            lo.load_weapons()
            for c in lo.containers():
                if c.used() > c.capacity + 1e-6:
                    self.note(where, f"{c.type} is over its capacity ({c.used():g} of {c.capacity:g}), as in the original")
            for n in dict.fromkeys(lo.notes):
                self.note(where, n)
        g = X.EdenGear()
        g.lo = lo
        g.code = self.xl(X.join(kept), where) if kept else ""
        return g

    def vehicle_gear(self, u: dict, a3: str, where: str, name: str, fill=None):
        cargo = LO.Cargo(a3)
        kept, touched = [], False

        def one(s: str) -> bool:
            m = re.fullmatch(r"clear(weapon|magazine|item|backpack)cargo(?:global)?\s+this", s, re.I)
            if m:
                cargo.clear(m[1].lower() + "s")
                return True
            m = re.fullmatch(rf"this\s+add(weapon|magazine|item)cargo(?:global)?\s*\[\s*{_Q}\s*,\s*(\d+)\s*\]", s, re.I)
            if m:
                cargo.add(m[1].lower() + "s", m[2], int(m[3]))
                return True
            return False

        for s in X.split_statements(u.get("init", "") or ""):
            m = re.fullmatch(r"if\s*\(isServer\)\s*then\s*\{(.*)\}", s, re.I | re.S)
            inner = X.split_statements(m[1]) if m else [s]
            hits = [one(i) for i in inner]
            if all(hits):
                touched = True
            elif any(hits):
                raise ValueError(f"mixed cargo statement: {s}")
            else:
                kept.append(s)
        for n in cargo.notes:
            raise ValueError(n)
        extra = []
        if touched and not cargo.is_default():
            extra = [("CustomAttributes", Cls(("Attribute0", LO.ammo_box_attribute(cargo.value())), ("nAttributes", 1)))]
        return (self.xl(X.join(kept), where) if kept else ""), extra

    def fix_crews(self, ents: List[Cls]):
        """The seated crewman is the one the vehicle's config names, and group code from the
        vehicle's init (boats1 = group this) runs on him: the vehicle has no group of its own yet."""
        by_id = {}

        def index(c):
            if c.get("id") is not None:
                by_id[c.get("id")] = c
            e = c.get("Entities")
            for i in (e.get("items") if e else []):
                index(i)
        for c in ents:
            index(c)
        for c in ents:
            links = c.get("CrewLinks")
            for l in (links.get("Links").get("items") if links else []):
                man, veh = by_id[l.get("item0")], by_id.get(l.get("item1"))
                if veh is None or l in [x[0] for x in self.fly_links]:
                    continue
                cls = CREW.get(veh.get("type").lower(), CREW_DEFAULT)
                man.pairs = [(k, self.use(cls) if k == "type" else v) for k, v in man.pairs]
                va, ma = veh.get("Attributes"), man.get("Attributes")
                stm = X.split_statements(va.get("init", ""))
                move = [s for s in stm if re.fullmatch(r"\w+\s*=\s*group\s+this", s, re.I)]
                if move:
                    rest = X.join([s for s in stm if s not in move])
                    va.pairs = [(k, rest if k == "init" else v) for k, v in va.pairs if k != "init" or rest]
                    ma.pairs = [(k, X.join(move) + " " + v if k == "init" else v) for k, v in ma.pairs]

    # ---------------- code ----------------
    def xl(self, code, where, gear="none"):
        out = []
        var = None
        for s in X.split_statements(code or ""):
            # setFriend is for sides: on a unit it only gives a script error (mission 01)
            if re.match(r"this\s+setfriend\b", s, re.I):
                self.note(where, f"{s} removed: setFriend takes a side, so it only gave a script error")
                continue
            # "AT EASE" isn't a behaviour (missions 01 and 02); the group starts SAFE anyway
            m = re.fullmatch(r'this\s+setbehaviour\s+"([^"]*)"', s, re.I)
            if m and m[1].upper() not in ("CARELESS", "SAFE", "AWARE", "COMBAT", "STEALTH"):
                self.note(where, f"{s} removed: not a behaviour, so it only gave a script error")
                continue
            s = re.sub(r'\[\s*"(end\d)"\s*(?:,\s*\w+\s*)?\]\s*call\s+BIS_fnc_endMission',
                       lambda m: {"end1": '["win"]', "end2": '["lose", false]'}[m[1].lower()]
                       + ' remoteExecCall ["BIS_fnc_endMission"]', s, flags=re.I)
            # triggers run on every machine: one flare / chemlight, not one per player
            m = re.match(r'(\w+)\s*=\s*"\w+"\s+createvehicle\b', s, re.I)
            if m:
                var = m[1]
                out.append(["srv", s])
            elif var and re.match(rf"{var}\b", s, re.I) and out[-1][0] == "srv":
                out[-1][1] += "; " + s
            else:
                out.append(["", s])
        code = X.join([f"if (isServer) then {{{s};}}" if k else s for k, s in out])
        n = len(self.ctx.notes)
        res = super().xl(code, where, gear)
        self.ctx.notes[n:] = [x for x in self.ctx.notes[n:] if "check A2-specific code" not in x]
        return res

    def intel(self, intel: dict, overview: str) -> Cls:
        c = Cls(("overviewText", overview), ("timeOfChanges", intel.get("timeOfChanges", 1800.0002)))
        for k, v in intel.items():
            if k not in ("briefingName", "briefingDescription", "overviewText", "timeOfChanges"):
                c.add(k, v)
        if "minute" not in intel:
            c.add("minute", 0)
        return c

    def fhq_task_flags(self, top: List[Cls]):
        # markers named obj1, obj2 ... are not reads of the flags with those names
        super().fhq_task_flags([c for c in top if c.get("name") != "A2 markers"])

    def build(self, *a, **k) -> str:
        text = super().build(*a, **k)
        for old, new in (("A2 groups", "Groups"), ("A2 empty vehicles and props", "Empty vehicles and props"),
                         ("A2 markers", "Markers"), ("A2 triggers", "Triggers")):
            text = text.replace(f'name="{old}"', f'name="{new}"')
        return text


# --------------------------------------------------------------------------
# files around the sqm
# --------------------------------------------------------------------------
def ext_value(text: str, key: str) -> str:
    m = re.search(rf'^\s*{key}\s*=\s*"((?:[^"]|"")*)"', text, re.M | re.I)
    return m.group(1).strip() if m else ""


def endings(text: str) -> Dict[str, Dict[str, str]]:
    out = {}
    for name, body in re.findall(r"class\s+(End\d)\s*\{(.*?)\n\s*\};", text, re.S | re.I):
        out[name.lower()] = {k: ext_value(body, k) for k in ("title", "subtitle", "description")}
    return out


def compared_flags(src: Path, gone: set) -> List[Tuple[str, str]]:
    """Number flags a condition compares: undefined until a trigger sets them."""
    text = (src / "mission.sqm").read_text(encoding="latin-1")
    conds = " ".join(re.findall(r'expCond="(.*)";', text))
    names = {n.lower(): n for n in re.findall(r"\b([A-Za-z]\w*)\s*==\s*\d", conds)}
    return [(n, "0") for lo, n in sorted(names.items()) if lo not in gone]


ACE_ANCHOR = '\t\tvestContainer _x addItemCargoGlobal ["ACE_EarPlugs", 1];\n'


def convert_mission(src: Path, reports: List[Report]) -> Report:
    nn, slug = re.match(rf"{re.escape(PREFIX)}(\d\d)_(\w+)", src.name, re.I).groups()
    target = V.OUT / f"{PREFIX}{nn}_{slug}.{WORLD}"
    rep = Report(episode=nn, source=src.name, target=target.name)
    reports.append(rep)
    if target.exists():
        shutil.rmtree(target)
    target.mkdir(parents=True)

    ext = read(src / "Description.ext")
    summary, name = ext_value(ext, "onLoadMission"), ext_value(ext, "onLoadName")
    title = f"{SERIES} {nn} - {name}"
    overview = f"{SERIES}, mission {int(nn)}: {name}. {ext_value(ext, 'overviewText')}"
    diary, tasks, task_map = V.parse_fhq_old(src / "briefing.sqf")
    a2 = a2sqm.load(src / "mission.sqm")
    intel = a2["Mission"]["Intel"]
    have = {mk["name"].lower() for mk in a2sqm.items(a2["Mission"].get("Markers"))}
    for t in tasks:
        # now that tasks have a destination their waypoint text shows: several are leftovers of mission 01
        if t.waypoint_text.lower() not in t.title.lower():
            rep.notes.append(f"task {t.name}: waypoint text '{t.waypoint_text}' -> its title '{t.title}'")
            t.waypoint_text = t.title
        # Fuiba's tasks had no destination: use the marker their own text links to
        m = re.search(r"<marker name='([^']+)'>", t.description)
        t.marker = m.group(1) if m and m.group(1).lower() in have else ""
        rep.notes.append(f"task {t.name}: no destination in the original; " +
                         (f"pointed at marker '{t.marker}' from its text" if t.marker else "still none"))

    conv = ConverterA3(a2, rep, task_map, f"{PREFIX.replace('@', '')}{nn}", src)
    (target / "mission.sqm").write_text(conv.build(overview, 10, None), encoding="utf-8", newline="")

    cfg = MissionConfig(mission_dir=str(target))
    ms = cfg.mission
    ms.author, ms.on_load_name, ms.on_load_mission, ms.overview_text = AUTHOR, title, summary, overview
    ms.year, ms.month, ms.day = intel["year"], intel["month"], intel["day"]
    ms.hour, ms.minute = intel.get("hour", 12), intel.get("minute", 0)
    ms.min_players, ms.max_players = 1, 10
    cfg.description.init_ace = cfg.description.init_zeus = True
    cfg.description.infotext = f"{SERIES} {nn}\n{name}"
    cfg.briefings = diary + [BriefingEntry(title="Notes", description="<br/>".join([
        f"Original mission: {src.name[len('co@10_'):].split('.')[0]} by Fuiba (Arma 3, Steam Workshop).",
        "CUP port by Phantom Six. Requires CBA_A3 and CUP Weapons; ACE3 optional."]))]
    cfg.tasks = tasks
    end = endings(ext)
    cfg.debriefings = [DebriefEntry(classname=c, title=end[e]["title"], subtitle=end[e]["subtitle"] or title,
                                    description=end[e]["description"], picture_background="images\\versus.jpg")
                       for c, e in (("win", "end1"), ("lose", "end2"))]
    V.write_loader_files(target, cfg, conv, "Fuiba", True,
                         compared_flags(src, {f.lower() for f in conv.task_flags}))

    # ---- what the loader files need on top ----
    init = target / "init.sqf"
    text = init.read_text(encoding="utf-8").replace("// Arma 2 mission flags:", "// Mission flags:")
    if ACE_ANCHOR not in text:
        raise RuntimeError("init.sqf: ACE block not found")
    # ACE needs a clacker for the satchels and demo charges, as in Coeptus
    text = text.replace(ACE_ANCHOR, ACE_ANCHOR + '\t\tvestContainer _x addItemCargoGlobal ["ACE_Clacker", 1];\n', 1)
    extra = src / "JBOY"
    if extra.exists():
        old = read(src / "init.sqf")
        a, b = old.index("if(!isServer) then {waitUntil{!isNull player}};"), old.index("enableSaving")
        text += "\n// Barrels and fire by JohnnyBoy, from the original init.sqf\n" + \
                old[a:b].replace("\r\n", "\n").strip() + "\n"
        shutil.copytree(extra, target / "JBOY")
        (target / "Sound").mkdir()
        for f in sorted((src / "Sound").glob("*.ogg")):
            shutil.copyfile(f, target / "Sound" / f.name)
        d = target / "description.ext"
        m = re.search(r"class CfgSounds.*?\n\};", ext, re.S)
        d.write_text(d.read_text(encoding="utf-8") + "\n" + m.group(0).replace("\r\n", "\n") + "\n", encoding="utf-8")
        rep.notes.append("JBOY\\ scripts, Sound\\ and CfgSounds kept as they were; their code is at the end of init.sqf")
    init.write_text(text, encoding="utf-8")

    brief = target / "scripts" / "briefing.sqf"
    text = brief.read_text(encoding="utf-8")
    # getmarkerpos "" would send the task to the map corner: such a task ends at its waypoint text
    text = re.sub(r', // Waypoint text\n\t\t getmarkerpos "", [^\n]*\n[^\n]*\n[^\n]*\n', " // Waypoint text\n", text)
    brief.write_text(text, encoding="utf-8")

    lines = ["// In case FHQ_playableUnits isn't init in time and cause script error", "playerList = [];"]
    lines += [f'if !(isNil "{p["name"]}") then {{playerList pushBack {p["name"]};}};' for p in conv.players]
    (target / "initServer.sqf").write_text("\n".join(lines + ['publicVariable "playerList";']) + "\n", encoding="utf-8")

    img = target / "images"
    img.mkdir(exist_ok=True)
    paa.paa_to_jpg(next(src.glob("overview_*.paa")), img / "loadscreen.jpg")
    paa.paa_to_jpg(src / "versuslogo.paa", img / "versus.jpg", size=(1024, 512))
    rep.notes.append("description.ext CfgWeapons/CfgMagazines (two Makarovs) not carried over: under those "
                     "names the game never read them as a gear pool")
    rep.counts_out["tasks"], rep.counts_out["diary records"] = len(tasks), len(diary)
    return rep


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--only", help="mission number(s), comma separated")
    args = ap.parse_args()
    only = {int(x) for x in args.only.split(",")} if args.only else None
    reports: List[Report] = []
    V.OUT.mkdir(exist_ok=True)
    for src in sorted(p for p in SRC.iterdir() if p.name.lower().startswith(PREFIX) and (p / "mission.sqm").exists()):
        if only and int(src.name[len(PREFIX):][:2]) not in only:
            continue
        rep = convert_mission(src, reports)
        print(f"{rep.source} -> {rep.target}: " +
              ", ".join(f"{k} {rep.counts_out[k]}/{rep.counts_in.get(k, '-')}" for k in sorted(rep.counts_out)))
    if only:
        return
    V.write_report(reports, [], heading=f"{SERIES}: Arma 3 2D editor -> Eden conversion report ({WORLD})",
                   report_file=REPORT)
    f = V.OUT / REPORT
    f.write_text(f.read_text(encoding="utf-8").replace("A2 FLY aircraft", "flying aircraft").replace(": A2 '", ": '")
                 .replace("in A2 (", "in the original (").replace("scripts\\a2a3\\convert.py", "scripts\\a2a3\\convert_a3.py")
                 .replace("| | A2 | A3 |", "| | Original | Eden |"), encoding="utf-8")


if __name__ == "__main__":
    main()
