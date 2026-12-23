"""Copy converted missions from the converter output (paths.OUT) into @wip\\.

    py -3 scripts\\a2a3\\deploy.py --all                 # every mission in OUT
    py -3 scripts\\a2a3\\deploy.py scud humbug           # names: any part of the folder name
    py -3 scripts\\a2a3\\deploy.py --all --dry-run       # show what would happen
    py -3 scripts\\a2a3\\deploy.py versus_15 --force     # replace the @wip copy

A mission that already exists in @wip\\ or missions\\ (any case) is skipped: it may have Eden
edits. --force replaces the @wip\\ copy only. A mission in missions\\ is never touched; regenerate
into OUT and merge by hand.
"""
from __future__ import annotations

import argparse
import shutil
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import paths  # noqa: E402


def existing(folder: Path) -> dict:
    """Mission folders at any depth: missions\\ has subfolders (arma2, arma3)."""
    if not folder.exists():
        return {}
    return {p.parent.name.lower(): p.parent for p in folder.rglob("mission.sqm")}


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("names", nargs="*", help="part of a mission folder name (case-insensitive)")
    ap.add_argument("--all", action="store_true", help="every mission in the converter output")
    ap.add_argument("--force", action="store_true", help="replace a mission already in @wip")
    ap.add_argument("--dry-run", action="store_true", help="only print what would happen")
    args = ap.parse_args()
    if not args.all and not args.names:
        ap.error("give mission names or --all")

    outs = sorted(p for p in paths.OUT.iterdir() if (p / "mission.sqm").exists())
    if not args.all:
        picked = [p for p in outs if any(n.lower() in p.name.lower() for n in args.names)]
        for n in args.names:
            if not any(n.lower() in p.name.lower() for p in outs):
                print(f"no mission in {paths.OUT} matches '{n}'")
        outs = picked

    wip, tracked = existing(paths.WIP), existing(paths.MISSIONS)
    copied = skipped = 0
    for src in outs:
        key = src.name.lower()
        if key in tracked:
            print(f"skip   {src.name}: in missions\\ (tracked) as {tracked[key].relative_to(paths.MISSIONS)}")
            skipped += 1
            continue
        if key in wip and not args.force:
            print(f"skip   {src.name}: already in @wip\\ as {wip[key].name} (--force to replace)")
            skipped += 1
            continue
        verb = "replace" if key in wip else "copy"
        print(f"{verb:7}{src.name}" + ("  (dry run)" if args.dry_run else ""))
        if not args.dry_run:
            if key in wip:
                shutil.rmtree(wip[key])
            paths.WIP.mkdir(parents=True, exist_ok=True)
            shutil.copytree(src, paths.WIP / src.name)
        copied += 1
    print(f"{copied} {'to copy' if args.dry_run else 'copied'}, {skipped} skipped")
    return 0


if __name__ == "__main__":
    sys.exit(main())
