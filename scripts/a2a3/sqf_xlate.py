"""Translate Arma 2 SQF snippets (inits, trigger/waypoint code, scripts) to the
Arma 3 port's conventions.

- per-player task variables (task2a..task2e) -> one FHQ TaskTracker call
- ObjStatus / activateKey / forceEnd removed (endings are handled by triggers)
- gear commands remapped to verified CUP/A3 classes; magazines resolved at
  runtime by PHT6V_fnc_addMag; ACE2 items routed to ACE3 via PHT6V_fnc_addItem
- A2 unit/vehicle classnames inside string literals remapped
Everything that was dropped or looks A2-specific is reported in `notes`.
"""
from __future__ import annotations

import re
from dataclasses import dataclass, field
from typing import Dict, List, Optional

import maps


@dataclass
class Ctx:
    task_map: Dict[str, str] = field(default_factory=dict)   # lower(var) -> FHQ id
    notes: List[str] = field(default_factory=list)            # report lines
    where: str = ""
    # lower(A2 ending, e.g. "end1") -> loader debriefing class ("win"/"lose");
    # empty: endMission calls are left alone
    endings: Dict[str, str] = field(default_factory=dict)

    def note(self, msg: str) -> None:
        self.notes.append(f"{self.where}: {msg}" if self.where else msg)


# --------------------------------------------------------------------------
# statement splitting
# --------------------------------------------------------------------------
def split_statements(code: str) -> List[str]:
    """Split on top-level ';' (outside strings and brackets)."""
    out, buf, depth, i, n = [], [], 0, 0, len(code)
    while i < n:
        c = code[i]
        if c in "\"'":
            j = i + 1
            while j < n:
                if code[j] == c:
                    if j + 1 < n and code[j + 1] == c:  # doubled quote escape
                        j += 2
                        continue
                    break
                j += 1
            buf.append(code[i:j + 1])
            i = j + 1
            continue
        if c in "{[(":
            depth += 1
        elif c in "}])":
            depth -= 1
        if c == ";" and depth == 0:
            out.append("".join(buf))
            buf = []
        else:
            buf.append(c)
        i += 1
    tail = "".join(buf)
    if tail.strip():
        out.append(tail)
    return [s.strip() for s in out if s.strip()]


def join(stmts: List[str]) -> str:
    return "; ".join(stmts) + (";" if stmts else "")


def q(s: str) -> str:
    """SQF string literal."""
    return '"' + s.replace('"', '""') + '"'


# --------------------------------------------------------------------------
# gear
# --------------------------------------------------------------------------
_RE_ADD = re.compile(r'^(\w+)\s+(addweapon|addmagazine|additem)\s*(?:"([^"]+)"|\[\s*"([^"]+)"\s*,\s*\d+\s*\])$', re.I)
_RE_ADD_FOREACH = re.compile(
    r'^\{\s*(\w+)\s+(addweapon|addmagazine)\s+"([^"]+)"\s*;?\s*\}\s*foreach\s*\[([^\]]*)\]$', re.I)
_RE_CARGO = re.compile(
    r'^(\w+)\s+(addweaponcargo|addmagazinecargo|addweaponcargoglobal|addmagazinecargoglobal)'
    r'\s*\[\s*"([^"]+)"\s*,\s*(\d+)\s*\]$', re.I)
_RE_CLEAR = re.compile(r'^(clearweaponcargo|clearmagazinecargo|clearweaponcargoglobal|'
                       r'clearmagazinecargoglobal|clearitemcargo|clearbackpackcargo)\s+(\w+)$', re.I)
_RE_REMOVE = re.compile(r'^(removeallweapons|removeallitems|removebackpack)\s+(\w+)$', re.I)
_RE_REMOVE_ONE = re.compile(r'^(\w+)\s+(removemagazine|removeweapon)\s+"([^"]+)"$', re.I)
_RE_CLEAR_BAG = re.compile(r'^clearmagazinecargo(?:global)?\s*\(\s*unitbackpack\s+(\w+)\s*\)$', re.I)
_REMOVE_CMD = {"removeallweapons": "removeAllWeapons", "removeallitems": "removeAllItems",
               "removebackpack": "removeBackpack"}


def _mag_stmts(target: str, a2: str, count: int, cargo: bool, ctx: Ctx) -> List[str]:
    lo = a2.lower()
    if lo not in maps.MAGAZINES_CI:
        ctx.note(f"magazine {a2} has no mapping; dropped")
        return []
    spec = maps.MAGAZINES_CI[lo]
    if spec is None:
        ctx.note(f"magazine {a2} has no Arma 3 equivalent; dropped")
        return []
    cg = ", true" if cargo else ""
    if isinstance(spec, tuple):
        weapon, muzzle, hint = spec
        return [f"[{target}, {q(weapon)}, {q(muzzle)}, {q(hint)}, {count}{cg}] call PHT6V_fnc_addMag"]
    if spec == "-":
        return []  # rocket of a disposable launcher: it comes loaded
    kind, cls = spec[0], spec[1:]
    if kind == "=":
        if cargo:
            return [f"{target} addMagazineCargoGlobal [{q(cls)}, {count}]"]
        return [f"{target} addMagazines [{q(cls)}, {count}]"]
    if kind == "%":
        ace, fallback = maps.ACE_ITEMS_CI[cls.lower()]
        if not ace:
            return []
        return [f"[{target}, {q(ace)}, {count}, {q(fallback or '')}{cg}] call PHT6V_fnc_addItem"]
    if kind == "@":
        return [f"[{target}, {q(cls)}, {count}, \"\"{cg}] call PHT6V_fnc_addItem"]
    raise ValueError(spec)


def _weapon_stmts(target: str, a2: str, count: int, cargo: bool, ctx: Ctx) -> List[str]:
    lo = a2.lower()
    if lo in maps.ACE_ITEMS_CI:
        ace, fallback = maps.ACE_ITEMS_CI[lo]
        if not ace:
            return []
        cg = ", true" if cargo else ""
        return [f"[{target}, {q(ace)}, {count}, {q(fallback or '')}{cg}] call PHT6V_fnc_addItem"]
    if lo == "ir_strobe_marker":
        return _mag_stmts(target, a2, count, cargo, ctx)
    if lo in maps.GLASSES_CI:
        # ACE2 glasses were "weapons"; in A3 they are goggles (one worn, extras as items)
        g = maps.GLASSES_CI[lo]
        if cargo:
            return [f"{target} addItemCargoGlobal [{q(g)}, {count}]"]
        return [f"{target} addGoggles {q(g)}"]
    if lo in maps.BACKPACKS_CI:
        # ACE2 crew-served parts were "weapons"; in A3 they are backpacks
        bag = maps.BACKPACKS_CI[lo]
        if cargo:
            return [f"{target} addBackpackCargoGlobal [{q(bag)}, {count}]"]
        return [f"{target} addBackpack {q(bag)}"]
    if lo not in maps.WEAPONS_CI:
        ctx.note(f"weapon/item {a2} has no mapping; dropped")
        return []
    cls = maps.WEAPONS_CI[lo]
    if cls is None:
        ctx.note(f"weapon/item {a2} has no Arma 3 equivalent; dropped")
        return []
    attachments: List[str] = []
    if isinstance(cls, tuple):
        cls, attachments = cls
    if cargo:
        cmd = "addItemCargoGlobal" if cls in maps.LINK_ITEMS else "addWeaponCargoGlobal"
        return [f"{target} {cmd} [{q(cls)}, {count}]"] + \
               [f"{target} addItemCargoGlobal [{q(a)}, {count}]" for a in attachments]
    out = []
    for _ in range(count):
        out.append(f"{target} {'linkItem' if cls in maps.LINK_ITEMS else 'addWeapon'} {q(cls)}")
    out += [f"{target} addPrimaryWeaponItem {q(a)}" for a in attachments]
    return out


def _aggregate(adds):
    """Merge consecutive identical (kind, target, class) adds into counts."""
    merged = []
    for kind, target, cls, cnt in adds:
        if merged and tuple(merged[-1][:3]) == (kind, target, cls.lower()):
            merged[-1][3] += cnt
        else:
            merged.append([kind, target, cls.lower(), cnt, cls])
    return merged


def gear_block(stmts: List[str], ctx: Ctx):
    """Pull gear statements out of a statement list.

    Returns (kept_statements_with_placeholders, unit_gear, cargo_gear) where the
    placeholders "\0UNIT" / "\0CARGO" mark where the generated blocks go.
    """
    kept, unit_adds, cargo_adds, unit_pre, cargo_pre = [], [], [], [], []
    for s in stmts:
        m = _RE_ADD.match(s)
        m2 = _RE_ADD_FOREACH.match(s)
        m3 = _RE_CARGO.match(s)
        m4 = _RE_CLEAR.match(s)
        m5 = _RE_REMOVE.match(s)
        if m:
            target, cmd, cls, cls_arr = m.groups()
            cls = cls or cls_arr  # A2 "addMagazine [mag, ammo]": one magazine
            unit_adds.append(("w" if cmd.lower() != "addmagazine" else "m", target, cls, 1))
        elif m2:
            target, cmd, cls, lst = m2.groups()
            n = len([x for x in lst.split(",") if x.strip()])
            unit_adds.append(("w" if cmd.lower() == "addweapon" else "m", target, cls, n))
        elif m3:
            target, cmd, cls, n = m3.groups()
            cargo_adds.append(("w" if "weapon" in cmd.lower() else "m", target, cls, int(n)))
        elif m4:
            cmd, target = m4.groups()
            base = re.sub("global$", "", cmd, flags=re.I)
            fixed = {"clearweaponcargo": "clearWeaponCargoGlobal",
                     "clearmagazinecargo": "clearMagazineCargoGlobal",
                     "clearitemcargo": "clearItemCargoGlobal",
                     "clearbackpackcargo": "clearBackpackCargoGlobal"}[base.lower()]
            cargo_pre.append(f"{fixed} {target}")
        elif m5:
            cmd, target = m5.groups()
            unit_pre.append(f"{_REMOVE_CMD[cmd.lower()]} {target}")
        else:
            kept.append(s)
            continue
        if unit_adds or unit_pre:
            if "\0UNIT" not in kept:
                kept.append("\0UNIT")
        if cargo_adds or cargo_pre:
            if "\0CARGO" not in kept:
                kept.append("\0CARGO")

    unit_out = list(unit_pre)
    for kind, target, _lo, cnt, cls in _aggregate(unit_adds):
        f = _mag_stmts if kind == "m" else _weapon_stmts
        unit_out += f(target, cls, cnt, False, ctx)
    cargo_out = list(cargo_pre)
    for kind, target, _lo, cnt, cls in _aggregate(cargo_adds):
        f = _mag_stmts if kind == "m" else _weapon_stmts
        cargo_out += f(target, cls, cnt, True, ctx)
    return kept, unit_out, cargo_out


# --------------------------------------------------------------------------
# generic translation
# --------------------------------------------------------------------------
_RE_TASKSTATE = re.compile(r'^(\w+)\s+settaskstate\s+"(\w+)"$', re.I)
# old FHQ TaskTracker (fhqtt.sqf in the mission folder)
_RE_FHQ_OLD = re.compile(r'^\[\s*"(\w+)"\s*,\s*"(\w+)"\s*\]\s*call\s+FHQ_TT_setTaskState$', re.I)
_RE_ENDMISSION = re.compile(r'\bendmission\s+"(\w+)"', re.I)


def _fhq_old(s: str, ctx: "Ctx") -> Optional[str]:
    m = _RE_FHQ_OLD.match(s)
    if not m:
        return None
    tid, state = m.group(1), m.group(2).lower()
    return f'["{tid}", "{_STATE.get(state, state)}"] call FHQ_fnc_ttSetTaskState'


def _endings(s: str, ctx: "Ctx") -> str:
    """endMission "END1" -> the loader's debriefing class, on this machine
    (trigger code runs everywhere, like the A2 original)."""
    if not ctx.endings:
        return s

    def sub(m):
        cls = ctx.endings.get(m.group(1).lower())
        if not cls:
            ctx.note(f'endMission "{m.group(1)}" has no ending mapped; left as is')
            return m.group(0)
        return f'["{cls}"{", false" if cls != "win" else ""}] call BIS_fnc_endMission'
    return _RE_ENDMISSION.sub(sub, s)
_RE_OBJSTATUS = re.compile(r'^"[^"]*"\s+objstatus\s+"[^"]*"$', re.I)
_RE_ACTKEY = re.compile(r'^activatekey\s+"[^"]*"$', re.I)
_RE_STRING = re.compile(r'"((?:[^"]|"")*)"')
_SUSPECT = re.compile(r'\b(say|say2D|say3D|playMusic|playSound|setVehicleInit|processInitCommands|'
                      r'exec|ace_\w+|BIS_\w+|createUnit|setObjectTexture|selectPlayer|'
                      r'enableRadio|setFriend|taskState|ObjStatus)\b', re.I)
# functions the suspect check matches that work the same in Arma 3
_A3_SAFE = {"bis_fnc_endmission", "bis_fnc_taskpatrol"}
_STATE = {"succeeded": "succeeded", "failed": "failed", "canceled": "canceled",
          "created": "created", "assigned": "assigned"}


def remap_strings(code: str, ctx: Ctx) -> str:
    def sub(m):
        s = m.group(1)
        lo = s.lower()
        new = maps.UNITS_CI.get(lo, maps.VEHICLES_CI.get(lo, s))
        if new is None:
            ctx.note(f'classname "{s}" in script has no Arma 3 equivalent (left as is)')
            return m.group(0)
        if new != s:
            ctx.note(f'script classname "{s}" -> "{new}"')
        return '"' + new + '"'
    return _RE_STRING.sub(sub, code)


def _bare_array(s: str) -> bool:
    """True if the statement is just `[ ... ]`: the first bracket closes at the end."""
    s = _RE_STRING.sub('""', s.strip())
    if not s.startswith("["):
        return False
    depth = 0
    for i, ch in enumerate(s):
        depth += ch == "["
        depth -= ch == "]"
        if depth == 0:
            return i == len(s) - 1
    return False


def _prepass(code: str, ctx: Ctx, drop_force_end: bool = True) -> List[str]:
    """Task states, ObjStatus and other A2-only statements, before gear handling."""
    stmts = split_statements(code)
    out: List[str] = []
    done_tasks = set()
    for s in stmts:
        m = _RE_TASKSTATE.match(s)
        if m:
            var, state = m.group(1).lower(), m.group(2).lower()
            tid = ctx.task_map.get(var)
            if not tid:
                ctx.note(f"task variable {m.group(1)} not found in briefing; statement dropped")
                continue
            key = (tid, state)
            if key not in done_tasks:
                done_tasks.add(key)
                out.append(f'["{tid}", "{_STATE.get(state, state)}"] call FHQ_fnc_ttSetTaskState')
            continue
        fhq = _fhq_old(s, ctx)
        if fhq:
            out.append(fhq)
            continue
        if _RE_OBJSTATUS.match(s) or _RE_ACTKEY.match(s):
            continue
        if _bare_array(s):
            continue
        if s.lower() == "forceend":
            if not drop_force_end:
                ctx.note("forceEnd outside an end trigger; removed")
            continue
        out.append(_endings(s, ctx))
    return out


@dataclass
class EdenGear:
    """Gear of one init, as data for an Eden loadout / equipment storage."""
    code: str = ""                                    # what is left of the init
    unit_ops: List[tuple] = field(default_factory=list)
    cargo_ops: List[tuple] = field(default_factory=list)
    ace_unit: List[tuple] = field(default_factory=list)    # (ace class, count, vanilla fallback or "", is_mag)
    ace_cargo: List[tuple] = field(default_factory=list)   # (ace class, count, is_mag)


def _mag_ops(a2: str, count: int, cargo: bool, ctx: Ctx, g: EdenGear) -> List[tuple]:
    import a3cfg
    lo = a2.lower()
    if lo not in maps.MAGAZINES_CI:
        ctx.note(f"magazine {a2} has no mapping; dropped")
        return []
    spec = maps.MAGAZINES_CI[lo]
    if spec is None:
        ctx.note(f"magazine {a2} has no Arma 3 equivalent; dropped")
        return []
    if isinstance(spec, tuple):
        weapon, muzzle, hint = spec
        mag = a3cfg.resolve_mag(weapon, muzzle, hint)
        if not mag:
            ctx.note(f"magazine {a2}: no magazine found for {weapon} {muzzle} {hint}; dropped")
            return []
        return [("cargo", "magazines", mag, count)] if cargo else [("mag", mag, count)]
    if spec == "-":
        return []  # rocket of a disposable launcher: it comes loaded
    kind, cls = spec[0], spec[1:]
    if kind == "=":
        return [("cargo", "magazines", cls, count)] if cargo else [("mag", cls, count)]
    if kind == "%":
        ace, fallback = maps.ACE_ITEMS_CI[cls.lower()]
        return _ace_ops(ace, fallback, count, cargo, g)
    if kind == "@":
        return _ace_ops(cls, None, count, cargo, g, is_mag=True)  # "@" entries are ACE3 magazines
    raise ValueError(spec)


def _ace_ops(ace: Optional[str], fallback: Optional[str], count: int, cargo: bool, g: EdenGear,
             is_mag: bool = False) -> List[tuple]:
    """ACE item: the ACE class goes to init.sqf; the loadout/storage gets the vanilla fallback."""
    if not ace:
        return []
    if cargo:
        g.ace_cargo.append((ace, count, is_mag))
        return [("cargo", "items", fallback, count)] if fallback else []
    g.ace_unit.append((ace, count, fallback or "", is_mag))
    return [("gear", fallback, min(count, 2), [])] if fallback else []


def _weapon_ops(a2: str, count: int, cargo: bool, ctx: Ctx, g: EdenGear) -> List[tuple]:
    lo = a2.lower()
    if lo in maps.ACE_ITEMS_CI:
        ace, fallback = maps.ACE_ITEMS_CI[lo]
        return _ace_ops(ace, fallback, count, cargo, g)
    if lo == "ir_strobe_marker":
        return _mag_ops(a2, count, cargo, ctx, g)
    if lo in maps.GLASSES_CI:
        gl = maps.GLASSES_CI[lo]
        return [("cargo", "items", gl, count)] if cargo else [("goggles", gl)]
    if lo in maps.BACKPACKS_CI:
        bag = maps.BACKPACKS_CI[lo]
        return [("cargo", "backpacks", bag, count)] if cargo else [("backpack", bag)]
    if lo not in maps.WEAPONS_CI:
        ctx.note(f"weapon/item {a2} has no mapping; dropped")
        return []
    cls = maps.WEAPONS_CI[lo]
    if cls is None:
        ctx.note(f"weapon/item {a2} has no Arma 3 equivalent; dropped")
        return []
    attachments: List[str] = []
    if isinstance(cls, tuple):
        cls, attachments = cls
    if cargo:
        key = "items" if cls in maps.LINK_ITEMS else "weapons"
        return [("cargo", key, cls, count)] + [("cargo", "items", a, count) for a in attachments]
    return [("gear", cls, count, list(attachments))]


_CLEAR_KEY = {"clearweaponcargo": "weapons", "clearmagazinecargo": "magazines",
              "clearitemcargo": "items", "clearbackpackcargo": "backpacks"}


def _remove_op(cmd: str, a2: str, ctx: Ctx) -> List[tuple]:
    """removeMagazine / removeWeapon of one A2 class -> loadout op."""
    import a3cfg
    lo = a2.lower()
    if cmd.lower() == "removeweapon":
        cls = maps.WEAPONS_CI.get(lo)
        if isinstance(cls, tuple):
            cls = cls[0]
        if not cls:
            ctx.note(f"removeWeapon {a2}: no mapping; dropped")
            return []
        return [("removeWeapon", cls, a2)]
    names = list(maps.REMOVE_MAGS.get(a2, []))
    spec = maps.MAGAZINES_CI.get(lo)
    if isinstance(spec, tuple):
        names += a3cfg.compatible_mags(spec[0], spec[1])
    elif isinstance(spec, str) and spec[0] == "=":
        names.append(spec[1:])
    if not names:
        ctx.note(f"removeMagazine {a2}: no mapping; dropped")
        return []
    return [("removeMag", names, 1, a2)]


def translate_eden(code: str, ctx: Ctx, unit: bool = True, target: str = "this",
                   box: bool = False) -> EdenGear:
    """Unit/vehicle init for an Eden object: gear on `target` becomes data
    (loadout for a unit, equipment storage for cargo); everything else stays as
    code. On a vehicle (unit=False) addWeapon/addMagazine are vehicle weapons:
    they stay as code; on a crate (box=True) they are cargo."""
    g = EdenGear()
    if not code or not code.strip():
        return g
    kept: List[str] = []
    unit_adds, cargo_adds = [], []  # (kind, cls, count) runs, merged like _aggregate

    def flush():
        for kind, _lo, cnt, cls in _merge_runs(unit_adds):
            f = _mag_ops if kind == "m" else _weapon_ops
            g.unit_ops += f(cls, cnt, False, ctx, g)
        for kind, _lo, cnt, cls in _merge_runs(cargo_adds):
            f = _mag_ops if kind == "m" else _weapon_ops
            g.cargo_ops += f(cls, cnt, True, ctx, g)
        unit_adds.clear()
        cargo_adds.clear()

    def mine(t: str) -> bool:
        return t.lower() == target.lower()

    for s in _prepass(code, ctx):
        m = _RE_ADD.match(s) if unit or box else None
        m2 = _RE_ADD_FOREACH.match(s) if unit or box else None
        m3 = _RE_CARGO.match(s)
        m4 = _RE_CLEAR.match(s)
        m5 = _RE_REMOVE.match(s) if unit else None
        m6 = _RE_REMOVE_ONE.match(s) if unit else None
        m7 = _RE_CLEAR_BAG.match(s) if unit else None
        if m6 and mine(m6.group(1)):
            flush()
            g.unit_ops += _remove_op(m6.group(2), m6.group(3), ctx)
            continue
        if m7 and mine(m7.group(1)):
            flush()
            g.unit_ops.append(("clearBackpackMags",))
            continue
        if box and m and mine(m.group(1)):
            _t, cmd, cls, cls_arr = m.groups()
            cargo_adds.append(("w" if cmd.lower() != "addmagazine" else "m", cls or cls_arr, 1))
        elif box and m2 and mine(m2.group(1)):
            _t, cmd, cls, lst = m2.groups()
            n = len([x for x in lst.split(",") if x.strip()])
            cargo_adds.append(("w" if cmd.lower() == "addweapon" else "m", cls, n))
        elif m and mine(m.group(1)):
            _t, cmd, cls, cls_arr = m.groups()
            unit_adds.append(("w" if cmd.lower() != "addmagazine" else "m", cls or cls_arr, 1))
        elif m2 and mine(m2.group(1)):
            _t, cmd, cls, lst = m2.groups()
            n = len([x for x in lst.split(",") if x.strip()])
            unit_adds.append(("w" if cmd.lower() == "addweapon" else "m", cls, n))
        elif m3 and mine(m3.group(1)):
            _t, cmd, cls, n = m3.groups()
            cargo_adds.append(("w" if "weapon" in cmd.lower() else "m", cls, int(n)))
        elif m4 and mine(m4.group(2)):
            flush()
            base = re.sub("global$", "", m4.group(1), flags=re.I).lower()
            g.cargo_ops.append(("clear", _CLEAR_KEY[base]))
        elif m5 and mine(m5.group(2)):
            flush()
            g.unit_ops.append((_REMOVE_CMD[m5.group(1).lower()],))
        else:
            kept.append(s)
    flush()
    # gear on other objects (rare): keep it as locality-safe code
    rest = translate(join(kept), ctx, gear="init") if kept else ""
    g.code = rest
    return g


def _merge_runs(adds):
    merged = []
    for kind, cls, cnt in adds:
        if merged and (merged[-1][0], merged[-1][1]) == (kind, cls.lower()):
            merged[-1][2] += cnt
        else:
            merged.append([kind, cls.lower(), cnt, cls])
    return merged


def translate(code: str, ctx: Ctx, gear: str = "none", self_name: str = "this",
              drop_force_end: bool = True) -> str:
    """Translate one code string.

    gear: "none"  - leave gear commands alone (rare outside inits)
          "init"  - unit/vehicle init: gear wrapped for locality
    """
    if not code or not code.strip():
        return ""
    stmts = split_statements(code)
    out: List[str] = []
    done_tasks = set()
    for s in stmts:
        m = _RE_TASKSTATE.match(s)
        if m:
            var, state = m.group(1).lower(), m.group(2).lower()
            tid = ctx.task_map.get(var)
            if not tid:
                ctx.note(f"task variable {m.group(1)} not found in briefing; statement dropped")
                continue
            key = (tid, state)
            if key not in done_tasks:
                done_tasks.add(key)
                out.append(f'["{tid}", "{_STATE.get(state, state)}"] call FHQ_fnc_ttSetTaskState')
            continue
        fhq = _fhq_old(s, ctx)
        if fhq:
            out.append(fhq)
            continue
        if _RE_OBJSTATUS.match(s) or _RE_ACTKEY.match(s):
            continue
        if _bare_array(s):
            continue  # an array literal on its own does nothing (A2 leftovers)
        if s.lower() == "forceend":
            if not drop_force_end:
                ctx.note("forceEnd outside an end trigger; removed")
            continue
        out.append(_endings(s, ctx))

    plain: List[str] = []  # statements not rewritten as gear: the only ones worth flagging
    if gear == "init":
        kept, unit_gear, cargo_gear = gear_block(out, ctx)
        plain = [s for s in kept if not s.startswith("\0")]
        out = []
        for s in kept:
            if s == "\0UNIT":
                if unit_gear:
                    out.append("if (local this) then {" + join(unit_gear) + "}")
            elif s == "\0CARGO":
                if cargo_gear:
                    out.append("if (isServer) then {" + join(cargo_gear) + "}")
            else:
                out.append(s)
    else:
        # gear commands outside inits (triggers, scripts): remap class names only
        fixed = []
        for s in out:
            kept, unit_gear, cargo_gear = gear_block([s], ctx)
            if unit_gear or cargo_gear:
                fixed += unit_gear + ([("if (isServer) then {" + join(cargo_gear) + "}")] if cargo_gear else [])
            else:
                fixed.append(s)
                plain.append(s)
        out = fixed

    result = join(out)
    result = remap_strings(result, ctx)
    flagged = set()
    for s in plain:
        for m in _SUSPECT.finditer(_RE_STRING.sub('""', s)):
            if m.group(0).lower() in _A3_SAFE:
                continue
            if m.group(0).lower() not in flagged:
                flagged.add(m.group(0).lower())
                ctx.note(f"check A2-specific code: '{m.group(0)}' in: {s[:160]}")
    return result


def wrap_moves(code: str) -> str:
    """moveIn* in an init must not re-run for JIP players: guard by locality+time."""
    stmts = split_statements(code)
    out = []
    for s in stmts:
        if re.match(r"^this\s+movein(driver|cargo|gunner|commander|turret|any)\b", s, re.I):
            out.append("if (local this && {time < 10}) then {" + s + "}")
        else:
            out.append(s)
    return join(out)
