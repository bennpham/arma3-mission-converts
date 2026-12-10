"""Lookup of real Arma 3 classnames (CUP + vanilla) from the CfgVehicles dump
and the verified weapon list. Used both by the converter (for addons[] and
side/faction lookups) and by validate.py."""
from __future__ import annotations

import json
from functools import lru_cache
from pathlib import Path

import paths

CLASSES_JSON = paths.CLASSES_JSON
WEAPONS_TXT = Path(__file__).with_name("weapons_valid.txt")

ALLOWED_PREFIXES = ("CUP_", "A3_")


def _allowed(addons):
    return [a for a in addons if a.startswith(ALLOWED_PREFIXES)]


@lru_cache(maxsize=1)
def vehicles():
    """lower(classname) -> record (only classes provided by CUP/A3 addons)."""
    out = {}
    for rec in json.loads(CLASSES_JSON.read_text(encoding="utf-8")):
        addons = _allowed(rec.get("addons") or [])
        if not addons:
            continue
        rec = dict(rec, addons=addons)
        out[rec["classname"].lower()] = rec
    # Vanilla classes missing from the dump (animals are not exported), confirmed
    # by the user from their own A3 missions. No addon entry: vanilla is always
    # loaded, and a guessed CfgPatches name would trip Eden's missing-addon check.
    for cls, name in (("Alsatian_Random_F", "Alsatian (random)"), ("Fin_random_F", "Fin (random)")):
        out.setdefault(cls.lower(), {"classname": cls, "displayName": name, "vehicleClass": "Animals",
                                     "side": "UNKNOWN", "faction": "Default", "addons": []})
    for rec in EXTRA_CLASSES:
        out.setdefault(rec["classname"].lower(), dict(rec))
    return out


# Classes from other mods, allowed one by one (read from the mod's own
# config.bin; see the mission's OneOff spec in convert.py for where each is used).
# CWR3 (workshop 2316343124) cwr3_scud.pbo: CfgPatches cwr3_vehicle_scud.
EXTRA_CLASSES = [
    {"classname": "cwr3_o_scud", "displayName": "Scud-B TEL", "vehicleClass": "Car",
     "side": "EAST", "faction": "cwr3_faction_rus", "addons": ["cwr3_vehicle_scud"]},
]
EXTRA_ADDON_PREFIXES = ("cwr3_",)


@lru_cache(maxsize=1)
def weapons():
    """lower(classname) -> canonical classname."""
    names = [w.strip() for w in WEAPONS_TXT.read_text(encoding="utf-8").splitlines() if w.strip()]
    # vanilla items that have no ground holder in the dump but always exist
    names += ["Binocular", "Rangefinder", "Laserdesignator", "NVGoggles", "ItemGPS",
              "ItemMap", "ItemCompass", "ItemWatch", "ItemRadio", "FirstAidKit", "Medikit",
              # vanilla attachments (no ground holder in the dump)
              "muzzle_snds_acp", "optic_Aco_smg", "MineDetector"]
    return {n.lower(): n for n in names}


def vehicle(name):
    return vehicles().get(name.lower())


def canonical(name):
    rec = vehicle(name)
    return rec["classname"] if rec else None


def weapon(name):
    return weapons().get(name.lower())
