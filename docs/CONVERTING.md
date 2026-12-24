# Converting Arma 2 missions to Arma 3

The converter reads an unpacked Arma 2 (OA / CO) mission folder and writes a complete Arma 3 Eden mission in my usual Phantom Mission Loader style:

* **mission.sqm**: Eden format, version 54. Every unit, vehicle and object is remapped to a CUP or vanilla class.
* **Eden loadouts**: unit gear goes in `class Inventory` and crate/vehicle gear in Equipment Storage.
* **FHQ TaskTracker briefing and tasks**: the triggers set the task states. Objective flags (`VictoryConditionN == 1` and the like) become `FHQ_fnc_ttAreTasksSuccessful` in every trigger and waypoint condition, and the flags are removed, and A2 "detected by" triggers become the FHQ `FHQ_fnc_detectedBy` trigger (see [DECISIONS.md](DECISIONS.md)).
* **Loader files**: `description.ext`, `debriefing.hpp`, `init.sqf` with an ACE3 block, and the infotext.
* **A report** listing everything that was substituted, dropped or needs a look by hand.

It gets a mission to roughly 90% done. The rest happens in Eden and playtests (see the lifecycle in [CLAUDE.md](../CLAUDE.md)).

## Prerequisites

* **Python 3** through the launcher: `py -3`, from PowerShell. The `python` in PATH is the Windows Store stub, and so is Git Bash's `py`. You also need **Pillow** (`py -3 -m pip install pillow`) for `.paa` load screens.
* **Phantom Mission Loader 2** (`Arma3PhantomMissionLoader2`, GitHub). The converter imports its generators.
* **Arma3OpGenerators** `docs\json\classes.json`: the CUP and A3 CfgVehicles dump every class is checked against.
* **Arma 3 and the workshop mods** installed: CBA_A3 (450814997), CUP Weapons (497660133), CUP Units (497661914), CUP Vehicles (541888371) and CUP Terrains. Add Cold War Rearmed III (2316343124) only if a mission uses one of its classes. `a3cfg.py` reads the configs straight out of the PBOs.
* **The Arma 2 source missions**, unpacked into `@source\`: `mission.sqm` must be text, not binarized. `@source\` is gitignored because most are other authors' missions. Never commit them. To convert a new mission, drop its folder in there.

Every location is in [`scripts\a2a3\paths.py`](../scripts/a2a3/paths.py) and can be overridden with an `A2A3_*` environment variable. Check them with:

```powershell
py -3 scripts\a2a3\paths.py
```

| Path | Default | What |
|---|---|---|
| `SOURCE` | `@source\` (gitignored) | A2 mission folders |
| `REFERENCE` / `CSV` | `@reference\` / `@reference\mission_list.csv` (gitignored) | local reference; the series episode list |
| `OUT` | `output\` (gitignored) | generated missions + `CONVERSION_REPORT*.md` (wiped per mission on each run) |
| `WIP` / `MISSIONS` | `@wip\` / `missions\` in this repo | where `deploy.py` copies to / tracked missions |
| `LOADER`, `CLASSES_JSON` | `Documents\GitHub\...` | the two repos above |
| `ARMA`, `WORKSHOP` | `E:\Program Files (x86)\Steam\...` | game + workshop content |
| `CFG_CACHE` | `scripts\a2a3\a3cfg_cache.json` | parsed config cache (gitignored; first run builds it, a few minutes) |

All commands below run from the repo root.

## 1. Convert

### A series (campaign)

A series is a set of episodes that share a folder prefix: Fuiba's Versus (Chernarus) and Versus 2 (Thirsk).

```powershell
py -3 scripts\a2a3\convert.py                       # Versus, all 30 episodes
py -3 scripts\a2a3\convert.py --only 3,15           # just episodes 3 and 15
py -3 scripts\a2a3\convert.py --campaign versus2    # Versus 2
```

Episodes are listed in `@reference\mission_list.csv` (gitignored). Each line is `<A2 folder>`, a TAB, then a description containing `ep.N` and optionally `"English Title"`. Output folders become `<prefix>NN_<slug>.<World>`.

To add a new series:
1. Add a `Campaign` to `CAMPAIGNS` in `convert.py`. It needs:
   * the folder prefix;
   * the A3 worldName (as it appears in the mission folder suffix);
   * the label;
   * the report file name;
   * the "requires" note;
   * whether to take "Operation X" from the A2 intro.
2. Add the episodes to `mission_list.csv`.
3. Wire the `--campaign` choice (it comes from `CAMPAIGNS`).

The series path assumes Fuiba's conventions: `AUTHOR`, the 5 player slots, the ammo cache in the leader's vehicle, and `briefing.html` endings. A different author's series will need those made configurable. Look at how `OneOff` does it.

### A one-off mission

```powershell
py -3 scripts\a2a3\convert.py --oneoff scud          # one
py -3 scripts\a2a3\convert.py --oneoff humbug,scud   # several
py -3 scripts\a2a3\convert.py --oneoff all
```

To add one, put a `OneOff(...)` entry in `ONEOFFS` in `convert.py`:

| Field | Meaning |
|---|---|
| `key` | short name for `--oneoff` |
| `src` | A2 folder name under `SOURCE` (lower case is fine) |
| `world` | **A3** worldName for the output suffix. Verify it: e.g. `Zargabad`, `ProvingGrounds_PMC`, `Takistan`, `Chernarus` (CUP Terrains) |
| `title`, `summary` | load screen name and one-line summary |
| `original_author` | `"Phantom Six"` for my own missions; anything else adds "(A3 port: Phantom Six)" and the "Ported by" infotext |
| `briefing_kind` | `"fhq_old"` for the old FHQ TaskTracker arrays (`FHQ_TT_addBriefing` / `FHQ_TT_addTasks`); `"diary"` for plain `createDiaryRecord` / `createSimpleTask` |
| `max_players` | playable slots |
| `win`, `lose` | which A2 endings (`end1`..`end6`, from `briefing.html`) become the loader's win / lose debriefings. The A2 `endMission "endN"` calls are rewritten to match |
| `requires` | mod list shown in the briefing notes |
| `class_overrides` | `{A2 class: A3 class}` for this mission only. Use it for classes from another mod (CWR3 Scud) |
| `flagged` | `{A2 class: reason}` for substitutions that aren't like-for-like (goes in the report) |
| `task_markers` | `{task id: marker}` when the A2 task had no destination |
| `loadscreen` | image in the A2 folder for the load screen (otherwise the loader's default) |

What the one-off path does beyond the series path:
* It inlines gear scripts called from unit inits (`[this] call compile preprocessFileLineNumbers "scripts\x.sqf"` / `execVM`) into the unit's init. They then become Eden loadouts.
* It writes `initServer.sqf` with `playerList`.
* It defaults any A2 `true`/`false` flags in `init.sqf`.
* The report lists every A2 script that wasn't carried over.

### Arma 3 missions from the 2D editor

`py -3 scripts\a2a3\convert_a3.py` does the PMC Versus Cronos series in `@source\arma3\`. See [SCRIPTS.md](SCRIPTS.md).

### A2 features that need work by hand

Expect to rewrite these in Eden and SQF afterwards:
* scripts that are more than gear;
* ALICE and SILVIE (ambient civilians and cars; they are dropped);
* animals the mission depends on;
* `setVehicleInit`;
* A2-only sounds;
* custom dialogs;
* multi-file script systems.

The report flags what it can see. Puff the Magic Dragon was left out for this reason.

## 2. Map missing classes

The converter never guesses a class. An A2 class with no mapping is reported, and `validate.py` lists it with close matches from the CUP/A3 dump.

* **Units, vehicles, static guns**: add them to `UNITS` / `VEHICLES` / `NEST_GUNS` in [`maps.py`](../scripts/a2a3/maps.py). A value of `None` means "drop and report".
* **Not like-for-like**: if the replacement isn't really the same thing (BTR-70 → BTR-80, bicycle → TT650), also add it to `FLAGGED` with a short reason.
* **Logics with no A3 equivalent**: add them to `DROPPED_LOGICS` (MartaManager, ALICE, first aid modules, ...).
* **Weapons**: `WEAPONS` maps an A2 weapon to a CUP/A3 weapon. Use a tuple `(weapon, attachments)` when it needs scope/rail items. The target must also be in `weapons_valid.txt`.
* **Magazines**: `MAGAZINES` maps to a tuple `(weapon, muzzle, hint)` resolved against that weapon's own config, so magazine names are never hard-coded. `"=Class"` keeps a vanilla class; `"-"` drops it (disposable launcher rockets: the launcher already carries its round).
* **ACE items**: `ACE_ITEMS` maps to `(ACE3 class, vanilla fallback or None)`. These are added from the init.sqf ACE block, never in the Eden loadout.
* **Backpacks, glasses, markers, waypoint types**: these have their own tables.

### Classes from another mod (not CUP)

Use one only where CUP has nothing: the CWR3 Scud TEL is the only one so far. Allow it one class at a time:
1. Read the class from the mod's own `config.bin`: the classname, side, faction and its `CfgPatches` name.
2. Add a record to `EXTRA_CLASSES` in [`classdb.py`](../scripts/a2a3/classdb.py). If it's a new mod, add the mod's addon prefix to `EXTRA_ADDON_PREFIXES`.
3. Map it in the mission's `class_overrides`, not in `maps.py` (`maps.py` is CUP/vanilla only).
4. Add the mod to `requires`, and to the `AddonsMetaData` handling in `Converter.build` (CWR3 is there already).

## 3. Validate

```powershell
py -3 scripts\a2a3\validate.py    # every map target exists; every A2 class/weapon/mag in the sources is mapped
py -3 scripts\a2a3\check.py       # static checks on every mission in OUT
```

* `validate.py` must end with `problems after crew check: 0`. When you add a new source mission, add its folder to `MISSION_DIRS` / `ONEOFF_DIRS` in `validate.py`, so its classes get checked too.
* `check.py` must print `OK` for every mission. It checks:
  * entity ids and links;
  * every Object/Logic class against the dump;
  * that `addons[]` only contains CUP/A3 (or allowed extras);
  * briefing markers and tasks;
  * that the braces in the generated config and SQF files balance.

  To check one mission, pass its folder: `py -3 scripts\a2a3\check.py "@wip\co10_scud_confiscation.ProvingGrounds_PMC"`.

Then read the report (`OUT\CONVERSION_REPORT*.md`):
* **Substitutions that are not like-for-like**: decide if they're acceptable.
* **Review**, per mission:
  * overfilled vests;
  * gear removals that found nothing in the CUP default loadout;
  * waypoints that were attached to map buildings;
  * scripts that weren't copied.

Optional in-game check: `py -3 scripts\a2a3\gen_weapon_check.py` writes `weapon_check.sqf`. Paste it into the debug console with CBA + CUP loaded (and ACE, to check the ACE classes). Every class that's missing is written to the RPT.

## 4. Deploy to @wip

```powershell
py -3 scripts\a2a3\deploy.py --all --dry-run
py -3 scripts\a2a3\deploy.py scud            # any part of the folder name
py -3 scripts\a2a3\deploy.py --all
```

`deploy.py` copies missions from `OUT` into `@wip\`, which is gitignored. It **skips** any mission already in `@wip\` or `missions\`, because those may hold Eden edits.
* `--force` replaces the `@wip\` copy.
* A mission in `missions\` is never touched. If a converter fix matters for a tracked mission, regenerate it into `OUT` and merge the change by hand (diff the two folders).

Then add the mission to [MISSIONS.md](MISSIONS.md) with status `wip`.

## 5. Finish in Eden

See the mission lifecycle in [CLAUDE.md](../CLAUDE.md): move the mission from `@wip\` to `missions\`, commit it, edit and playtest it, then publish.

Things to look at first in Eden:
* **Gear**: unit loadouts follow the rules below. Overfilled containers are listed in the report.
* **Player slots and roles**: roles come from the A2 `description` field. When that's empty, the role is the class display name plus the group callsign.
* **Tasks and markers**: task destinations, and any briefing links whose markers were removed.
* **Vehicles**:
  * The crews of crewed vehicles are completed at mission start by `PHT6V_fnc_crewVehicle`.
  * A crewed vehicle with a chance to appear (probability of presence) keeps it on the vehicle only. Its placed crewman is removed at the start if the vehicle isn't there, so they appear together as in Arma 2.
  * Aircraft that started flying in A2 with a `this moveInDriver X` pilot (the Versus extraction helicopters):
    * The pilot is the aircraft's Eden crew (a crew link), with no moveIn init.
    * The aircraft is on the pilot's side, placed at its `flyInHeight` (default 150 m) above the surface, so Eden starts it flying.
    * Its init loses `flyInHeight` and has no `PHT6V_fnc_flyStart`.
    * Gunner and cargo `moveIn` inits are kept.
    * A flying aircraft with no such pilot still goes through `PHT6V_fnc_flyStart`.
* **Triggers**: A2 sound effects become `PHT6V_fnc_sfx` stand-ins.
* **Time, date and weather**: these come from the A2 `Intel` class.

## Rules the converter follows (keep them when changing it)

* **Gear goes in Eden loadouts, never in init code.**
  * Unit gear: `class Inventory`. Crate and vehicle contents: the Equipment Storage (`ammoBox`) attribute.
  * Both start from the class's default CUP loadout, then the A2 gear operations are applied in order.
* **The Eden loadouts are vanilla/CUP only**, so the mission loads without ACE. ACE3 items go in the ACE block of `init.sqf` (`isClass (configFile >> "CfgMods" >> "ace")`), with vanilla fallbacks where there is one.
* **Every class written must be checked**:
  * units, vehicles and objects against `classes.json`;
  * weapons and items against `weapons_valid.txt` / the a3cfg configs;
  * magazines resolved from the weapon's own config.
* **Report rather than guess.** Anything dropped, substituted or suspicious goes in the report.
* **Regenerating must be deterministic.** The same input gives the same output byte for byte, so `OUT` can be diffed after any converter change. Before changing the converter, snapshot `OUT` (hash every file); afterwards, diff it and explain every difference.
