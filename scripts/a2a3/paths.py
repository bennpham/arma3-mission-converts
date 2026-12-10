"""Every machine-specific path the converter uses, in one place.

Each one can be overridden with an environment variable (shown next to it), e.g.

    $env:A2A3_SOURCE = "E:\\A2 missions"; py -3 scripts\\a2a3\\convert.py --oneoff all
"""
from __future__ import annotations

import os
from pathlib import Path

HERE = Path(__file__).resolve().parent          # scripts\a2a3
REPO = HERE.parent.parent                       # arma3-mission-converts


def _p(env: str, default) -> Path:
    return Path(os.environ.get(env) or default)


# Arma 2 source missions (unpacked folders). Gitignored: most are other authors' missions.
SOURCE = _p("A2A3_SOURCE", REPO / "@source")
# Local reference material (gitignored): episode list for the series, old Claude notes/transcripts.
REFERENCE = _p("A2A3_REFERENCE", REPO / "@reference")
CSV = _p("A2A3_CSV", REFERENCE / "mission_list.csv")
# Converter output: generated missions + CONVERSION_REPORT*.md. Gitignored; rewritten on every run.
OUT = _p("A2A3_OUT", REPO / "output")

# Where converted missions live in this repo (deploy.py copies OUT -> WIP).
WIP = _p("A2A3_WIP", REPO / "@wip")             # gitignored: untouched ports
MISSIONS = _p("A2A3_MISSIONS", REPO / "missions")  # tracked: being worked on / published

# Phantom Mission Loader (briefing, description.ext, init.sqf ... generators).
LOADER = _p("A2A3_LOADER", r"D:\Users\benng\Documents\GitHub\Arma3PhantomMissionLoader2")
# CUP/A3 class dump (classname, side, faction, ...) from Arma3OpGenerators.
CLASSES_JSON = _p("A2A3_CLASSES_JSON",
                  r"D:\Users\benng\Documents\GitHub\Arma3OpGenerators\docs\json\classes.json")

# Arma 3 install + Steam workshop content (a3cfg.py reads config.bin out of the PBOs).
ARMA = _p("A2A3_ARMA", r"E:\Program Files (x86)\Steam\steamapps\common\Arma 3")
WORKSHOP = _p("A2A3_WORKSHOP", r"E:\Program Files (x86)\Steam\steamapps\workshop\content\107410")
# Parsed config cache (gitignored, ~11 MB). Delete it or run a3cfg.py to rebuild.
CFG_CACHE = _p("A2A3_CFG_CACHE", HERE / "a3cfg_cache.json")


if __name__ == "__main__":
    for name in ("REPO", "SOURCE", "REFERENCE", "CSV", "OUT", "WIP", "MISSIONS", "LOADER", "CLASSES_JSON",
                 "ARMA", "WORKSHOP", "CFG_CACHE"):
        p = globals()[name]
        print(f"{name:12} {'ok     ' if p.exists() else 'MISSING'} {p}")
