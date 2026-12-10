# arma3-mission-converts

Arma 2 coop missions ported to Arma 3 (CBA + CUP, ACE3 optional) for CiA Coop nights, plus the Python converter that does the bulk of each port. This repo lives inside the Arma 3 profile's `mpmissions\` folder. Eden lists missions in nested folders, so both `@wip\X` and `missions\X` open in the editor.

## Layout

| Path | Tracked | What |
|---|---|---|
| `scripts\a2a3\` | yes | The converter. Start with [docs/CONVERTING.md](docs/CONVERTING.md); every module is in [docs/SCRIPTS.md](docs/SCRIPTS.md). |
| `docs\` | yes | How-tos, the scripts reference, [MISSIONS.md](docs/MISSIONS.md) (every port and its status), [DECISIONS.md](docs/DECISIONS.md) (the user's calls on how ports should look), `reports\` (the conversion reports). |
| `missions\` | yes | Missions I've started working on, am playtesting, or have published. |
| `@wip\` | **no** (gitignored) | Untouched converter output waiting its turn. |
| `@source\` | **no** (gitignored) | The unpacked Arma 2 source missions (`paths.SOURCE`), converted and not yet converted. Most are other authors' work: never commit them. They show up in Eden's mission list but won't open (A2 format). |
| `@reference\` | **no** (gitignored) | Local reference (`paths.REFERENCE`). Contents listed below. |
| `output\` | **no** (gitignored) | Converter output (`paths.OUT`). It's regenerated freely; `deploy.py` copies from here into `@wip\`. |
| `scripts\a2a3\a3cfg_cache.json` | no | Parsed config cache, ~11 MB; rebuilt by `a3cfg.py`. |

`@reference\` holds:
* `mission_list.csv`: the episode list `--campaign` reads (`paths.CSV`).
* `output_before_eden_loadouts\`: an old output snapshot from before gear moved to Eden loadouts.
* `claude\`: the earlier Claude sessions' notes (`projects\*\memory\`), plans and transcripts (`*.jsonl`). The project started in `Desktop\Arma 2 Missions` and `Desktop\ARMA 3\Arma 2 Missions converts`. Check them when a decision's background is unclear: [docs/DECISIONS.md](docs/DECISIONS.md) is the distilled version.

Kept outside the repo, with all paths in `scripts\a2a3\paths.py` (override with `A2A3_*` env vars):
* **Phantom Mission Loader 2** and the **Arma3OpGenerators** `classes.json`: `D:\Users\benng\Documents\GitHub\`.
* **Arma 3 and workshop mods**: `E:\Program Files (x86)\Steam\steamapps\`.

## Mission lifecycle

1. **Convert**: run `convert.py`, then `validate.py` and `check.py`, then review the report. The output goes to the gitignored `output\`.
2. **Deploy**: `deploy.py` copies the mission into `@wip\` (untracked). It never overwrites anything already in `@wip\` or `missions\`. Add the mission to `docs\MISSIONS.md` as `wip`.
3. **Start work**: when the user picks a mission up, *move* its folder from `@wip\` to `missions\`, then commit it as-is:
   ```
   Add <mission folder>

   * Mods used: CBA, CUP
   ```
   The git history then starts at the untouched port, and every Eden change shows as a diff. Set its status to `testing` in MISSIONS.md.
4. **Edit and playtest**: the user edits in Eden and playtests on coop nights. Commit as it goes:
   ```
   Update <mission folder>

   * change
   * change
   ```
5. **Publish**: once it's confirmed working:
   ```
   Publish <mission folder>

   * final changes
   ```
   Set its status to `published` in MISSIONS.md. The user pushes.

This is the same commit style as `..\arma3-cia-missions`: the subject is `Add` / `Update` / `Publish` plus the folder name. The body is `*` bullets; the first `Add` lists `* Mods used: ...` (and `* DLCs used: ...` when relevant). Commit or push only when the user asks.

## Rules

* **Never write converter output into `missions\`.** A tracked mission has Eden edits. To bring a converter fix to one, regenerate into `OUT`, diff the two, and apply the change by hand.
* **Never commit** `@wip\`, `@source\`, `@reference\`, `output\` or `a3cfg_cache.json`.
* **Read [docs/DECISIONS.md](docs/DECISIONS.md) before changing how the converter maps gear, classes, slots or names.** It records what the user has already decided.
* **Gear goes in Eden loadouts, never in init code.**
  * Unit gear goes in `class Inventory`; crate and vehicle gear goes in Equipment Storage.
  * Loadouts are vanilla/CUP only. ACE3 extras go in the `init.sqf` ACE block (`isClass (configFile >> "CfgMods" >> "ace")`).
  * When editing missions by hand, keep to this too.
* **Classes must be CUP or vanilla.** Use another mod only per class where CUP has nothing:
  * The class goes in `classdb.EXTRA_CLASSES` and the mission's `OneOff.class_overrides`.
  * So far that's only the CWR3 `cwr3_o_scud` in Scud Confiscation.
* **The converter must stay deterministic.** Before changing it, hash every file in `OUT`. Afterwards, rerun every series and one-off, diff the hashes, and explain every difference. Also run `validate.py` (`problems after crew check: 0`) and `check.py` (all `OK`).
* **Credit the original author** (description.ext `author`, briefing notes, "Ported by" infotext). The converter does it; keep it when editing.

## Environment

* Windows. Run Python as `py -3` from **PowerShell**: `python` and Git Bash's `py` are Windows Store stubs. The only third-party package needed is Pillow.
* Mission folders are `<name>.<worldName>`, with the A3 worldName: `Chernarus`, `Zargabad`, `ProvingGrounds_PMC` (CUP Terrains) and `Thirsk`.
* Mods: CBA_A3, CUP Terrains/Units/Vehicles/Weapons, ACE3 (optional), and Cold War Rearmed III for the Scud only.
