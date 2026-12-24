"""Convert Fuiba's Arma 2 "Versus" (Chernarus) missions to Arma 3 + CUP in
Phantom Six's FHQ mission style.

    py -3 scripts\\a2a3\\convert.py                     # Versus (Chernarus), all episodes
    py -3 scripts\\a2a3\\convert.py --only 01           # one episode
    py -3 scripts\\a2a3\\convert.py --campaign versus2   # Versus 2 (Thirsk)
    py -3 scripts\\a2a3\\convert.py --oneoff all         # one-off missions (ONEOFFS)

Output: paths.OUT\\<mission>\\ and paths.OUT\\CONVERSION_REPORT*.md (see docs\\CONVERTING.md)
"""
from __future__ import annotations

import argparse
import collections
import html
import math
import re
import shutil
import sys
from dataclasses import dataclass, field
from pathlib import Path
from typing import Dict, List, Optional, Tuple

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import paths  # noqa: E402
LOADER = paths.LOADER
sys.path.insert(0, str(LOADER))

import a2sqm  # noqa: E402
import a3cfg  # noqa: E402
import loadout as LO  # noqa: E402
import classdb  # noqa: E402
import maps  # noqa: E402
import modelheight  # noqa: E402
import paa  # noqa: E402
import sqf_xlate as X  # noqa: E402
from sqm_a3 import Cls, Items, attributes_block, render  # noqa: E402

from arma3_phantom_loader import payload  # noqa: E402
from arma3_phantom_loader.generators import (  # noqa: E402
    briefing_gen, debriefing_gen, description_ext, functions_payload, init_sqf, scripts_gen)
from arma3_phantom_loader.model import (  # noqa: E402
    BriefingEntry, DebriefEntry, MissionConfig, TaskEntry)

ROOT = paths.SOURCE   # A2 source missions
OUT = paths.OUT
CSV = paths.CSV
AUTHOR = "Fuiba (A3 port: Phantom Six)"


@dataclass
class Campaign:
    prefix: str        # A2 folder prefix
    world: str         # A3 worldName (output suffix)
    label: str         # e.g. "Versus 2 Ep" -> "Versus 2 Ep 01"
    report: str        # report file in output\
    requires: str      # briefing note: what to load
    full_names: bool   # take "Operation X" from the A2 intro text instead of the folder


CAMPAIGNS = {
    "versus": Campaign("co@05_ace_versus_", "Chernarus", "Versus", "CONVERSION_REPORT.md",
                       "CUP (Terrains, Units, Vehicles, Weapons)", True),
    "versus2": Campaign("co@05_ace_versus2_", "Thirsk", "Versus 2 Ep", "CONVERSION_REPORT_versus2.md",
                        "the Thirsk terrain and CUP (Units, Vehicles, Weapons)", True),
}
CAMP = CAMPAIGNS["versus"]

SIDES = {"WEST": "West", "EAST": "East", "GUER": "Independent", "CIV": "Civilian",
         "EMPTY": "Empty", "LOGIC": "Logic"}
PLAYER_KINDS = {"PLAYER COMMANDER", "PLAYER DRIVER", "PLAYER GUNNER", "PLAYER CARGO"}
PLAYABLE_KINDS = {"PLAY CDG", "PLAY C", "PLAY CD", "PLAY CG", "PLAY D", "PLAY G", "PLAY DG",
                  "PLAY CARGO"} | PLAYER_KINDS
# A2 trigger/waypoint sound effect -> PHT6V_fnc_sfx kind (vanilla sound picked in game)
SFX_KINDS = [(r"alarm", "alarm"), (r"radiomusic|music", "radio"), (r"owl", "owl"),
             (r"pain|suffering|scream", "pain")]
AIR_PLANE = re.compile(r"A10|F35|Su25|Su34|C130|L39|AN2|MQ9|MV22", re.I)
# A2 "detected by <side>" activation -> the detecting side (FHQ detection triggers)
DETECTED_BY = {"WEST D": "WEST", "EAST D": "EAST", "GUER D": "GUER", "CIV D": "CIV"}
# global flag assignments in trigger code: "alarm = 1", "qrf = true" (not ==, !=, <=, >=, _locals)
FLAG_ASSIGN = re.compile(r"(?<![\w.=!<>])([A-Za-z]\w*)\s*=(?!=)\s*([^;]+)")
FLAG_SET = re.compile(r"(?<![\w.=!<>])([A-Za-z]\w*)\s*=(?!=)\s*(?:true|false|-?\d+)\b", re.I)
# a task marked succeeded in trigger / waypoint code
TASK_DONE = re.compile(r'\["(\w+)", "succeeded"\] call FHQ_fnc_ttSetTaskState')


def unwrap(s: str) -> str:
    """Strip brackets that enclose the whole expression: "((a) && b)" -> "(a) && b"."""
    s = s.strip()
    while s.startswith("(") and s.endswith(")"):
        depth, q = 0, ""
        for i, ch in enumerate(s):
            if q:
                q = "" if ch == q else q
            elif ch in "\"'":
                q = ch
            elif ch == "(":
                depth += 1
            elif ch == ")":
                depth -= 1
                if depth == 0 and i < len(s) - 1:
                    return s
        s = s[1:-1].strip()
    return s


def split_and(cond: str) -> Optional[List[str]]:
    """The top-level AND terms of an SQF condition (&& / and), or None if it has a top-level OR."""
    s = unwrap(cond.strip().rstrip(";"))
    parts, cur, depth, q, i = [], "", 0, "", 0
    while i < len(s):
        ch = s[i]
        if q:
            q = "" if ch == q else q
        elif ch in "\"'":
            q = ch
        elif ch in "([{":
            depth += 1
        elif ch in ")]}":
            depth -= 1
        elif depth == 0:
            if s.startswith("||", i) or re.match(r"(?<!\w)or\b", s[i:i + 3], re.I) and \
                    (i == 0 or not (s[i - 1].isalnum() or s[i - 1] == "_")):
                return None
            two = s.startswith("&&", i)
            word = re.match(r"and\b", s[i:i + 4], re.I) and (i == 0 or not (s[i - 1].isalnum() or s[i - 1] == "_"))
            if two or word:
                parts.append(cur.strip())
                cur, i = "", i + (2 if two else 3)
                continue
        cur += ch
        i += 1
    parts.append(cur.strip())
    return [p for p in parts if p]
FACTION_MARKER_COLOR = {"Faction_INS": "ColorRed", "Faction_GUE": "ColorGreen",
                        "Faction_CDF": "ColorBlue", "Faction_TKM_EP1": "ColorRed"}
MARKER_TYPES = dict(maps.MARKER_TYPES, Faction_BritishArmedForces_BAF="flag_UK",
                    waypoint="mil_circle")


# --------------------------------------------------------------------------
# helpers
# --------------------------------------------------------------------------
def pos3(p) -> List[float]:
    x, z, y = (list(p) + [0, 0, 0])[:3]
    return [round(float(x), 3), round(float(z), 3), round(float(y), 3)]


def rad(deg) -> float:
    return round((float(deg or 0) % 360) * math.pi / 180.0, 6)


def ident(text: str) -> bool:
    return bool(re.fullmatch(r"[A-Za-z_][A-Za-z0-9_]*", text or ""))


@dataclass
class Report:
    episode: str
    source: str
    target: str
    counts_in: Dict[str, int] = field(default_factory=collections.Counter)
    counts_out: Dict[str, int] = field(default_factory=collections.Counter)
    dropped: Dict[str, int] = field(default_factory=collections.Counter)
    substituted: Dict[str, int] = field(default_factory=collections.Counter)
    notes: List[str] = field(default_factory=list)


# --------------------------------------------------------------------------
# inputs
# --------------------------------------------------------------------------
def episodes() -> Dict[str, Tuple[int, str]]:
    out = {}
    for line in CSV.read_text(encoding="latin-1").splitlines():
        if "\t" not in line:
            continue
        folder, desc = line.split("\t", 1)
        folder = folder.strip()
        if not folder.lower().startswith(CAMP.prefix):
            continue
        m = re.search(r"ep\.?\s*(\d+)", desc, re.I)
        if m:
            out[folder.lower()] = (int(m.group(1)), desc.strip())
    return out


def latin_title(folder: str) -> str:
    slug = re.sub("^" + re.escape(CAMP.prefix), "", folder, flags=re.I).split(".")[0]
    return " ".join(w.capitalize() for w in slug.split("_"))


def operation_name(src: Path) -> str:
    """Fuiba's own operation name from the A2 intro titleText (any *init.sqf, even
    a disabled one), else the folder name."""
    if CAMP.full_names:
        for f in sorted(src.glob("*init.sqf")):
            if "jip" in f.name.lower():
                continue
            m = re.search(r'Operation ([^\\"\n]+)', f.read_text(encoding="latin-1"))
            if m:
                return m.group(1).strip()
    return latin_title(src.name)


def english_title(desc: str) -> str:
    m = re.search(r'"([^"]+)"', desc)
    return m.group(1) if m else ""


_DIARY = re.compile(r'(\w+)\s+createDiaryRecord\s*\[\s*"Diary"\s*,\s*\[\s*"((?:[^"]|"")*)"\s*,\s*'
                    r'"((?:[^"]|"")*)"\s*\]\s*\]', re.S | re.I)
_TASK = re.compile(r'(\w+)\s*=\s*(\w+)\s+createSimpleTask\s*\[\s*"((?:[^"]|"")*)"\s*\]', re.I)
_TDESC = re.compile(r'(\w+)\s+setSimpleTaskDescription\s*\[\s*"((?:[^"]|"")*)"\s*,\s*"((?:[^"]|"")*)"'
                    r'\s*,\s*"((?:[^"]|"")*)"\s*\]', re.S | re.I)
_TDEST = re.compile(r'(\w+)\s+setSimpleTaskDestination\s*\(?\s*(?:markerpos|getmarkerpos)\s*"([^"]+)"', re.I)


def clean_text(s: str) -> str:
    s = s.replace('""', '"').replace("\r", "")
    s = re.sub(r"\s*\n\s*", " ", s).strip()
    s = re.sub(r"(<br/>\s*)+$", "", s)
    s = re.sub(r"^(\s*<br/>)+", "", s)
    return s.strip()


def parse_briefing(path: Path, rep: Report):
    text = path.read_text(encoding="latin-1") if path.exists() else ""
    diary = []
    first_receiver = None
    for recv, subject, body in _DIARY.findall(text):
        first_receiver = first_receiver or recv
        if recv != first_receiver:
            continue
        diary.append(BriefingEntry(title=clean_text(subject), description=clean_text(body)))
    # tasks: all receivers share the same numbering; map every variable
    task_map: Dict[str, str] = {}
    tasks: Dict[str, dict] = {}
    receivers = []
    for var, recv, title in _TASK.findall(text):
        if recv not in receivers:
            receivers.append(recv)
        m = re.fullmatch(r"(task\d+)[a-z]?", var, re.I)
        tid = m.group(1).lower() if m else var.lower()
        task_map[var.lower()] = tid
        if recv == receivers[0]:
            tasks.setdefault(tid, {"title": clean_text(title), "desc": "", "hud": "", "marker": ""})
    for var, desc, title, hud in _TDESC.findall(text):
        tid = task_map.get(var.lower())
        if tid in tasks and not tasks[tid]["desc"]:
            tasks[tid].update(desc=clean_text(desc), title=clean_text(title) or tasks[tid]["title"],
                              hud=clean_text(hud))
    for var, marker in _TDEST.findall(text):
        tid = task_map.get(var.lower())
        if tid in tasks and not tasks[tid]["marker"]:
            tasks[tid]["marker"] = marker

    def order(t):
        m = re.search(r"\d+", t)
        return (int(m.group()) if m else 999, t)

    entries = [TaskEntry(name=tid, description=t["desc"] or t["title"], title=t["title"],
                         waypoint_text=t["hud"] or t["title"], marker=t["marker"],
                         state="created", task_type="")
               for tid, t in sorted(tasks.items(), key=lambda kv: order(kv[0]))]
    return diary, entries, task_map, receivers


def parse_debriefing(path: Path) -> Dict[str, Tuple[str, str]]:
    out = {}
    if not path.exists():
        return out
    text = path.read_text(encoding="latin-1")
    for name, title, body in re.findall(
            r'<a name="Debriefing:(End\d)">(.*?)</a>.*?<p>(.*?)</p>', text, re.S | re.I):
        out[name.lower()] = (html.unescape(clean_text(title)), html.unescape(clean_text(body)))
    return out


def parse_gear_pool(path: Path) -> Dict[str, List[Tuple[str, int]]]:
    pool = {"Weapons": [], "Magazines": [], "Backpacks": []}
    if not path.exists():
        return pool
    text = re.sub(r"//[^\n]*", "", path.read_text(encoding="latin-1"))
    for sec in pool:
        m = re.search(r"class\s+%s\s*\{(.*?)\n\s*\};" % sec, text, re.S | re.I)
        if m:
            for cls, cnt in re.findall(r"class\s+(\w+)\s*\{\s*count\s*=\s*(\d+)\s*;\s*\}", m.group(1)):
                pool[sec].append((cls, int(cnt)))
    return pool


# --------------------------------------------------------------------------
# mission.sqm conversion
# --------------------------------------------------------------------------
_RE_SCRIPT_CALL = re.compile(
    r'(?:\w+\s*=\s*)?\[\s*this\s*\]\s*(?:call\s+compile\s+preprocess\w*|execVM)\s*"([^"]+)"\s*;?', re.I)


class Converter:
    def __init__(self, a2: dict, rep: Report, task_map: Dict[str, str], title: str,
                 overrides: Optional[Dict[str, str]] = None, script_root: Optional[Path] = None,
                 author: str = AUTHOR, want_cache: bool = True, endings: Optional[Dict[str, str]] = None):
        self.m = a2["Mission"]
        self.rep = rep
        self.ctx = X.Ctx(task_map=task_map, endings=dict(endings or {}))
        self.title = title
        self.overrides = {k.lower(): v for k, v in (overrides or {}).items()}
        self.script_root = script_root      # one-offs: gear scripts called from inits are inlined
        self.inlined: set = set()
        self.author = author
        self.want_cache = want_cache
        self.nid = 0
        self.used: set = set()
        self.a2id: Dict[int, int] = {}          # A2 vehicle id -> A3 entity id
        self.a2name: Dict[int, str] = {}        # A2 vehicle id -> variable name
        self.wp_links: Dict[int, List[Tuple[str, int]]] = collections.defaultdict(list)
        self.links: List[Tuple[int, int, str]] = []  # (item0, item1, type)
        self.pending_syncs: List[Tuple[int, int]] = []
        self.pending_owners: List[Tuple[int, int]] = []
        self.trip_flares: List[Cls] = []
        self.players: List[dict] = []
        self.leader: Optional[dict] = None
        self.names_used: set = set()
        self.ace_lines: List[str] = []  # init.sqf ACE block (units and crates)
        self.task_flags: set = set()    # objective flags replaced by FHQ task state
        # A2 "Flying" empty aircraft whose pilot gets in by a moveInDriver init: Eden crew instead
        self.fly_pilot: Dict[str, int] = {}     # aircraft name (lower) -> the pilot's A2 id
        self.fly_side: Dict[str, str] = {}      # aircraft name (lower) -> the pilot's A3 side
        self.fly_links: List[Tuple[Cls, int]] = []  # crew links still waiting for the aircraft id
        self.group_refs: Dict[int, str] = {}    # group entity id -> "group N" in the report

    def id(self) -> int:
        n = self.nid
        self.nid += 1
        return n

    def use(self, cls: str) -> str:
        canon = classdb.canonical(cls)
        if not canon:
            raise RuntimeError(f"unverified class emitted: {cls}")
        self.used.add(canon)
        return canon

    def note(self, where: str, msg: str):
        self.rep.notes.append(f"{where}: {msg}")

    def xl(self, code, where, gear="none"):
        self.ctx.where = where
        before = len(self.ctx.notes)
        out = X.translate(code or "", self.ctx, gear=gear)
        return out

    # ---------------- class lookups ----------------
    def map_class(self, a2cls: str) -> Tuple[str, Optional[str]]:
        """-> (kind, a3class) where kind in man/vehicle/prop/drop/logic."""
        lo = a2cls.lower()
        if lo in self.overrides:
            return "vehicle", self.overrides[lo]
        if a2cls in maps.DROPPED_LOGICS:
            return "logic-drop", None
        if lo == "logic":
            return "logic", "Logic"
        if lo in maps.UNITS_CI:
            return ("man", maps.UNITS_CI[lo]) if maps.UNITS_CI[lo] else ("drop", None)
        if lo in maps.VEHICLES_CI:
            v = maps.VEHICLES_CI[lo]
            return ("vehicle", v) if v else ("drop", None)
        canon = classdb.canonical(a2cls)
        if canon:
            return "vehicle", canon
        return "unmapped", None

    def count_sub(self, a2cls: str, a3cls: str):
        key = f"{a2cls} -> {a3cls}"
        self.rep.substituted[key] += 1

    # ---------------- objects ----------------
    def unit_attrs(self, u: dict, init: str, name: Optional[str], skill: bool = True) -> Cls:
        a = Cls()
        if skill:
            a.add("skill", round(float(u.get("skill", 0.6)), 4))
        if u.get("rank"):
            a.add("rank", u["rank"])
        if init:
            a.add("init", init)
        if name:
            a.add("name", name)
        if u.get("description"):
            a.add("description", u["description"])
        kind = u.get("player", "")
        if kind in PLAYER_KINDS:
            a.add("isPlayer", 1)
        elif kind in PLAYABLE_KINDS:
            a.add("isPlayable", 1)
        if "presence" in u and float(u["presence"]) < 1:
            a.add("presence", round(float(u["presence"]), 4))
        if u.get("presenceCondition"):
            a.add("presenceCondition", self.xl(u["presenceCondition"], "presence"))
        if "health" in u and float(u["health"]) < 1:
            a.add("health", round(float(u["health"]), 4))
        if "ammo" in u and float(u["ammo"]) < 1:
            a.add("ammo", round(float(u["ammo"]), 4))
        if "fuel" in u and float(u["fuel"]) < 1:
            a.add("fuel", round(float(u["fuel"]), 4))
        if u.get("lock") in ("LOCKED", "LOCKEDPLAYER"):
            a.add("lock", u["lock"])
        return a

    def var_name(self, u: dict) -> Optional[str]:
        t = u.get("text")
        if t and ident(t):
            self.names_used.add(t.lower())
            return t
        if t:
            self.note(f"unit {u.get('id')}", f"name '{t}' is not a valid variable; dropped")
        return None

    def object_entity(self, u: dict, a3cls: str, side: str, flags: int, attrs: Cls,
                      pos=None, extra=None) -> Tuple[Cls, int]:
        eid = self.id()
        p = pos or pos3(u["position"])
        up = modelheight.lift(a3cls)  # Eden wants the model's centre, not ground level
        if up is None:
            self.note(a3cls, "no height for its model: it's placed at ground level and may start in the ground")
        p[1] = round(p[1] + (up or 0), 3)
        info = Cls(("position", p), ("angles", [0, rad(u.get("azimut", 0)), 0]))
        c = Cls(("dataType", "Object"), ("PositionInfo", info), ("side", side),
                ("flags", flags), ("Attributes", attrs), ("id", eid), ("type", self.use(a3cls)))
        for k, v in (extra or []):
            c.add(k, v)
        if "id" in u:
            self.a2id[int(u["id"])] = eid
        return c, eid

    def inline_scripts(self, init: str, where: str) -> str:
        """`[this] call compile preprocessFileLineNumbers "scripts\\gear.sqf"` (or execVM):
        put the script's statements in the init, with `_unit` -> `this`, so its
        gear becomes the Eden loadout. Only scripts that are nothing but
        statements on the unit are inlined."""
        if not self.script_root or not init:
            return init

        def sub(m):
            rel = m.group(1)
            path = self.script_root / rel.replace("\\", "/")
            if not path.exists():
                self.note(where, f"{rel} not found; call left as is")
                return m.group(0)
            body = re.sub(r"//[^\n]*", "", path.read_text(encoding="latin-1"))
            body = re.sub(r"(?im)^\s*_unit\s*=\s*\(?\s*_this\s+select\s+0\s*\)?\s*;", "", body)
            body = re.sub(r"(?<![\w])_unit\b", "this", body, flags=re.I)
            stmts = X.split_statements(body)
            if any("_" in re.sub(r'"[^"]*"', "", s) for s in stmts):
                self.note(where, f"{rel} uses local variables; not inlined")
                return m.group(0)
            if rel.lower() not in self.inlined:
                self.inlined.add(rel.lower())
                self.rep.notes.append(f"{rel}: gear script inlined into the unit inits (Eden loadouts); not copied")
            return X.join(stmts) + " "
        return _RE_SCRIPT_CALL.sub(sub, init).strip()

    def xl_eden(self, code, where, unit: bool) -> X.EdenGear:
        # setBehaviour with something that isn't a behaviour (ep14's "middle") only gives a script error
        for m in re.finditer(r'\bthis\s+setbehaviour\s+"([^"]*)"\s*;?\s*', code or "", re.I):
            if m[1].upper() not in ("CARELESS", "SAFE", "AWARE", "COMBAT", "STEALTH"):
                code = code.replace(m[0], "")
                self.note(where, f"{m[0].strip()} removed: not a behaviour, so it only gave a script error")
        self.ctx.where = where
        return X.translate_eden(code or "", self.ctx, unit=unit)

    def unit_loadout(self, a3: str, g: X.EdenGear, where: str) -> Optional[Tuple[Cls, LO.Loadout]]:
        """Eden Inventory for a man whose A2 init changed his gear."""
        if g.cargo_ops:
            self.note(where, "cargo commands on a unit dropped")
        if not g.unit_ops:
            return None
        lo = LO.Loadout.from_class(a3)
        lo.notes.clear()  # class defaults that overfill are the engine's business
        lo.apply(g.unit_ops)
        for n in lo.notes:
            self.note(where, n)
        return lo.inventory(), lo

    def storage_attrs(self, a3: str, g: X.EdenGear, where: str,
                      fill: Optional[List[Tuple[str, int]]] = None) -> List[Tuple[str, Cls]]:
        """Eden Equipment Storage for a vehicle/crate whose A2 init changed its cargo."""
        if not g.cargo_ops and fill is None:
            return []
        cargo = LO.Cargo(a3)
        ops = list(g.cargo_ops)
        if fill is not None:
            ops = [("clear", None)] + ops
        cargo.apply(ops)
        for n in cargo.notes:
            self.note(where, n)
        if cargo.is_default():
            return []
        ca = Cls(("Attribute0", LO.ammo_box_attribute(cargo.value())), ("nAttributes", 1))
        return [("CustomAttributes", ca)]

    # ACE3 items that are bulky enough to go in the backpack, like the user's medic block
    ACE_BULKY = re.compile(r"IV|plasma|saline|blood|personalAidKit|bodyBag|Sandbag|SpareBarrel", re.I)

    def ace_unit(self, name: str, g: X.EdenGear, lo: Optional[LO.Loadout], playable: bool = False):
        lines = []
        for ace, n, fallback, is_mag in g.ace_unit:
            if playable and ace.lower() == "ace_earplugs":
                continue  # the init.sqf block already gives every player earplugs
            if fallback and a3cfg.slot_of(fallback) == "binocular":
                lines.append(f'[{name}, "{fallback}"] remoteExec ["removeWeapon", {name}]; '
                             f'[{name}, "{ace}"] remoteExec ["addWeapon", {name}];')
                continue
            cont = ""
            if lo is not None:
                order = (["backpack", "vest", "uniform"] if self.ACE_BULKY.search(ace)
                         else ["vest", "uniform", "backpack"])
                have = {"uniform": lo.uniform, "vest": lo.vest, "backpack": lo.backpack}
                cont = next((f"{k}Container" for k in order if have[k] is not None), "")
            cont = cont or "uniformContainer"
            cmd = "addMagazineCargoGlobal" if is_mag else "addItemCargoGlobal"
            lines.append(f'{cont} {name} {cmd} ["{ace}", {n}];')
        if lines:
            self.ace_lines.append(f'if (!isNil "{name}") then {{' + " ".join(lines) + "};")

    def ace_cargo(self, name: str, items: List[Tuple[str, int, bool]]):
        if items:
            adds = " ".join(f'{name} {"addMagazineCargoGlobal" if m else "addItemCargoGlobal"} ["{a}", {n}];'
                            for a, n, m in items)
            self.ace_lines.append(f'if (!isNil "{name}") then {{{adds}}};')

    def vehicle_gear(self, u: dict, a3: str, where: str, name: str,
                     fill: Optional[List[Tuple[str, int]]] = None) -> Tuple[str, List[Tuple[str, Cls]]]:
        """-> (init code without gear, extra entity entries such as CustomAttributes)."""
        rec = classdb.vehicle(a3) or {}
        box = (rec.get("vehicleClass") or "").lower() == "ammo" or "box" in a3.lower()
        self.ctx.where = where
        g = X.translate_eden(u.get("init", "") or "", self.ctx, unit=False, box=box)
        extra = self.storage_attrs(a3, g, where, fill)
        self.ace_cargo(name, list(g.ace_cargo) + [(i, n, False) for i, n in (fill or [])])
        return g.code, extra

    # ---------------- groups ----------------
    def convert_groups(self) -> List[Cls]:
        top: List[Cls] = []
        for gi, g in enumerate(a2sqm.items(self.m.get("Groups"))):
            side = g.get("side", "EMPTY")
            units = a2sqm.items(g.get("Vehicles"))
            if side == "LOGIC" or all(self.map_class(u["vehicle"])[0].startswith("logic") for u in units):
                for u in units:
                    self.rep.counts_in["logics"] += 1
                    kind, cls = self.map_class(u["vehicle"])
                    if kind == "logic":
                        top.append(self.logic(u))
                    else:
                        self.rep.dropped[f"logic {u['vehicle']}"] += 1
                continue
            top += self.convert_group(g, gi, side, units)
        return top

    def logic(self, u: dict) -> Cls:
        eid = self.id()
        self.a2id[int(u["id"])] = eid
        c = Cls(("dataType", "Logic"),
                ("PositionInfo", Cls(("position", pos3(u["position"])))))
        name = self.var_name(u)
        if name:
            c.add("name", name)
        c.add("id", eid)
        c.add("type", self.use("Logic"))
        if u.get("init"):
            init = self.xl(u["init"], f"logic {name or u['id']}", gear="init")
            if init:
                c.add("init", init)
                self.note(f"logic {name or u['id']}", "logic init kept; check it runs as expected")
        self.rep.counts_out["logics"] += 1
        return c

    def convert_group(self, g: dict, gi: int, side: str, units: List[dict]) -> List[Cls]:
        a3side = SIDES.get(side, "Empty")
        ents: List[Cls] = []
        after: List[Cls] = []  # vehicles (top level, after the group)
        crew_links: List[Cls] = []
        first = True
        group_ref = f"group {gi}"
        callsign = None
        for u in units:
            init_src = u.get("init", "")
            cs = re.search(r'setgroupid\s*\[\s*"([^"]+)"', init_src, re.I)
            if cs:
                callsign = cs.group(1)
        for u in units:
            init_src = u.get("init", "")  # this unit's own init (not the callsign scan's last one)
            flies = [v for v, pid in self.fly_pilot.items() if "id" in u and pid == int(u["id"])]
            if flies:
                init_src = re.sub(rf"\bthis\s+moveindriver\s+{flies[0]}\b\s*;?\s*", "", init_src,
                                  count=1, flags=re.I).strip()
            a2cls = u["vehicle"]
            kind, a3 = self.map_class(a2cls)
            where = f"{group_ref} {u.get('text') or a2cls}"
            if kind in ("drop", "unmapped", "logic-drop", "logic"):
                self.rep.dropped[a2cls] += 1
                if kind == "unmapped":
                    self.note(where, f"no mapping for {a2cls}; dropped")
                continue
            if a2cls.lower() in maps.FLAGGED_CI or (a3 and a3.lower() != a2cls.lower()):
                self.count_sub(a2cls, a3)
            if kind == "man":
                self.rep.counts_in["units"] += 1
                name = self.var_name(u)
                eg = self.xl_eden(self.inline_scripts(init_src, where), where, unit=True)
                init = X.wrap_moves(eg.code) if eg.code else eg.code
                built = self.unit_loadout(a3, eg, where)
                if eg.ace_unit and not name:
                    name = f"a2u_{u['id']}"
                    self.names_used.add(name.lower())
                attrs = self.unit_attrs(u, init, name)
                if built:
                    # Eden writes Inventory right after the playable flags
                    keys = [k for k, _ in attrs.pairs]
                    at = max([keys.index(k) for k in ("skill", "rank", "init", "name", "description",
                                                      "isPlayer", "isPlayable") if k in keys] or [-1])
                    attrs.pairs.insert(at + 1, ("Inventory", built[0]))
                if eg.ace_unit:
                    self.ace_unit(name, eg, built[1] if built else LO.Loadout.from_class(a3),
                                  playable=u.get("player") in PLAYABLE_KINDS)
                if u.get("player") in PLAYABLE_KINDS:
                    if not u.get("description") and callsign:
                        disp = classdb.vehicle(a3)["displayName"] or "Operator"
                        attrs.add("description", f"{disp}@{callsign}")
                    self.players.append({"name": name, "u": u, "a3": a3, "init": init_src})
                    if u.get("player") in PLAYER_KINDS or (u.get("leader") and not self.leader):
                        self.leader = {"name": name, "u": u, "init": init_src}
                c, eid = self.object_entity(u, a3, a3side, 7 if first else 5, attrs)
                if u.get("special") == "FLY" and "movein" not in init_src.lower() and not flies:
                    self.note(where, "unit set to FLY in A2 (paradrop?); placed at its map position")
                if flies:
                    a2v = next(v for v in a2sqm.items(self.m.get("Vehicles"))
                               if (v.get("text") or "").lower() == flies[0])
                    link = Cls(("linkID", len(crew_links)), ("item0", eid), ("item1", -1),
                               ("CustomData", Cls(("role", 1))))
                    crew_links.append(link)
                    self.fly_links.append((link, int(a2v["id"])))
                self.sync_later(u, eid)
                ents.append(c)
                self.rep.counts_out["units"] += 1
                first = False
                continue

            # vehicle / static that spawned crewed in A2
            self.rep.counts_in["crewed vehicles"] += 1
            nest_gun = maps.NEST_GUNS_CI.get(a2cls.lower())
            if nest_gun:
                # empty nest prop + crewed static gun
                nest, _ = self.object_entity({k: v for k, v in u.items() if k != "id"}, "Fort_Nest",
                                             "Empty", 4, Cls())
                after.append(nest)
                a3 = nest_gun
                self.count_sub(a2cls, f"Fort_Nest + {nest_gun}")
            rec = classdb.vehicle(a3)
            vname = self.var_name(u) or f"a2v_{u['id']}"
            self.a2name[int(u["id"])] = vname
            fly = u.get("special") == "FLY"
            alt = 150
            m = re.search(r"flyinheight\s+(\d+)", init_src, re.I)
            if m:
                alt = max(30, int(m.group(1)))
            vinit, extra = self.vehicle_gear(u, a3, where, vname)
            vattrs = self.unit_attrs({k: v for k, v in u.items() if k not in ("player", "rank", "skill",
                                                                               "description")},
                                     vinit, vname, skill=False)
            p = pos3(u["position"])
            if fly:
                p[1] += alt
                extra.append(("atlOffset", alt))
            vobj, vid = self.object_entity(u, a3, a3side, 6, vattrs, pos=p, extra=extra)
            after.append(vobj)
            self.sync_later(u, vid)
            # placeholder crewman
            is_static = (rec["vehicleClass"] or "").lower() == "static"
            is_air = (rec["vehicleClass"] or "").lower() in ("air", "autonomous")
            crew, pilot = maps.CREW_BY_FACTION.get((rec["faction"] or "").lower(), (None, None))
            if not crew or classdb.vehicle(crew)["side"] != side:
                crew, pilot = maps.CREW_BY_SIDE.get(side, maps.CREW_BY_SIDE["WEST"])
            ccls = pilot if is_air else crew
            cinit = (f"if (isServer) then {{[this, {vname}, {'true' if fly else 'false'}, {alt}] "
                     f"call PHT6V_fnc_crewVehicle}}")
            if float(u.get("presence", 1)) < 1:
                # one roll for the vehicle and its crew, as in Arma 2: no vehicle, no crewman
                cinit = (f"if (isServer) then {{if (isNull (missionNamespace getVariable [\"{vname}\", objNull])) "
                         f"then {{deleteVehicle this}} else {{"
                         f"[this, {vname}, {'true' if fly else 'false'}, {alt}] "
                         f"call PHT6V_fnc_crewVehicle}}}}")
            cattrs = Cls(("skill", round(float(u.get("skill", 0.6)), 4)))
            if u.get("rank"):
                cattrs.add("rank", u["rank"])
            cattrs.add("init", cinit)
            cobj, cid = self.object_entity({"position": u["position"], "azimut": u.get("azimut", 0)},
                                           ccls, a3side, 7 if first else 5, cattrs, pos=p)
            ents.append(cobj)
            first = False
            if is_static:
                data = Cls(("role", 2), ("turretPath", [0]))
            else:
                data = Cls(("role", 1))
            crew_links.append(Cls(("linkID", len(crew_links)), ("item0", cid), ("item1", vid),
                                  ("CustomData", data)))
            self.rep.counts_out["crewed vehicles"] += 1

        if not ents:
            return after
        wps = self.waypoints(g, ents, group_ref)
        ents += wps
        grp = Cls(("dataType", "Group"), ("side", a3side),
                  ("Entities", Cls(("items", Items(ents)))), ("Attributes", Cls()))
        if crew_links:
            grp.add("CrewLinks", Cls(("LinkIDProvider", Cls(("nextID", len(crew_links)))),
                                     ("Links", Cls(("items", Items(crew_links))))))
        gid = self.id()
        grp.add("id", gid)
        self.group_refs[gid] = group_ref
        self.rep.counts_out["groups"] += 1
        return [grp] + after

    def sync_later(self, u: dict, eid: int):
        for s in u.get("synchronizations", []) or []:
            self.pending_syncs.append((eid, int(s)))

    def waypoints(self, g: dict, ents: List[Cls], group_ref: str) -> List[Cls]:
        out = []
        leader = ents[0]
        attach_stmts = []
        for wi, w in enumerate(a2sqm.items(g.get("Waypoints"))):
            self.rep.counts_in["waypoints"] += 1
            wtype = w.get("type", "MOVE")
            a3type = maps.WAYPOINT_TYPES.get(wtype)
            where = f"{group_ref} wp{wi + 1}"
            if not a3type:
                self.note(where, f"waypoint type {wtype} unknown; using Move")
                a3type = "Move"
            eid = self.id()
            c = Cls(("dataType", "Waypoint"), ("position", pos3(w["position"])), ("type", a3type))
            for k in ("combatMode", "formation", "speed", "combat", "description"):
                if w.get(k):
                    c.add(k, w[k])
            if "placement" in w:
                c.add("placement", w["placement"])
            if "completitionRadius" in w:
                c.add("completitionRadius", w["completitionRadius"])
            cond = self.xl(w.get("expCond", ""), where)
            act = self.xl(w.get("expActiv", ""), where)
            act = self.effects(w.get("Effects"), where, act, src="this")
            if cond and cond.strip().rstrip(";").strip().lower() != "true":
                c.add("expCond", cond)
            if act:
                c.add("expActiv", act)
            if any(w.get(k) for k in ("timeoutMin", "timeoutMid", "timeoutMax")):
                c.add("timeoutMin", w.get("timeoutMin", 0))
                c.add("timeoutMid", w.get("timeoutMid", 0))
                c.add("timeoutMax", w.get("timeoutMax", 0))
            c.add("Effects", Cls())
            c.add("showWP", w.get("showWP", "NEVER"))
            c.add("id", eid)
            for s in w.get("synchronizations", []) or []:
                self.wp_links[int(s)].append(("wp", eid))
            if "id" in w:
                attach_stmts.append((wi + 1, int(w["id"]), where))
            if "idStatic" in w or "idObject" in w:
                self.note(where, "waypoint was attached to a map building"
                                 + (f" (house position {w.get('housePos')})" if "housePos" in w else "")
                                 + "; kept at its position, attachment dropped")
            out.append(c)
            self.rep.counts_out["waypoints"] += 1
        self._attach = getattr(self, "_attach", [])
        self._attach.append((leader, attach_stmts))
        return out

    def finish_attachments(self):
        """GETIN etc. attached to a vehicle: re-attach at runtime from the leader's init."""
        for leader, stmts in getattr(self, "_attach", []):
            calls = []
            for idx, a2vid, where in stmts:
                vname = self.a2name.get(a2vid)
                if not vname:
                    self.note(where, f"waypoint attached to A2 object {a2vid} which was not converted")
                    continue
                calls.append(f"[group this, {idx}, {vname}] call PHT6V_fnc_attachWaypoint")
            if not calls:
                continue
            attrs = leader.get("Attributes")
            init = attrs.get("init", "")
            add = "if (isServer) then {" + "; ".join(calls) + "};"
            new = (init.rstrip() + " " if init else "") + add
            attrs.pairs = [(k, v) for k, v in attrs.pairs if k != "init"] + [("init", new)]

    def enemy_sides(self) -> set:
        """The A3 sides hostile to the players."""
        intel = self.m.get("Intel", {})
        hostile = {frozenset(("West", "East"))}
        if int(intel.get("resistanceWest", 1)) == 0:
            hostile.add(frozenset(("West", "Independent")))
        if int(intel.get("resistanceEast", 0)) == 0:
            hostile.add(frozenset(("East", "Independent")))
        mine = {SIDES.get(g.get("side", "EMPTY")) for g in a2sqm.items(self.m.get("Groups"))
                if any(u.get("player") in PLAYABLE_KINDS for u in a2sqm.items(g.get("Vehicles")))}
        return {s for s in ("West", "East", "Independent") if s not in mine
                and any(frozenset((s, p)) in hostile for p in mine)}

    def start_safe(self, groups: List[Cls]):
        """Enemy groups start SAFE (the user's call): patrols walk, and don't spot players at once.
        SAFE carries over to later waypoints, so a group that is called in, runs or hunts gets
        AWARE there (what it had before), unless the original sets a behaviour first."""
        enemy = self.enemy_sides()
        triggered = {w for _t, w, kind in self.links if kind == "WaypointActivation"}
        for grp in groups:
            if grp.get("dataType") != "Group" or grp.get("side") not in enemy:
                continue
            grp.get("Attributes").add("behaviour", "SAFE")
            ents = grp.get("Entities").get("items")
            called = False
            for i, w in enumerate(e for e in ents if e.get("dataType") == "Waypoint"):
                if w.get("combat"):
                    break
                waits = bool(w.get("expCond")) or w.get("id") in triggered
                hurries = w.get("speed") == "FULL" and not waits  # one that waits there hurries afterwards
                if called or hurries or w.get("type") == "SeekAndDestroy":
                    w.add("combat", "AWARE")
                    self.note(f"{self.group_refs[grp.get('id')]} wp{i + 1}",
                              "set to AWARE: the group starts SAFE and would walk from here")
                    break
                called = waits or w.get("type") == "Load"

    def name_vehicle_targets(self):
        """Every A2 vehicle referenced by a waypoint must have a name."""
        # names are assigned to grouped vehicles already; empty ones in convert_empty

    # ---------------- effects ----------------
    def effects(self, eff: Optional[dict], where: str, code: str, src: str = "thisTrigger") -> str:
        if not eff:
            return code
        pre = []
        if eff.get("titleType") == "TEXT" and eff.get("title"):
            pre.append(f'titleText [{X.q(eff["title"])}, {X.q(eff.get("titleEffect", "PLAIN"))}]')
        elif eff.get("titleType"):
            self.note(where, f"title effect {eff.get('titleType')} dropped")
        kinds = []
        for k in ("sound", "voice", "soundEnv", "soundDet", "track"):
            v = eff.get(k)
            if not v or v in ("$NONE$", "$NO_CHANGE$"):
                continue
            kind = next((kd for pat, kd in SFX_KINDS if re.search(pat, v, re.I)), None)
            if not kind:
                self.note(where, f"A2 {k} effect '{v}' dropped (no A3 equivalent)")
                continue
            loop = k == "soundDet"  # A2 detector sounds repeat while the trigger is active
            if (kind, loop) not in kinds:
                kinds.append((kind, loop))
                self.note(where, f"A2 {k} effect '{v}' -> vanilla '{kind}' sound")
        for kind, loop in kinds:
            pre.append(f'if (isServer) then {{["{kind}", {src}, {"true" if loop else "false"}] '
                       f'call PHT6V_fnc_sfx}}')
        if not pre:
            return code
        return X.join(pre) + (" " + code if code else "")

    # ---------------- trip flares ----------------
    def trip_flare(self, u: dict) -> Cls:
        """ACE2 M49 trip flare -> small one-shot trigger that fires a vanilla
        illumination flare overhead when a man or ground vehicle walks through
        (ACE3 has no trip flare). Aircraft passing over don't set it off."""
        cond = ('this && {thisList findIf {(_x isKindOf "CAManBase" || {_x isKindOf "LandVehicle"}) '
                '&& {((getPosATL _x) select 2) < 3}} >= 0}')
        a = Cls(("text", "Trip flare (ACE2 M49)"), ("condition", cond),
                ("onActivation", "if (isServer) then {[thisTrigger] call PHT6V_fnc_tripFlare};"),
                ("sizeA", 2), ("sizeB", 2), ("activationBy", "ANY"))
        c = Cls(("dataType", "Trigger"), ("position", pos3(u["position"])), ("Attributes", a),
                ("id", self.id()), ("type", "EmptyDetector"))
        self.rep.counts_out["trip flare triggers"] += 1
        self.count_sub("ACE_M49_Editor", "trip flare trigger")
        return c

    # ---------------- empty vehicles / props ----------------
    def convert_empty(self) -> List[Cls]:
        out = []
        for u in a2sqm.items(self.m.get("Vehicles")):
            a2cls = u["vehicle"]
            self.rep.counts_in["empty objects"] += 1
            if a2cls.lower() == "ace_m49_editor":
                self.trip_flares.append(self.trip_flare(u))
                continue
            kind, a3 = self.map_class(a2cls)
            where = f"object {u.get('text') or a2cls}"
            if kind not in ("vehicle", "man"):
                self.rep.dropped[a2cls] += 1
                if kind == "unmapped":
                    self.note(where, f"no mapping for {a2cls}; dropped")
                continue
            if a3.lower() != a2cls.lower():
                self.count_sub(a2cls, a3)
            name = self.var_name(u) or f"a2v_{u['id']}"
            self.a2name[int(u["id"])] = name
            # boxes whose A2 contents came from the class: empty storage + ACE items from init.sqf
            fill = maps.CARGO_FILL.get(a2cls)
            init, storage = self.vehicle_gear(u, a3, where, name, fill)
            crewed = (u.get("text") or "").lower() in self.fly_pilot
            pos = None
            if u.get("special") == "FLY" and \
                    (classdb.vehicle(a3)["vehicleClass"] or "").lower() in ("air", "autonomous"):
                m = re.search(r"flyinheight\s+(\d+)", u.get("init", ""), re.I)
                alt = max(30, int(m.group(1))) if m else 150
                if crewed:
                    # crewed in Eden and placed in the air: Eden starts it flying
                    init = re.sub(r"\b\w+\s+flyinheight\s+\d+\s*;?\s*", "", init or "", flags=re.I)
                    init = re.sub(r";\s*;", ";", init).strip()
                    pos = pos3(u["position"])
                    pos[1] = max(pos[1], 0) + alt
                    self.note(where, f"A2 FLY aircraft: crewed in Eden by its moveInDriver pilot, "
                                     f"placed {alt} m up so it starts flying")
                else:
                    # no pilot found: start it in the air once somebody is at the controls
                    fly = f"if (isServer) then {{[this, {alt}] call PHT6V_fnc_flyStart}}"
                    init = f"{init}; {fly}" if init else fly
                    self.note(where, f"A2 FLY aircraft: lifted to {alt} m and started once its pilot is in")
            attrs = self.unit_attrs({k: v for k, v in u.items() if k not in ("player", "rank", "skill")},
                                    init, name, skill=False)
            # animals are "Ambient" objects in Eden, like the user's own missions
            oside = "Ambient" if a3 in maps.ANIMALS else "Empty"
            if crewed:
                oside = self.fly_side[u["text"].lower()]
            c, eid = self.object_entity(u, a3, oside, 6 if crewed else 4, attrs, extra=storage, pos=pos)
            self.sync_later(u, eid)
            out.append(c)
            self.rep.counts_out["empty objects"] += 1
        return out

    # ---------------- markers ----------------
    def convert_markers(self) -> List[Cls]:
        out = []
        for mk in a2sqm.items(self.m.get("Markers")):
            self.rep.counts_in["markers"] += 1
            t = mk.get("type", "Empty")
            color = mk.get("colorName")
            if t in MARKER_TYPES:
                nt = MARKER_TYPES[t]
                if t in FACTION_MARKER_COLOR and not color:
                    color = FACTION_MARKER_COLOR[t]
            elif t.startswith(maps.MARKER_PREFIX_KEEP):
                nt = t
            else:
                self.note(f"marker {mk.get('name')}", f"marker type {t} unknown; using mil_dot")
                nt = "mil_dot"
            if nt != t:
                self.rep.substituted[f"marker {t} -> {nt}"] += 1
            c = Cls(("dataType", "Marker"), ("position", pos3(mk["position"])), ("name", mk["name"]))
            if mk.get("text"):
                c.add("text", mk["text"])
            if mk.get("markerType"):
                c.add("markerType", mk["markerType"])
            c.add("type", nt)
            if color:
                c.add("colorName", maps.MARKER_COLORS.get(color, color))
            if mk.get("fillName"):
                c.add("fillName", mk["fillName"])
            if "a" in mk:
                c.add("a", mk["a"])
            if "b" in mk:
                c.add("b", mk["b"])
            if mk.get("angle"):
                c.add("angle", mk["angle"])
            if mk.get("drawBorder"):
                c.add("drawBorder", 1)
            c.add("id", self.id())
            out.append(c)
            self.rep.counts_out["markers"] += 1
        return out

    # ---------------- triggers ----------------
    def convert_triggers(self) -> List[Cls]:
        out = []
        for ti, s in enumerate(a2sqm.items(self.m.get("Sensors"))):
            self.rep.counts_in["triggers"] += 1
            where = f"trigger {s.get('name') or s.get('text') or ti}"
            ttype = s.get("type", "NONE")
            cond = self.xl(s.get("expCond", "this"), where) or "this"
            act = self.xl(s.get("expActiv", ""), where)
            act = self.effects(s.get("Effects"), where, act)
            if ttype == "END1":
                self.note(where, "END1 (cheat ending) trigger dropped")
                self.rep.dropped["END1 cheat trigger"] += 1
                continue
            if ttype in ("END2", "END3", "END4", "END5", "END6", "LOOSE"):
                end = '["win"] remoteExecCall ["BIS_fnc_endMission"]' if ttype == "END2" \
                    else '["lose", false] remoteExecCall ["BIS_fnc_endMission"]'
                act = (act + " " if act else "") + end + ";"
            by = s.get("activationBy")
            atype = s.get("activationType")
            det = self.fhq_detection(by, atype, cond, act, where)
            if det:
                by, atype, cond, act = det
            a = Cls()
            if s.get("name") and ident(s["name"]):
                a.add("name", s["name"])
            text = s.get("text") or {"END2": "Mission win", "END3": "Mission fail"}.get(ttype, "")
            if text:
                a.add("text", text)
            a.add("condition", cond)
            if act:
                a.add("onActivation", act)
            if s.get("expDesactiv"):
                a.add("onDeactivation", self.xl(s["expDesactiv"], where))
            default = 50 if by else 0
            a.add("sizeA", s.get("a", default))
            a.add("sizeB", s.get("b", default))
            if s.get("rectangular"):
                a.add("isRectangle", 1)
            if any(s.get(k) for k in ("timeoutMin", "timeoutMid", "timeoutMax")):
                a.add("timeout", [s.get("timeoutMin", 0), s.get("timeoutMid", 0), s.get("timeoutMax", 0)])
            if s.get("interruptable"):
                a.add("interuptable", 1)
            if s.get("repeating") or det:  # the user's FHQ detection trigger is always repeatable
                a.add("repeatable", 1)
            if by:
                a.add("activationBy", by)
            if atype and atype != "PRESENT":
                a.add("activationType", atype)
            if ttype == "SWITCH":
                a.add("type", "SWITCH")
            eid = self.id()
            if "idVehicle" in s:
                a.add("useOwnerActivation", 1)
                self.pending_owners.append((int(s["idVehicle"]), eid))
            c = Cls(("dataType", "Trigger"), ("position", pos3(s["position"])))
            if s.get("angle"):
                c.add("angle", rad(s["angle"]))
            c.add("Attributes", a)
            c.add("id", eid)
            c.add("type", "EmptyDetector")
            for l in s.get("synchronizations", []) or []:
                self.wp_links[int(l)].append(("trg", eid))
            out.append(c)
            self.rep.counts_out["triggers"] += 1
        return out

    def fhq_detection(self, by: Optional[str], atype: Optional[str], cond: str, act: str,
                      where: str) -> Optional[Tuple[str, None, str, str]]:
        """A2 "detected by" trigger on the players' side -> the user's FHQ detection trigger:
        repeatable, present-by the detecting side, condition [FHQ_playableUnits, thisList] call
        FHQ_fnc_detectedBy (any detector in the area knows about a player), and every simple
        flag it sets is broadcast. knowsAbout is only reliable where the AI is local, so the
        publicVariable carries the server's result to the clients."""
        detector = DETECTED_BY.get(atype or "")
        if not detector or by not in {p["u"].get("side") for p in self.players}:
            return None
        call = "[FHQ_playableUnits, thisList] call FHQ_fnc_detectedBy"
        if re.fullmatch(r"\s*this\s*;?\s*", cond):
            cond = call
        else:
            cond = re.sub(r"\bthis\b", f"({call})", cond)
        flags = [v for v in dict.fromkeys(FLAG_SET.findall(act))
                 if not re.search(rf'publicVariable\s+"{re.escape(v)}"', act, re.I)]
        if flags:
            act = act.rstrip()
            act = (act if act.endswith(";") else act + ";") + "".join(
                f' publicVariable "{v}";' for v in flags)
        self.note(where, f"A2 '{by}' {atype} trigger -> FHQ detection ({detector} present, "
                         "FHQ_fnc_detectedBy on FHQ_playableUnits)")
        self.rep.substituted["detected-by trigger -> FHQ_fnc_detectedBy"] += 1
        return detector, None, cond, act

    def fhq_task_flags(self, top: List[Cls]):
        """Objective flags -> FHQ task state, as in the user's template. A flag qualifies when
        * every place that sets it (a trigger's onActivation, a waypoint's expActiv) sets it to
          1/true together with a task succeeded, and nothing else assigns it;
        * at least one task is set succeeded everywhere it is set, and only ever together with
          it: the flag is then exactly "those tasks succeeded";
        * it is only read as a term ANDed into trigger and waypoint conditions: flag == 1, or the
          bare flag when it is a true/false one.
        Then the flag terms of each condition become one [tasks] call FHQ_fnc_ttAreTasksSuccessful
        (after the condition's other terms), and the flag's assignments and publicVariables go.
        A flag set with a task that doesn't qualify is left alone and reported."""
        slots: List[Tuple[Cls, str, str]] = []   # (class, key, cond / act / other)

        def walk(c: Cls, owner: Optional[str] = None):
            dt = c.get("dataType")
            for k, v in c.pairs:
                if isinstance(v, Cls):
                    walk(v, dt if k == "Attributes" else None)
                elif isinstance(v, Items):
                    for it in v:
                        walk(it)
                elif isinstance(v, str):
                    trg, wp = owner == "Trigger", dt == "Waypoint"
                    if (trg and k == "condition") or (wp and k == "expCond"):
                        slots.append((c, k, "cond"))
                    elif (trg and k == "onActivation") or (wp and k == "expActiv"):
                        slots.append((c, k, "act"))
                    else:
                        slots.append((c, k, "other"))

        for c in top:
            walk(c)

        names: Dict[str, str] = {}
        vals: Dict[str, str] = {}
        blocks: Dict[str, Optional[List[Tuple[str, ...]]]] = {}   # flag -> tasks of each place setting it
        task_blocks: Dict[str, List[set]] = collections.defaultdict(list)
        for c, k, kind in slots:
            code = c.get(k)
            if kind == "cond":
                continue
            tasks = tuple(dict.fromkeys(TASK_DONE.findall(code))) if kind == "act" else ()
            here = set()
            for flag, val in FLAG_ASSIGN.findall(code):
                lf = flag.lower()
                names.setdefault(lf, flag)
                val = val.strip().lower()
                ok = bool(tasks) and val in ("1", "true") and vals.setdefault(lf, val) == val
                if not ok:
                    blocks[lf] = None
                    continue
                here.add(lf)
                if blocks.get(lf, []) is not None:
                    blocks[lf] = blocks.get(lf, []) + [tasks]
            for t in tasks:
                task_blocks[t].append(here)

        # the flag stands for the tasks set everywhere it is set, and only ever set with it
        sets: Dict[str, Tuple[Tuple[str, ...], str]] = {}
        why: Dict[str, str] = {}
        for lf, bl in blocks.items():
            if bl is None:
                if any(lf in b for bs in task_blocks.values() for b in bs):
                    why[lf] = "it is also set without a task, or to another value"
                continue
            own = [t for t in bl[0] if all(t in b for b in bl) and all(lf in b for b in task_blocks[t])]
            if own:
                sets[lf] = (tuple(own), vals[lf])
            else:
                why[lf] = "each of its tasks is also set succeeded without it"
        live = set(sets)

        def word(lf: str) -> re.Pattern:
            return re.compile(rf"(?<!\w){re.escape(names[lf])}\b", re.I)

        def strip_sets(code: str, lf: str) -> str:
            n = re.escape(names[lf])
            code = re.sub(rf'(?<![\w.=!<>"]){n}\s*=(?!=)\s*(?:1|true)\b\s*(?:;\s*|$)', "", code, flags=re.I)
            return re.sub(rf'publicVariable\s+"{n}"\s*(?:;\s*|$)', "", code, flags=re.I)

        def flag_term(term: str, lf: str) -> Optional[bool]:
            """True: the term is the flag test (False: the A2 'flag = 1' typo); None: not a test."""
            n, t = re.escape(names[lf]), unwrap(term)
            if sets[lf][1] == "1":
                if re.fullmatch(rf"{n}\s*==\s*1", t, re.I):
                    return True
                if re.fullmatch(rf"{n}\s*=\s*1", t, re.I):
                    return False
            elif re.fullmatch(n, t, re.I):
                return True
            return None

        # every read has to be one of those condition terms
        for c, k, kind in slots:
            code = c.get(k)
            for lf in sorted(live - set(why)):
                if not word(lf).search(code):
                    continue
                if kind == "other":
                    why[lf] = f"it is read in {k}"
                elif kind == "act":
                    if word(lf).search(strip_sets(code, lf)):
                        why[lf] = "it is read in trigger or waypoint code"
                else:
                    parts = split_and(code)
                    if parts is None:
                        why[lf] = f"condition '{code}' is not a plain AND"
                    elif any(word(lf).search(p) and flag_term(p, lf) is None for p in parts):
                        why[lf] = f"condition '{code}' tests it another way"
        live -= set(why)
        # set with its tasks but never read: nothing to rewrite, the assignments just go
        for lf in sorted(why):
            if blocks.get(lf) and lf not in sets and not any(
                    word(lf).search(strip_sets(c.get(k), lf) if kind == "act" else c.get(k))
                    for c, k, kind in slots):
                sets[lf] = ((), vals[lf])
                live.add(lf)
                del why[lf]
        for lf in sorted(why):
            self.note("FHQ tasks", f"flag {names[lf]} left as is: {why[lf]}")
        self.task_flags = {names[lf] for lf in live}
        if not live:
            return

        used = collections.Counter()
        for c, k, kind in slots:
            code = c.get(k)
            if not any(word(lf).search(code) for lf in live):
                continue
            if kind == "act":
                for lf in sorted(live):
                    code = strip_sets(code, lf)
                code = code.strip()
                if code:
                    c.pairs = [(kk, code if kk == k else v) for kk, v in c.pairs]
                else:
                    c.pairs = [(kk, v) for kk, v in c.pairs if kk != k]
                continue
            tasks, rest = [], []
            for p in split_and(code):
                hit = [lf for lf in sorted(live) if word(lf).search(p)]
                if not hit:
                    rest.append(p)
                    continue
                if flag_term(p, hit[0]) is False:
                    self.note("FHQ tasks", f"condition '{code}' sets {names[hit[0]]} instead of "
                                           f"comparing it (A2 typo); read as {names[hit[0]]} == 1")
                used[hit[0]] += 1
                tasks += [t for t in sets[hit[0]][0] if t not in tasks]
            call = "[" + ", ".join(f'"{t}"' for t in tasks) + "] call FHQ_fnc_ttAreTasksSuccessful"
            new = " && ".join(rest + ["{" + call + "}"]) if rest else call
            c.pairs = [(kk, new if kk == k else v) for kk, v in c.pairs]
        for lf in sorted(live):
            if not sets[lf][0]:
                self.note("FHQ tasks", f"flag {names[lf]} is never read: its assignments and "
                                       "publicVariable removed")
                self.rep.substituted["unread objective flag removed"] += 1
                continue
            self.note("FHQ tasks", f"flag {names[lf]} -> state of {', '.join(sets[lf][0])}: "
                                   f"{used[lf]} condition(s) now FHQ_fnc_ttAreTasksSuccessful, "
                                   "its assignments and publicVariable removed")
            self.rep.substituted["objective flag -> FHQ task state"] += 1

    # ---------------- connections ----------------
    def resolve_links(self):
        for link, parts in self.wp_links.items():
            trgs = [e for k, e in parts if k == "trg"]
            wps = [e for k, e in parts if k == "wp"]
            for t in trgs:
                for w in wps:
                    self.links.append((t, w, "WaypointActivation"))
            for i in range(len(wps)):
                for j in range(i + 1, len(wps)):
                    self.links.append((wps[i], wps[j], "Sync"))
            if len(trgs) > 1 and not wps:
                self.note("sync", f"trigger-to-trigger sync (link {link}) dropped")
        for eid, a2 in self.pending_syncs:
            if a2 in self.a2id:
                self.links.append((eid, self.a2id[a2], "Sync"))
        for a2, trg in self.pending_owners:
            if a2 in self.a2id:
                self.links.append((self.a2id[a2], trg, "TriggerOwner"))
            else:
                self.note(f"trigger id {trg}", f"owner A2 object {a2} was not converted; owner link dropped")
        seen, uniq = set(), []
        for l in self.links:
            k = (min(l[0], l[1]), max(l[0], l[1]), l[2]) if l[2] == "Sync" else l
            if k not in seen:
                seen.add(k)
                uniq.append(l)
        self.links = uniq

    def connections(self) -> Cls:
        items = Items(Cls(("linkID", i), ("item0", a), ("item1", b),
                          ("CustomData", Cls(("type", t))))
                      for i, (a, b, t) in enumerate(self.links))
        return Cls(("LinkIDProvider", Cls(("nextID", len(self.links)))), ("Links", Cls(("items", items))))

    # ---------------- additions ----------------
    def cache_and_zeus(self, cache_target: Optional[str]) -> List[Cls]:
        lp = pos3(self.leader["u"]["position"]) if self.leader else [7000, 0, 7000]
        out = []
        if not cache_target and self.want_cache:
            cpos = [lp[0] + 3, lp[1], lp[2] + 1]
            c, _ = self.object_entity({"azimut": 0}, maps.AMMO_CACHE_CLASS, "Empty", 4,
                                      Cls(("name", "ammocache")), pos=cpos)
            out.append(Cls(("dataType", "Layer"), ("name", "Ammo cache (A2 gear pool)"),
                           ("Entities", Cls(("items", Items([c])))), ("id", self.id())))
        zx, zy = lp[0], lp[2] - 30
        zeus_names = [("zeus1", "Zeus", "Game Master"), ("zeus2", "Jupiter", "Assistant Game Master"),
                      ("zeus3", "Odin", "Assistant Game Master")]
        zitems = []
        zitems.append(Cls(("dataType", "Trigger"), ("position", [zx + 2, 0, zy + 6]),
                          ("Attributes", Cls(("text", "End Mission When All Dead"),
                                             ("condition", "(count FHQ_playableUnits) == 0"),
                                             ("onActivation", '["lose", false] remoteExecCall ["BIS_fnc_endMission"];'),
                                             ("sizeA", 0), ("sizeB", 0), ("timeout", [1, 1, 1]))),
                          ("id", self.id()), ("type", "EmptyDetector")))
        for i, (nm, desc, _) in enumerate(zeus_names):
            zitems.append(Cls(("dataType", "Logic"),
                              ("PositionInfo", Cls(("position", [zx + i * 1.5, 0, zy + 2]))),
                              ("name", nm), ("isPlayable", 1), ("description", desc),
                              ("id", self.id()), ("type", self.use("VirtualCurator_F"))))
        for i, (nm, _, label) in enumerate(zeus_names):
            zitems.append(Cls(("dataType", "Logic"),
                              ("PositionInfo", Cls(("position", [zx + i * 1.5, 0, zy]))),
                              ("name", f"zeus_mod{i + 1}"), ("id", self.id()),
                              ("type", self.use("ModuleCurator_F")),
                              ("CustomAttributes", attributes_block([
                                  ("ModuleCurator_F_Owner", "_this setVariable ['Owner',_value,true];", "STRING", nm),
                                  ("ModuleCurator_F_Forced", "_this setVariable ['Forced',_value,true];", "SCALAR", 1),
                                  ("ModuleCurator_F_Name", "_this setVariable ['Name',_value,true];", "STRING", label),
                                  ("ModuleInfo", "false", "BOOL", 1),
                                  ("ModuleCurator_F_Addons", "_this setVariable ['Addons',_value,true];", "SCALAR", 2),
                              ]))))
        specs = []
        for i in range(16):
            specs.append(Cls(("dataType", "Logic"),
                             ("PositionInfo", Cls(("position", [zx + (i % 8) * 1.2, 0, zy - 4 - (i // 8) * 1.2]))),
                             ("name", f"spec{i + 1}"), ("isPlayable", 1), ("description", f"Spectator {i + 1}"),
                             ("id", self.id()), ("type", self.use("VirtualSpectator_F"))))
        zl = Cls(("dataType", "Layer"), ("name", "Zeus and Ends"),
                 ("Entities", Cls(("items", Items(zitems)))), ("id", self.id()))
        sl = Cls(("dataType", "Layer"), ("name", "Spectators"),
                 ("Entities", Cls(("items", Items(specs)))), ("id", self.id()))
        out.append(Cls(("dataType", "Layer"), ("name", "Spectators - Zeus - Ends"),
                       ("Entities", Cls(("items", Items([zl, sl])))), ("id", self.id())))
        return out

    # ---------------- whole file ----------------
    def find_fly_pilots(self):
        """A2 empty aircraft set to "Flying" with a unit that gets in by `this moveInDriver X`:
        the pilot becomes the aircraft's Eden crew (crew link) and the aircraft is placed in the
        air on the pilot's side, so Eden starts it flying. No moveIn init, no flyStart."""
        air = {}
        for u in a2sqm.items(self.m.get("Vehicles")):
            kind, a3 = self.map_class(u["vehicle"])
            if u.get("special") == "FLY" and kind == "vehicle" and u.get("text") and \
                    (classdb.vehicle(a3)["vehicleClass"] or "").lower() in ("air", "autonomous"):
                air[u["text"].lower()] = u
        for g in a2sqm.items(self.m.get("Groups")):
            for u in a2sqm.items(g.get("Vehicles")):
                if self.map_class(u["vehicle"])[0] != "man":
                    continue
                m = re.search(r"\bthis\s+moveindriver\s+(\w+)", u.get("init", ""), re.I)
                v = m.group(1).lower() if m else None
                if v in air and v not in self.fly_pilot:
                    self.fly_pilot[v] = int(u["id"])
                    self.fly_side[v] = SIDES.get(g.get("side", "EMPTY"), "Empty")

    def build(self, overview: str, max_players: int, cache_target: Optional[str]) -> str:
        self.find_fly_pilots()
        groups = self.convert_groups()
        empties = self.convert_empty()
        for link, a2vid in self.fly_links:
            link.pairs = [(k, self.a2id[a2vid] if k == "item1" else v) for k, v in link.pairs]
        markers = self.convert_markers()
        triggers = self.convert_triggers()
        self.finish_attachments()
        extra = self.cache_and_zeus(cache_target)
        self.resolve_links()
        self.start_safe(groups)
        self.rep.notes += self.ctx.notes

        def layer(name, items):
            return Cls(("dataType", "Layer"), ("name", name),
                       ("Entities", Cls(("items", Items(items)))), ("id", self.id()))

        top = []
        if groups:
            top.append(layer("A2 groups", groups))
        if empties:
            top.append(layer("A2 empty vehicles and props", empties))
        if markers:
            top.append(layer("A2 markers", markers))
        if triggers:
            top.append(layer("A2 triggers", triggers))
        if self.trip_flares:
            top.append(layer("A2 trip flares", self.trip_flares))
        top += extra
        self.fhq_task_flags(top)

        intel = self.m.get("Intel", {})
        lp = pos3(self.leader["u"]["position"]) if self.leader else [7000, 0, 7000]
        addons = set()
        for c in self.used:
            addons.update(classdb.vehicle(c)["addons"])
        addons.update({"A3_Ui_F", "A3_Data_F_Curator_Virtual", "A3_Modules_F_Curator_Curator",
                       "A3_Data_F_Exp_A_Virtual"})
        addons = sorted(addons)
        cup = [a for a in addons if a.startswith("CUP_")]
        meta = [Cls(("className", "A3_Ui_F"), ("name", "Arma 3 - User Interface"),
                    ("author", "Bohemia Interactive"), ("url", "https://www.arma3.com"))]
        if cup:
            meta.append(Cls(("className", cup[0]), ("name", "CUP"), ("author", "CUP Team"),
                            ("url", "https://cup-arma3.org")))
        cwr3 = [a for a in addons if a.lower().startswith("cwr3_")]
        if cwr3:
            meta.append(Cls(("className", cwr3[0]), ("name", "Cold War Rearmed III"),
                            ("author", "CWR III Modification"), ("url", "http://cwr3.arma2.fr")))

        tmpl_value = Cls(("items", Items([Cls(("data", Cls(("singleType", "STRING"),
                                                             ("value", "SwitchPlayer"))))])))
        attr0 = Cls(("property", "RespawnTemplates"), ("expression", "true"),
                    ("Value", Cls(("data", Cls(("singleType", "ARRAY"), ("value", tmpl_value))))))
        attr1 = Cls(("property", "RespawnButton"), ("expression", "true"),
                    ("Value", Cls(("data", Cls(("singleType", "SCALAR"), ("value", 0))))))
        respawn = Cls(("Category0", Cls(("name", "Multiplayer"), ("Attribute0", attr0),
                                        ("Attribute1", attr1), ("nAttributes", 2))))

        root = Cls(
            ("version", 54),
            ("EditorData", Cls(
                ("moveGridStep", 1), ("angleGridStep", 0.2617994), ("scaleGridStep", 1),
                ("autoGroupingDist", 10), ("toggles", 1),
                ("ItemIDProvider", Cls(("nextID", 0))),
                ("MarkerIDProvider", Cls(("nextID", 0))),
                ("LayerIndexProvider", Cls(("nextID", 0))),
                ("Camera", Cls(("pos", [lp[0], 250, lp[2] - 200]), ("dir", [0, -0.707107, 0.707107]),
                               ("up", [0, 0.707107, 0.707107]), ("aside", [1, 0, 0]))))),
            ("binarizationWanted", 0),
            ("sourceName", self.title),
            ("addons", addons),
            ("AddonsMetaData", Cls(("List", Cls(("items", Items(meta)))))),
            ("randomSeed", int(self.m.get("randomSeed", 1234567)) & 0x7FFFFFFF),
            ("ScenarioData", Cls(
                ("author", self.author), ("overviewText", overview),
                ("overViewPicture", "images\\loadscreen.jpg"), ("loadScreen", "images\\loadscreen.jpg"),
                ("Header", Cls(("gameType", "Coop"), ("minPlayers", 1), ("maxPlayers", max_players))))),
            ("CustomAttributes", respawn),
            ("Mission", Cls(
                ("Intel", self.intel(intel, overview)),
                ("Entities", Cls(("items", Items(top)))),
                ("Connections", self.connections()))),
        )
        nxt = self.nid
        root.get("EditorData").get("ItemIDProvider").pairs = [("nextID", nxt)]
        root.get("EditorData").get("MarkerIDProvider").pairs = [("nextID", nxt)]
        root.get("EditorData").get("LayerIndexProvider").pairs = [("nextID", nxt)]
        return render(root)

    def intel(self, intel: dict, overview: str) -> Cls:
        c = Cls(("overviewText", overview), ("timeOfChanges", 1800.0002))
        c.add("startWeather", round(float(intel.get("startWeather", 0.3)), 4))
        c.add("startWind", 0.1)
        c.add("startWaves", 0.1)
        c.add("forecastWeather", round(float(intel.get("forecastWeather", 0.3)), 4))
        c.add("forecastWind", 0.1)
        c.add("forecastWaves", 0.1)
        c.add("forecastLightnings", 0.1)
        c.add("startFog", round(float(intel.get("startFog", 0)), 4))
        c.add("forecastFog", round(float(intel.get("forecastFog", 0)), 4))
        c.add("year", int(intel.get("year", 2009)))
        c.add("month", int(intel.get("month", 6)))
        c.add("day", int(intel.get("day", 7)))
        c.add("hour", int(intel.get("hour", 12)))
        c.add("minute", int(intel.get("minute", 0)))
        c.add("startFogDecay", 0.014)
        c.add("forecastFogDecay", 0.014)
        rw = int(intel.get("resistanceWest", 1))
        if rw == 0:
            c.add("resistanceWest", 0)
        if int(intel.get("resistanceEast", 0)) == 1:
            c.add("resistanceEast", 1)
        return c


# --------------------------------------------------------------------------
# files around the sqm
# --------------------------------------------------------------------------
def gear_pool_sqf(pool, target: str, is_crate: bool, ctx: X.Ctx) -> List[str]:
    lines = []
    stmts = []
    for cls, cnt in pool["Weapons"]:
        stmts += X._weapon_stmts(target, cls, cnt, True, ctx)
    for cls, cnt in pool["Magazines"]:
        stmts += X._mag_stmts(target, cls, cnt, True, ctx)
    for cls, cnt in pool["Backpacks"]:
        ctx.note(f"gear pool backpack {cls} dropped")
    if not stmts:
        return lines
    lines.append("// Gear selection pool from the original description.ext")
    lines.append(f'if (!isNil "{target}") then {{')
    if is_crate:
        lines += [f"\tclearWeaponCargoGlobal {target};", f"\tclearMagazineCargoGlobal {target};",
                  f"\tclearItemCargoGlobal {target};", f"\tclearBackpackCargoGlobal {target};"]
    lines += ["\t" + s + ";" for s in stmts]
    lines.append("};")
    return lines


def mission_flags(src: Path) -> List[str]:
    """Global variables the mission sets to a number and broadcasts."""
    text = (src / "mission.sqm").read_text(encoding="latin-1")
    for f in src.glob("*.sqf"):
        text += f.read_text(encoding="latin-1")
    text = text.replace('""', '"')
    pv = set(re.findall(r'publicVariable\s+"(\w+)"', text, re.I))
    found = []
    for v in sorted(pv, key=str.lower):
        if re.search(r"\b%s\s*=\s*-?\d" % re.escape(v), text):
            found.append(v)
    return found


COMMON_EXTRA = '''
class PHT6V
{
\ttag = "PHT6V";
\tclass versusPort
\t{
\t\tfile = "functions\\pht6v";
\t\tclass mag {};
\t\tclass addMag {};
\t\tclass addItem {};
\t\tclass crewVehicle {};
\t\tclass attachWaypoint {};
\t\tclass flyStart {};
\t\tclass sfx {};
\t\tclass tripFlare {};
\t};
};
'''


def write_loader_files(target: Path, cfg: MissionConfig, conv: "Converter", infotext_by: str,
                       ported: bool, flags: List[Tuple[str, str]]):
    """Phantom loader output around the sqm: functions, infotext, briefing,
    debriefing, description.ext and init.sqf (ACE block, A2 flag defaults)."""
    ms = cfg.mission
    functions_payload.install_functions(str(target), cfg, payload.functions_root())
    common = target / "functions" / "common.hpp"
    common.write_text(common.read_text(encoding="utf-8") + COMMON_EXTRA, encoding="utf-8")
    shutil.copytree(HERE / "payload" / "pht6v", target / "functions" / "pht6v")

    save_author = ms.author
    ms.author = infotext_by
    info = scripts_gen.write_infotext(str(target), cfg)
    ms.author = save_author
    if ported:
        info.write_text(info.read_text(encoding="utf-8")
                        + 'sleep 3;\n\t["Ported by","Phantom Six"] call BIS_fnc_infoText;\n', encoding="utf-8")
    briefing_gen.write_briefing(str(target), cfg)
    debriefing_gen.write_debriefing(str(target), cfg)
    description_ext.write_description_ext(str(target), cfg)
    init_sqf.write_init_sqf(str(target), cfg)
    init_path = target / "init.sqf"
    text = init_path.read_text(encoding="utf-8")
    text = text.replace("\n\t\t// TODO\n", "\n", 1)
    if conv.ace_lines:
        anchor = "\t} forEach FHQ_playableUnits;\n};"
        if anchor not in text:
            raise RuntimeError("init.sqf: ACE block not found")
        block = ["\t} forEach FHQ_playableUnits;", "",
                 "\t// ACE3 items from the Arma 2 inits (the Eden loadouts are vanilla/CUP only)"]
        block += ["\t" + line for line in conv.ace_lines]
        text = text.replace(anchor, "\n".join(block) + "\n};", 1)
    init_path.write_text(text, encoding="utf-8")
    if flags:
        block = ["// Arma 2 mission flags: triggers compare these before they are set",
                 *[f'if (isNil "{v}") then {{{v} = {val};}};' for v, val in flags], ""]
        init_path.write_text("\n".join(block) + init_path.read_text(encoding="utf-8"), encoding="utf-8")


def convert_mission(src: Path, nn: int, csv_desc: str, reports: List[Report]) -> Report:
    slug = re.sub("^" + re.escape(CAMP.prefix), "", src.name, flags=re.I).split(".")[0].lower()
    target = OUT / f"{CAMP.prefix}{nn:02d}_{slug}.{CAMP.world}"
    rep = Report(episode=f"{nn:02d}", source=src.name, target=target.name)
    reports.append(rep)
    latin = operation_name(src)
    ep = f"{CAMP.label} {nn:02d}"
    eng = english_title(csv_desc)
    if target.exists():
        shutil.rmtree(target)
    target.mkdir(parents=True)

    diary, tasks, task_map, receivers = parse_briefing(src / "briefing.sqf", rep)
    debrief = parse_debriefing(src / "briefing.html")
    pool = parse_gear_pool(src / "description.ext")
    a2 = a2sqm.load(src / "mission.sqm")
    intel = a2["Mission"].get("Intel", {})
    summary = intel.get("briefingDescription") or re.sub(r"^ep\.?\s*\d+\.?\s*", "", csv_desc, flags=re.I)
    summary = re.sub(r'^"[^"]*"\.\s*', "", summary).strip()
    overview = f"{CAMP.label.replace(' Ep', '')}, episode {nn}: Operation {latin}" + (f' ("{eng}")' if eng else "") + f". {summary}"

    conv = Converter(a2, rep, task_map, f"{CAMP.prefix.replace('@', '')}{nn:02d}")
    # The ammo cache goes into the vehicle the player leader starts in, if any.
    # Find the leader first so the cache target is known while building.
    leader_init = ""
    for g in a2sqm.items(a2["Mission"].get("Groups")):
        for u in a2sqm.items(g.get("Vehicles")):
            if u.get("player") in PLAYER_KINDS:
                leader_init = u.get("init", "")
    m = re.search(r"this\s+movein\w*\s+(\w+)", leader_init, re.I)
    cache_target = m.group(1) if m else None
    sqm_text = conv.build(overview, 5, cache_target)
    # render() already writes CRLF: don't let text mode turn it into CR CR LF
    (target / "mission.sqm").write_text(sqm_text, encoding="utf-8", newline="")

    # briefing links to markers the original never placed: keep the text, drop the link
    have = {str(mk.get("name", "")).lower() for mk in a2sqm.items(a2["Mission"].get("Markers"))}

    def unlink(text: str) -> str:
        def sub(m):
            if m.group(1).lower() in have:
                return m.group(0)
            rep.notes.append(f"briefing: link to marker '{m.group(1)}' (not in the original mission) removed")
            return m.group(2)
        return re.sub(r"<marker name=''?([^'>]+)'?'?>(.*?)</marker>", sub, text, flags=re.S)

    for entry in list(diary) + list(tasks):
        for attr in ("description", "title"):
            if isinstance(getattr(entry, attr, None), str):
                setattr(entry, attr, unlink(getattr(entry, attr)))
    for t in tasks:
        # A2 setSimpleTaskDestination to a marker never placed pointed at [0,0,0]
        if t.marker and t.marker.lower() not in have:
            rep.notes.append(f"task {t.name}: destination marker '{t.marker}' is not in the original "
                             "mission (A2 put it at the map corner); destination removed")
            t.marker = ""

    # ---- loader config ----
    cfg = MissionConfig(mission_dir=str(target))
    ms = cfg.mission
    ms.author = AUTHOR
    ms.on_load_name = f"{ep} - Operation {latin}"
    ms.on_load_mission = summary
    ms.overview_text = overview
    ms.year, ms.month, ms.day = int(intel.get("year", 2009)), int(intel.get("month", 6)), int(intel.get("day", 7))
    ms.hour, ms.minute = int(intel.get("hour", 12)), int(intel.get("minute", 0))
    ms.min_players, ms.max_players = 1, 5
    cfg.description.init_ace = True
    cfg.description.init_zeus = True
    cfg.description.infotext = f"{ep}\nOperation {latin}" + (f"\n{eng}" if eng else "")
    notes = ("<br/>".join([
        f"Original mission: {src.name} by Fuiba (Arma 2 + ACE2).",
        f"Arma 3 port by Phantom Six. Requires CBA_A3 and {CAMP.requires}; ACE3 optional.",
        "Your squad's gear selection from the original lobby is in the ammo cache"
        + (f" inside {cache_target}." if cache_target else " next to the squad leader."),
    ]))
    cfg.briefings = diary + [BriefingEntry(title="Notes", description=notes)]
    cfg.tasks = tasks
    win = debrief.get("end2", ("Mission Accomplished", ""))
    lose = debrief.get("end3", ("Mission Failed", ""))
    cfg.debriefings = [
        DebriefEntry(classname="win", title=win[0], subtitle=f"{ep} - Operation {latin}",
                     description=win[1], picture_background="images\\versus.jpg"),
        DebriefEntry(classname="lose", title=lose[0], subtitle=f"{ep} - Operation {latin}",
                     description=lose[1], picture_background="images\\versus.jpg"),
    ]

    gone = {f.lower() for f in conv.task_flags}
    write_loader_files(target, cfg, conv, "Fuiba", True,
                       [(v, "0") for v in mission_flags(src) if v.lower() not in gone])

    # ---- initServer.sqf ----
    lines = ["// In case FHQ_playableUnits isn't init in time and cause script error", "playerList = [];"]
    for p in conv.players:
        if p["name"]:
            lines.append(f'if !(isNil "{p["name"]}") then {{playerList pushBack {p["name"]};}};')
    lines.append('publicVariable "playerList";')
    lines.append("")
    pctx = X.Ctx(where="gear pool")
    lines += gear_pool_sqf(pool, cache_target or "ammocache", not cache_target, pctx)
    rep.notes += pctx.notes
    (target / "initServer.sqf").write_text("\n".join(lines) + "\n", encoding="utf-8")

    # ---- images ----
    img = target / "images"
    img.mkdir(exist_ok=True)
    if (src / "overview.paa").exists():
        paa.paa_to_jpg(src / "overview.paa", img / "loadscreen.jpg")
    else:
        shutil.copyfile(payload.loadscreen_path(), img / "loadscreen.jpg")
        rep.notes.append("no overview.paa; using the default loadscreen")
    if (src / "versus.paa").exists():
        paa.paa_to_jpg(src / "versus.paa", img / "versus.jpg", size=(1024, 512))

    # ---- extra scripts (execVM'd by the mission) ----
    used_by = (src / "mission.sqm").read_text(encoding="latin-1").lower() + "".join(
        g.read_text(encoding="latin-1").lower() for g in src.glob("*.sqf"))
    for f in src.glob("*.sqf"):
        if f.name.lower() in ("init.sqf", "initjipcompatible.sqf", "briefing.sqf"):
            continue
        if f.name.lower() not in used_by.replace(f.read_text(encoding="latin-1").lower(), ""):
            rep.notes.append(f"{f.name}: not referenced by the mission (disabled in A2); not copied")
            continue
        ctx = X.Ctx(task_map=task_map, where=f.name)
        out = X.translate(f.read_text(encoding="latin-1"), ctx)
        (target / f.name).write_text(out.replace("; ", ";\n") + "\n", encoding="utf-8")
        rep.notes += ctx.notes
        rep.notes.append(f"{f.name}: copied and translated; check by hand")
    for f in src.iterdir():
        if f.suffix.lower() in (".sqs", ".fsm", ".ogg", ".wss"):
            rep.notes.append(f"{f.name}: not copied (A2-only file)")

    rep.counts_out["tasks"] = len(tasks)
    rep.counts_out["diary records"] = len(diary)
    return rep


# --------------------------------------------------------------------------
# report
# --------------------------------------------------------------------------
def write_report(reports: List[Report], missing: List[str], heading: Optional[str] = None,
                 report_file: Optional[str] = None, flagged: Optional[Dict[str, str]] = None,
                 classes_note: str = "(CUP or vanilla A3 addons only)."):
    heading = heading or f"{CAMP.label.replace(' Ep', '')} A2 -> A3 conversion report ({CAMP.world})"
    L = [f"# {heading}", "",
         "Converted with `scripts\\a2a3\\convert.py`. Every unit, vehicle and prop classname in the",
         f"output was checked against the CfgVehicles dump {classes_note}", "",
         "## Episodes", "", "| Ep | Source | Output |", "|---|---|---|"]
    for r in sorted(reports, key=lambda r: r.episode):
        L.append(f"| {r.episode} | {r.source} | {r.target} |")
    L += ["", "## Missing (find these later)", ""] + [f"- {m}" for m in missing]
    subs = collections.Counter()
    drops = collections.Counter()
    for r in reports:
        subs.update(r.substituted)
        drops.update(r.dropped)
    L += ["", "## Substitutions that are not like-for-like", ""]
    for k, why in sorted(dict(maps.FLAGGED, **(flagged or {})).items()):
        if any(s.startswith(k + " ") for s in subs):
            L.append(f"- `{k}`: {why}")
    L += ["", "## Dropped classes (all missions)", ""]
    for k, n in drops.most_common():
        L.append(f"- `{k}` x{n}")
    L += ["", "## Class substitutions (all missions)", ""]
    for k, n in sorted(subs.items()):
        L.append(f"- `{k}` x{n}")
    for r in sorted(reports, key=lambda r: r.episode):
        L += ["", f"## Ep {r.episode} - {r.source}", ""]
        keys = sorted(set(r.counts_in) | set(r.counts_out))
        L.append("| | A2 | A3 |")
        L.append("|---|---|---|")
        for k in keys:
            L.append(f"| {k} | {r.counts_in.get(k, '')} | {r.counts_out.get(k, '')} |")
        if r.dropped:
            L.append("")
            L.append("Dropped: " + ", ".join(f"`{k}` x{n}" for k, n in r.dropped.most_common()))
        uniq = list(dict.fromkeys(n for n in r.notes if "script classname" not in n))
        if uniq:
            L.append("")
            L.append("Review:")
            L += [f"- {n}" for n in uniq]
    (OUT / (report_file or CAMP.report)).write_text("\n".join(L) + "\n", encoding="utf-8")


# --------------------------------------------------------------------------
# one-off missions (not part of a campaign)
# --------------------------------------------------------------------------
@dataclass
class OneOff:
    key: str
    src: str                  # A2 folder
    world: str                # A3 worldName (output suffix)
    title: str                # "Humbug Thiefing"
    original_author: str
    briefing_kind: str        # "fhq_old" (FHQ_TT_addBriefing/addTasks arrays) or "diary"
    max_players: int
    summary: str
    win: str                  # A2 debriefing (End2 ...) used for the loader's "win"
    lose: str
    requires: str
    class_overrides: Dict[str, str] = field(default_factory=dict)
    flagged: Dict[str, str] = field(default_factory=dict)
    task_markers: Dict[str, str] = field(default_factory=dict)   # task id -> marker (none in A2)
    loadscreen: str = ""      # image in the A2 folder for the load screen

    @property
    def ported(self) -> bool:
        return self.original_author != "Phantom Six"

    @property
    def author(self) -> str:
        return self.original_author + (" (A3 port: Phantom Six)" if self.ported else "")


ONEOFFS = {
    "humbug": OneOff(
        key="humbug", src="co09_humbug_thiefing.zargabad", world="Zargabad", title="Humbug Thiefing",
        original_author="Phantom Six", briefing_kind="fhq_old", max_players=9,
        summary="A group of Taliban steal Humvees from an unsuspecting American base to attack their "
                "rivals' camp.",
        win="end2", lose="end3", requires="CBA_A3 and CUP (Terrains, Units, Vehicles, Weapons)",
        loadscreen="phantom.jpg"),
    "scud": OneOff(
        key="scud", src="co10_scud_confiscation.provinggrounds_pmc", world="ProvingGrounds_PMC",
        title="Scud Confiscation", original_author="Nouty", briefing_kind="diary", max_players=10,
        summary="Ambush a SCUD handover on the border: kill two insurgent commanders, bring one SCUD "
                "back to base and destroy the other.",
        win="end1", lose="end2",
        requires="CBA_A3, CUP (Terrains, Units, Vehicles, Weapons) and Cold War Rearmed III (SCUD launchers)",
        class_overrides={"MAZ_543_SCUD_TK_EP1": "cwr3_o_scud"},
        flagged={"MAZ_543_SCUD_TK_EP1": "SCUD launcher has no CUP model; using the Cold War Rearmed III "
                                        "Scud-B TEL (Soviet markings, it has no Takistani ones)"},
        task_markers={"task3": "site"}),
}


def strip_sqf_comments(text: str) -> str:
    """Remove // and /* */ comments outside string literals."""
    out, i, n = [], 0, len(text)
    while i < n:
        c = text[i]
        if c == '"':
            j = i + 1
            while j < n:
                if text[j] == '"':
                    if j + 1 < n and text[j + 1] == '"':
                        j += 2
                        continue
                    break
                j += 1
            out.append(text[i:j + 1])
            i = j + 1
        elif text.startswith("//", i):
            e = text.find("\n", i)
            i = n if e < 0 else e
        elif text.startswith("/*", i):
            e = text.find("*/", i + 2)
            i = n if e < 0 else e + 2
        else:
            out.append(c)
            i += 1
    return "".join(out)


_S = r'"((?:[^"]|"")*)"'


def marker_quotes(s: str) -> str:
    """<marker name="obj1"> -> <marker name='obj1'> (the loader's own style)."""
    return re.sub(r'<marker name="([^"]+)">', r"<marker name='\1'>", s)


def parse_fhq_old(path: Path):
    """Old FHQ TaskTracker: `[side, ["Title","Text"], ...] call FHQ_TT_addBriefing`
    and `[side, ["task1","text","title","wp", getmarkerpos "m"], ...] call FHQ_TT_addTasks`."""
    text = strip_sqf_comments(path.read_text(encoding="latin-1"))
    diary, tasks = [], []
    m = re.search(r"\[(.*?)\]\s*call\s+FHQ_TT_addBriefing", text, re.S | re.I)
    if m:
        for title, body in re.findall(r"\[\s*%s\s*,\s*%s\s*\]" % (_S, _S), m.group(1), re.S):
            diary.append(BriefingEntry(title=clean_text(title), description=marker_quotes(clean_text(body))))
        text = text[m.end():]
    m = re.search(r"\[(.*?)\]\s*call\s+FHQ_TT_addTasks", text, re.S | re.I)
    if m:
        rx = r"\[\s*%s\s*,\s*%s\s*,\s*%s\s*,\s*%s\s*(?:,\s*getmarkerpos\s+\"(\w+)\")?[^\]]*\]" % (_S, _S, _S, _S)
        for tid, desc, title, wp, marker in re.findall(rx, m.group(1), re.S | re.I):
            tasks.append(TaskEntry(name=tid, description=marker_quotes(clean_text(desc)), title=clean_text(title),
                                   waypoint_text=clean_text(wp), marker=marker, state="created", task_type=""))
    task_map = {t.name.lower(): t.name for t in tasks}
    return diary, tasks, task_map


def bool_flags(src: Path) -> List[str]:
    """Global variables the mission sets to true/false (trigger conditions read them)."""
    text = (src / "mission.sqm").read_text(encoding="latin-1").replace('""', '"')
    names = re.findall(r"(?<![\w=!<>])([A-Za-z]\w*)\s*=(?!=)\s*(?:true|false)\b", text, re.I)
    return sorted(set(names), key=str.lower)


def convert_oneoff(spec: OneOff, reports: List[Report]) -> Report:
    src = ROOT / spec.src
    base = spec.src.split(".")[0]
    target = OUT / f"{base}.{spec.world}"
    rep = Report(episode=spec.key, source=src.name, target=target.name)
    reports.append(rep)
    if target.exists():
        shutil.rmtree(target)
    target.mkdir(parents=True)

    if spec.briefing_kind == "fhq_old":
        diary, tasks, task_map = parse_fhq_old(src / "briefing.sqf")
    else:
        diary, tasks, task_map, _recv = parse_briefing(src / "briefing.sqf", rep)
        diary.reverse()  # A2 lists the last diary record first: back to reading order
    for t in tasks:
        if not t.marker and t.name in spec.task_markers:
            t.marker = spec.task_markers[t.name]
            rep.notes.append(f"task {t.name}: no destination in A2; pointed at marker '{t.marker}'")
    debrief = parse_debriefing(src / "briefing.html")
    debrief = {k: (t, re.sub(r"<![^>]*>", "", b).strip()) for k, (t, b) in debrief.items()}
    a2 = a2sqm.load(src / "mission.sqm")
    intel = a2["Mission"].get("Intel", {})
    overview = f"{spec.title}. {spec.summary}"

    endings = {spec.win: "win", spec.lose: "lose"}
    conv = Converter(a2, rep, task_map, base, overrides=spec.class_overrides, script_root=src,
                     author=spec.author, want_cache=False, endings=endings)
    sqm_text = conv.build(overview, spec.max_players, None)
    (target / "mission.sqm").write_text(sqm_text, encoding="utf-8", newline="")

    have = {str(mk.get("name", "")).lower() for mk in a2sqm.items(a2["Mission"].get("Markers"))}
    for t in tasks:
        if t.marker and t.marker.lower() not in have:
            rep.notes.append(f"task {t.name}: destination marker '{t.marker}' is not in the mission; removed")
            t.marker = ""

    cfg = MissionConfig(mission_dir=str(target))
    ms = cfg.mission
    ms.author = spec.author
    ms.on_load_name = spec.title
    ms.on_load_mission = spec.summary
    ms.overview_text = overview
    ms.year, ms.month, ms.day = int(intel.get("year", 2009)), int(intel.get("month", 6)), int(intel.get("day", 7))
    ms.hour, ms.minute = int(intel.get("hour", 12)), int(intel.get("minute", 0))
    ms.min_players, ms.max_players = 1, spec.max_players
    cfg.description.init_ace = True
    cfg.description.init_zeus = True
    cfg.description.infotext = "\n".join(spec.title.split(" ", 1))
    notes = [f"Original mission: {src.name} by {spec.original_author} (Arma 2: Operation Arrowhead)."]
    notes.append(("Arma 3 port by Phantom Six. " if spec.ported else "Arma 3 port. ")
                 + f"Requires {spec.requires}; ACE3 optional.")
    cfg.briefings = diary + [BriefingEntry(title="Notes", description="<br/>".join(notes))]
    cfg.tasks = tasks
    win = debrief.get(spec.win, ("Mission Accomplished", ""))
    lose = debrief.get(spec.lose, ("Mission Failed", ""))
    pic = "images\\loadscreen.jpg"
    cfg.debriefings = [
        DebriefEntry(classname="win", title=win[0], subtitle=spec.title, description=win[1],
                     picture_background=pic),
        DebriefEntry(classname="lose", title=lose[0], subtitle=spec.title, description=lose[1],
                     picture_background=pic),
    ]
    gone = {f.lower() for f in conv.task_flags}
    flags = [(v, "false") for v in bool_flags(src) if v.lower() not in gone]
    write_loader_files(target, cfg, conv, spec.original_author, spec.ported, flags)

    lines = ["// In case FHQ_playableUnits isn't init in time and cause script error", "playerList = [];"]
    for p in conv.players:
        if p["name"]:
            lines.append(f'if !(isNil "{p["name"]}") then {{playerList pushBack {p["name"]};}};')
    lines.append('publicVariable "playerList";')
    (target / "initServer.sqf").write_text("\n".join(lines) + "\n", encoding="utf-8")

    img = target / "images"
    img.mkdir(exist_ok=True)
    if spec.loadscreen and (src / spec.loadscreen).exists():
        shutil.copyfile(src / spec.loadscreen, img / "loadscreen.jpg")
    else:
        shutil.copyfile(payload.loadscreen_path(), img / "loadscreen.jpg")
        rep.notes.append("no load screen image in the original; using the default loadscreen")

    # files of the original that are not carried over
    replaced = {"init.sqf": "loader init.sqf", "briefing.sqf": "loader briefing (scripts\\briefing.sqf)",
                "fhqtt.sqf": "loader's FHQ TaskTracker functions",
                "scripts\\infotext.sqf": "loader infotext (scripts\\infotext.sqf)"}
    for f in sorted(src.rglob("*")):
        rel = str(f.relative_to(src))
        if f.is_dir() or f.suffix.lower() not in (".sqf", ".sqs", ".fsm", ".hpp", ".h"):
            continue
        if rel.lower() in conv.inlined:
            continue
        why = replaced.get(rel.lower())
        rep.notes.append(f"{rel}: not copied" + (f" (replaced by the {why})" if why else " (check by hand)"))

    rep.counts_out["tasks"] = len(tasks)
    rep.counts_out["diary records"] = len(diary)
    return rep


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--only", help="episode number(s), comma separated")
    ap.add_argument("--campaign", choices=sorted(CAMPAIGNS), default="versus",
                    help="versus = Chernarus (default), versus2 = Thirsk")
    ap.add_argument("--oneoff", help="one-off mission(s), comma separated, or 'all': " + ", ".join(ONEOFFS))
    args = ap.parse_args()
    if args.oneoff:
        keys = list(ONEOFFS) if args.oneoff == "all" else [k.strip() for k in args.oneoff.split(",")]
        OUT.mkdir(exist_ok=True)
        reports: List[Report] = []
        flagged: Dict[str, str] = {}
        for k in keys:
            spec = ONEOFFS[k]
            flagged.update(spec.flagged)
            rep = convert_oneoff(spec, reports)
            print(f"{k} {rep.source} -> {rep.target}: " +
                  ", ".join(f"{n} {rep.counts_out[n]}/{rep.counts_in.get(n, '-')}" for n in sorted(rep.counts_out)))
        write_report(reports, [], heading="One-off missions A2 -> A3 conversion report",
                     report_file="CONVERSION_REPORT_oneoffs.md", flagged=flagged,
                     classes_note="(CUP or vanilla A3 addons only, plus the CWR3 Scud TEL).")
        return
    global CAMP
    CAMP = CAMPAIGNS[args.campaign]
    only = {int(x) for x in args.only.split(",")} if args.only else None
    eps = episodes()
    OUT.mkdir(exist_ok=True)
    reports: List[Report] = []
    missing = []
    for folder_lo, (nn, desc) in sorted(eps.items(), key=lambda kv: kv[1][0]):
        src = next((p for p in ROOT.iterdir() if p.name.lower() == folder_lo), None)
        if src is None:
            missing.append(f"ep{nn:02d} {folder_lo}: folder not found")
            continue
        if not (src / "mission.sqm").exists():
            missing.append(f"ep{nn:02d} {src.name}: no mission.sqm (only a stale backup)")
            continue
        if only and nn not in only:
            continue
        rep = convert_mission(src, nn, desc, reports)
        print(f"ep{nn:02d} {src.name} -> {rep.target}: " +
              ", ".join(f"{k} {rep.counts_out[k]}/{rep.counts_in.get(k, '-')}" for k in sorted(rep.counts_out)))
    write_report(reports, missing)


if __name__ == "__main__":
    main()
