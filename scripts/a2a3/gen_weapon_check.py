"""Write weapon_check.sqf: an in-game check that every weapon, item and
magazine class the port can emit exists (run from the debug console with
CBA + CUP loaded, optionally ACE).

    py -3 scripts\\a2a3\\gen_weapon_check.py
"""
from __future__ import annotations

import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import maps  # noqa: E402


def main():
    weapons = set()
    for w in maps.WEAPONS.values():
        if isinstance(w, tuple):
            weapons |= {w[0], *w[1]}
        elif w:
            weapons.add(w)
    weapons = sorted(weapons)
    bags = sorted(set(maps.BACKPACKS.values()) | maps.ANIMALS)  # CfgVehicles
    glasses = sorted(set(maps.GLASSES.values()))
    weapons += sorted(maps.LINK_ITEMS)
    weapons += sorted({fb for _, fb in maps.ACE_ITEMS.values() if fb})
    ref = sorted({v[0] for v in maps.MAGAZINES.values() if isinstance(v, tuple)})
    ace = sorted({a for a, _ in maps.ACE_ITEMS.values() if a} |
                 {v[1:] for v in maps.MAGAZINES.values() if isinstance(v, str) and v[0] == "@"})
    mags = maps.VANILLA_MAGS

    def arr(xs):
        return "[\n\t" + ",\n\t".join(f'"{x}"' for x in xs) + "\n]"

    sqf = f"""// Versus A2->A3 port: class check. Paste into the debug console (local exec).
// Lists every missing class in the RPT and a hint; ACE classes only matter with ACE loaded.
private _missing = [];
{{
\tif !(isClass (configFile >> "CfgWeapons" >> _x)) then {{_missing pushBack ("CfgWeapons " + _x)}};
}} forEach ({arr(sorted(set(weapons + ref)))});
{{
\tif !(isClass (configFile >> "CfgMagazines" >> _x)) then {{_missing pushBack ("CfgMagazines " + _x)}};
}} forEach ({arr(mags)});
{{
\tif !(isClass (configFile >> "CfgVehicles" >> _x)) then {{_missing pushBack ("CfgVehicles " + _x)}};
}} forEach ({arr(bags)});
{{
\tif !(isClass (configFile >> "CfgGlasses" >> _x)) then {{_missing pushBack ("CfgGlasses " + _x)}};
}} forEach ({arr(glasses)});
if !(isClass (configFile >> "CfgAmmo" >> "F_40mm_White")) then {{_missing pushBack "CfgAmmo F_40mm_White (trip flares)"}};
// trigger sounds: which vanilla file each A2 sound effect resolves to (run inside a converted mission)
if (!isNil "PHT6V_fnc_sfx") then {{
\t{{
\t\tprivate _f = [_x] call PHT6V_fnc_sfx;
\t\tdiag_log format ["PHT6V sound %1 -> %2", _x, _f];
\t\tif (_f == "") then {{_missing pushBack ("sound " + _x)}};
\t}} forEach ["alarm", "radio", "owl", "pain"];
}};
if (isClass (configFile >> "CfgPatches" >> "ace_main")) then {{
\t{{
\t\tif !(isClass (configFile >> "CfgWeapons" >> _x) || isClass (configFile >> "CfgMagazines" >> _x)) then {{_missing pushBack ("ACE " + _x)}};
\t}} forEach ({arr(ace)});
}};
{{diag_log ("PHT6V missing: " + _x)}} forEach _missing;
hint format ["Versus port class check: %1 missing%2", count _missing, if (count _missing > 0) then {{" (see RPT)"}} else {{""}}];
_missing
"""
    (HERE / "weapon_check.sqf").write_text(sqf, encoding="utf-8")
    print(f"weapon_check.sqf: {len(set(weapons + ref))} weapons/items, {len(mags)} magazines, "
          f"{len(bags)} backpacks/animals, {len(glasses)} goggles, {len(ace)} ACE classes")


if __name__ == "__main__":
    main()
