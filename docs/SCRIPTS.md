# Scripts reference (`scripts\a2a3\`)

Run everything with `py -3` from the repo root. The modules import each other from their own folder, so there's no package install. See [CONVERTING.md](CONVERTING.md) for the workflow.

```
A2 folder ─► a2sqm (parse) ─► convert.Converter ─► sqm_a3 (write mission.sqm)
                                 │   ├─ maps / classdb      class tables + verification
                                 │   ├─ sqf_xlate           init / trigger / waypoint SQF
                                 │   └─ loadout ◄─ a3cfg    Eden loadouts from real configs
                                 └─► Phantom loader generators (briefing, description.ext, init.sqf, ...)
                                 └─► payload\pht6v\*.sqf    helper functions copied into the mission
```

## Entry points

### `convert.py`: the converter
* `--campaign versus|versus2` and `--only N,M` convert a series listed in `mission_list.csv`.
* `--oneoff key,...|all` converts the `ONEOFFS` specs.
* Missions go to `paths.OUT`, with a `CONVERSION_REPORT*.md` per run.

Main pieces:
* **`Converter`**: builds the Eden `mission.sqm` from the parsed A2 one.
  * `convert_groups` / `convert_group`: units and crewed vehicles, waypoints, sync links.
  * `convert_empty`: empty vehicles and props.
  * `convert_markers`, `convert_triggers`, `effects` (trigger sounds → `PHT6V_fnc_sfx`).
  * `unit_loadout` / `storage_attrs`: Eden loadouts and Equipment Storage.
  * `ace_unit` / `ace_cargo`: ACE3 lines for init.sqf.
  * `inline_scripts`: inlines gear scripts called from unit inits.
  * `cache_and_zeus`: ammo cache + Zeus modules.
  * `build`: addons, `AddonsMetaData` (CUP, plus CWR3 when used), `Intel`.
  * `map_class`: checks the mission's `overrides`, then `maps`.
* **Parsing the A2 mission text**:
  * `parse_briefing` (A2 diary/tasks);
  * `parse_fhq_old` (old FHQ TaskTracker arrays);
  * `parse_debriefing` (`briefing.html` endings);
  * `parse_gear_pool` (`description.ext` gear pools).
* **`write_loader_files`**: writes everything around the sqm through the Phantom loader:
  * the functions;
  * the infotext (+ "Ported by");
  * the briefing and debriefing;
  * `description.ext`;
  * `init.sqf`, with the ACE block and A2 flag defaults.
* **`convert_mission`**: the series path (Fuiba's Versus conventions).
* **`OneOff` + `ONEOFFS` + `convert_oneoff`**: the one-off path (per-mission settings, class overrides, `initServer.sqf`).
* **`write_report`**: the report: substitutions that aren't like-for-like, dropped classes, per-mission counts and review items.

### `validate.py`: check the tables
Every target in `maps.py` must exist in the CUP/A3 dump: units, vehicles, nest guns, weapons, backpacks, ACE fallbacks, crew classes, Zeus/cache classes. Every A2 class, weapon and magazine used by the source missions must be mapped. It lists close matches for anything missing.
* `MISSION_DIRS` / `ONEOFF_DIRS` set which source missions are scanned.
* The run must end with `problems after crew check: 0`.

### `check.py`: static checks on converted missions
* No args: every mission in `paths.OUT`. Otherwise pass mission folders (works on `@wip\` / `missions\` too).
* It checks:
  * duplicate or dangling entity ids;
  * `nextID`;
  * Object/Logic classes;
  * `addons[]`;
  * briefing markers and task names;
  * that braces, brackets and parentheses balance in `description.ext`, `debriefing.hpp`, `common.hpp` and the mission SQF.
* Exits 1 if anything fails.

### `convert_a3.py`: Arma 3 2D-editor missions

```powershell
py -3 scripts\a2a3\convert_a3.py            # PMC Versus Cronos (PMCVCRO), all ten
py -3 scripts\a2a3\convert_a3.py --only 1,7
```

Converts Fuiba's Arma 3 series from `@source\arma3\co@10_pmcvcro_*` with `convert.py`'s `Converter`. What differs:
* Classes are Arma 3 ones already. Player gear comes from `loadouts\novNN.sqf` (mission 09 keeps the AK kit in its unit inits: `INIT_KIT`), AI and crate gear from Arma 3 gear commands in the inits.
* END1 is the real win and END2 the loss. The HQ module (radio messages) and the original weather are kept.
* A sync lists the other end's `syncId`, not a shared link number as in A2.
* Tasks get the marker their text links to as destination.

The report is `OUT\CONVERSION_REPORT_pmcvcro.md`.

### `modelheight.py`: object heights
The 2D editor saves ground level, but Eden saves the height of a model's centre, so an object written at ground level starts half buried.
* `lift(class)` gives the metres to add, read from the `.p3d` files in the installed PBOs: the model's centre for buildings and props, the lowest ground-contact point for vehicles. Soldiers and animals get 0.
* A few boats use the floating heights Eden saved (`KNOWN`).
* `py -3 scripts\a2a3\modelheight.py` rebuilds the cache (`modelheight_cache.json`, gitignored). Add class names to print their heights.
* Both converters use it. A class whose model can't be read stays at ground level and is listed in the report; there are none so far.

### `deploy.py`: output → `@wip\`
Copies converted missions from `paths.OUT` into `@wip\`.
* It skips any mission already in `@wip\` or `missions\`, including subfolders such as `missions\arma3\`.
* `--force` replaces the `@wip\` copy only.
* `--dry-run` only prints what would happen.

### `paths.py`: machine-specific paths
Every location in one place, each overridable with an `A2A3_*` environment variable. `py -3 scripts\a2a3\paths.py` prints them and whether they exist.

### `a3cfg.py`: offline Arma 3 config database
* Reads `config.bin` out of the installed PBOs: vanilla A3, CBA_A3, CUP Weapons/Units/Vehicles. ACE is left out on purpose.
* Merges the class inheritance and caches the pruned tree in `a3cfg_cache.json` (gitignored).
* Lookups:
  * compatible magazines and magazine wells;
  * weapon muzzles;
  * masses and container loads;
  * item slots;
  * unit uniforms;
  * linked items;
  * vehicle transport cargo.
* Run it directly to rebuild the cache.

### `gen_weapon_check.py` → `weapon_check.sqf`
Writes a debug-console script that checks, in game, that every weapon, item and magazine class the port can emit exists. Run it with CBA + CUP loaded, optionally ACE. Every class that's missing is written to the RPT.

## Library modules

| Module | What |
|---|---|
| `a2sqm.py` | Parser for text (unbinarized) Arma config: A2 `mission.sqm`, `description.ext` classes. Returns nested dicts in file order. `items()` lists `Item0..N`. |
| `sqm_a3.py` | Writer for Eden (v54) `mission.sqm`: `Cls`, `Items`, `render()` (CRLF), `attributes_block()` for Eden attributes. |
| `maps.py` | The A2 → A3 tables: `UNITS`, `VEHICLES`, `NEST_GUNS`, `DROPPED_LOGICS`, `FLAGGED`, `WEAPONS`, `MAGAZINES`, `REMOVE_MAGS`, `ACE_ITEMS`, `BACKPACKS`, `GLASSES`, `CARGO_FILL`, `MARKER_*`, `WAYPOINT_TYPES`, `CREW_BY_FACTION` / `CREW_BY_SIDE`, `ZEUS_CLASSES`, `AMMO_CACHE_CLASS`. The `*_CI` copies are lower-cased for lookups. |
| `classdb.py` | Lookups in `classes.json` (CfgVehicles, CUP/A3 addons only) and `weapons_valid.txt`. `EXTRA_CLASSES` / `EXTRA_ADDON_PREFIXES` allow single classes from other mods (CWR3 Scud). |
| `sqf_xlate.py` | SQF translation (details below). Everything dropped or suspect is reported. |
| `loadout.py` | Eden `class Inventory` loadouts and Equipment Storage (`ammoBox`) (details below). |
| `paa.py` | Decodes `.paa` (DXT1/DXT5, LZO) to an image, so A2 load screens can become `images\loadscreen.jpg`. Needs Pillow. |
| `derap.py` | Decoder for binarized (raP) configs. Only used to study Eden's sqm layout in existing A3 missions. |
| `weapons_valid.txt` | Verified CfgWeapons class list (CUP/A3) that weapon targets are checked against. |

`sqf_xlate.py` translates A2 SQF (inits, trigger and waypoint code, scripts):
* task variables → FHQ TaskTracker calls;
* `ObjStatus`, `activateKey` and `forceEnd` are removed;
* `endMission` endings are remapped to the loader's win/lose;
* gear commands → Eden gear ops (`translate_eden`) or runtime calls (`translate`);
* A2 classnames inside strings are remapped.

`loadout.py` builds the loadouts from the class's default loadout (as the engine spawns it), then applies the A2 gear ops in order:
* add and remove weapons, magazines and items;
* `removeAllWeapons`, `removeBackpack`;
* clearing a backpack's magazines;
* cargo for crates and vehicles.

It reports overfilled containers.

## Mission payload (`payload\pht6v\`)

These are copied into every converted mission as `functions\pht6v\` and registered in `functions\common.hpp` under the `PHT6V` tag:

| Function | What |
|---|---|
| `PHT6V_fnc_mag` | Picks a magazine for a weapon from its own config (muzzle + name hint), so the mission never hard-codes a magazine. |
| `PHT6V_fnc_addMag` | Adds magazines that fit a weapon to a unit, or to a vehicle/box as cargo. |
| `PHT6V_fnc_addItem` | Adds an ACE3 item when ACE is loaded, or a vanilla fallback. |
| `PHT6V_fnc_crewVehicle` | Fills a vehicle's remaining crew seats at start (A2 placed vehicles fully crewed). The new crew joins the placed crewman's group. |
| `PHT6V_fnc_attachWaypoint` | Re-attaches A2 GETIN waypoints to their vehicle at start. |
| `PHT6V_fnc_flyStart` | A2 "Flying" aircraft whose crew is moved in by init: lifts it to altitude and gets it moving. |
| `PHT6V_fnc_sfx` | Vanilla stand-ins for A2 trigger sounds (alarm, radio, owl, pain), played with `playSound3D` from the server. |
| `PHT6V_fnc_tripFlare` | Stand-in for the ACE2 M49 trip flare: an illumination flare overhead when the trigger fires. |
