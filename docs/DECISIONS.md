# Decisions

These are the calls made on how a port should look, collected from the Claude sessions of 2026-12-05 to 2026-12-09 (raw notes and transcripts are in `@reference\claude\`). The converter already does all of this. Keep it that way when changing the converter or editing a mission by hand. If something here needs to change, ask first and then update this file.

## Scope and style

* **The goal**: old A2 coop missions playable at CiA Coop nights, in the same style as `arma3-cia-missions`:
  * Phantom Mission Loader generators;
  * FHQ TaskTracker briefing and tasks;
  * dedicated server first.
* **Full port**: units, vehicles, props, markers, waypoints and triggers. The A2 originals in `@source\` are never modified.
* **Credit**:
  * The author is shown as `"<original author> (A3 port: Phantom Six)"`, for example `Fuiba (A3 port: Phantom Six)`. For the user's own missions it's just `Phantom Six`.
  * The infotext adds "Ported by Phantom Six".
  * The briefing notes name the original mission and the mods it requires.
* **Every mission gets the user's standard additions**, on a layer named "Spectators - Zeus - Ends":
  * 3 Zeus slots (`zeus1..3`, with curator modules wired to the init.sqf Zeus block);
  * 16 spectator slots;
  * an "end mission when all dead" trigger.
* **Patrol and defend scripts** in a source mission are replaced by FHQ's (`fhq_ai` from the loader). The Versus missions had none; they use waypoints only.
* **Edit through the converter.** While a mission is untouched (`output\` / `@wip\`), fix the converter and regenerate instead of hand-editing the output. Once it's in `missions\`, edit it by hand.

## Classes

* **Every classname written must be a verified Arma 3 class from CUP or vanilla A3.** Never keep an A2 name just because it existed in A2.
  * Units, vehicles and props are checked against `classes.json`, and their addon must start with `CUP_` or `A3_`.
  * Some A2 prop names do exist in A3 because CUP Terrains registers them again (e.g. `Land_BagFenceLong` in `CUP_Misc3_Config`). Those are fine once verified.
  * Names that only exist through other mods (CSLA_Structures, OPXmisc) don't count.
* **Anything that can't be mapped is dropped and reported.** Never invent a class.
* **Other mods are used one class at a time, only where CUP has nothing.** So far that's only the CWR3 Scud TEL (`cwr3_o_scud`) in Scud Confiscation, where Soviet markings are accepted.
  * Versus ep18 Lucifer still uses a BM-21 Grad for its Scud. Switching it to CWR3 would be a new call to make.
* **Weapons and magazines aren't in the class dump.** They're checked in game with the generated `weapon_check.sqf`. Magazines are resolved from each weapon's own config, never hard-coded.
* **Animals and goggles aren't in the dump either.** The user confirms those in game.
* **A2 modules are dropped**: MARTA, ACE wounds, first aid, battlefield clearance, UAV manager, ALICE, SILVIE, functions manager. The user doesn't want them back.

## Gear

* **Eden loadouts, never gear code in inits.**
  * Unit gear goes in `class Inventory`; crate and vehicle cargo goes in Equipment Storage (the `ammoBox` attribute). Gear in init lines isn't dedicated-server friendly.
  * Loadouts are **vanilla/CUP only**, so the mission loads without ACE.
  * Init code that isn't gear stays: group variables, `setGroupId`, moveIn, behaviour, `setCaptive`, crew/waypoint helpers. An init that ends up empty is removed.
* **ACE3 items go in the `init.sqf` ACE block**, gated on `isClass (configFile >> "CfgMods" >> "ace")`, as in the user's own missions. Use the ACE item with a vanilla fallback where one exists (e.g. `ACE_MX2A` → `Rangefinder`).
* **The Versus lobby gear pool** (`description.ext` `class Weapons/Magazines`) goes in an ammo cache 3 m from the player leader, or into the vehicle the leader starts in (`initServer.sqf`).
* **Specific mappings the user chose**:

  | A2 gear | Becomes |
  |---|---|
  | UMP45 | vanilla Vermin `SMG_01_F` (+ `muzzle_snds_acp` for SD) |
  | ACE2 crew-served proxies | CUP weapon bags: M220 → `CUP_B_Tow_Gun_Bag` / `CUP_B_TOW_Tripod_Bag`; M224 → `CUP_B_M252_Gun_Bag` / `_Bipod_Bag`; M122 tripod → `CUP_B_M2_Tripod_Bag` |
  | Javelin CLU | `CUP_launch_Javelin` |
  | civilian assault pack | `CUP_B_CivPack_WDL` |
  | gas masks | Contact respirators (RU → `G_AirPurifyingRespirator_02_black_F`) |
  | `ACE_SpareBarrel`, HuntIR | only with ACE |
  | rangefinder batteries | `ACE_UAVBattery` (with ACE) |
  | CS grenades | skipped (A3 has none) |
  | shell / ammo crates | `Box_NATO_AmmoVeh_F` |
  | `ACE_SandBox` | support box with `ACE_Sandbag_empty` (ACE only) |
  | stretcher | `ACE_bodyBag` (ACE only) |
  | disposable launcher rockets (M136, NLAW) | dropped: the launcher carries its round |
  | ACE2 M49 trip flare | 2 m trigger firing a vanilla `F_40mm_White` illumination flare (ACE3 has no trip flare) |

* `ACE_splint` exists in game even though the ACE3 class-name wiki page leaves it out. The user's in-game word beats that page.

## World and units

* **Maps**:
  * Versus uses CUP `Chernarus`, the autumn one.
  * Versus 2 uses the regular summer `Thirsk`, not `ThirskW`. The A2 coordinates line up (Rocknoil ≈ the A2 oil refinery).
  * Scud Confiscation uses `ProvingGrounds_PMC`, and Humbug uses `Zargabad`.
  * Positions are copied directly: the heightmaps match. Objects also need their model's height added, or they start in the ground (`modelheight.py`).
* **Dogs**: `Alsatian_Random_F` is the German shepherd and `Fin_random_F` the generic dog, placed on the "Ambient" side.
* **A2 trigger sounds** are replaced with vanilla sounds (`PHT6V_fnc_sfx`).
* **Substitutions that aren't like-for-like** are acceptable when reported. The `FLAGGED` table in `maps.py` and each report list them.
* **Enemy groups start on `SAFE`** (the group's Behaviour in Eden), so patrols walk and don't spot players at once. Decided 2026-12-23; both converters do it.
  * A waypoint's own behaviour still wins.
  * SAFE carries over to later waypoints. A group that is called in by an alarm, runs or hunts gets `AWARE` on that waypoint if the original sets nothing. One that waits for an alarm stays on SAFE until it leaves.
  * "Enemy" means hostile to the players in that mission: the Russians are allies in ep03 and ep16, NATO in Versus 2 ep02 to ep07.

## Names and endings

* **Folder names**: `co@05_ace_versus_NN_<latin name>.Chernarus` and `co@05_ace_versus2_NN_<name>.Thirsk`. The episode number comes from `mission_list.csv`, and the operation name stays after the number.
* **OnLoadName**: "Versus NN - Operation X" and "Versus 2 Ep NN - Operation X", using Fuiba's full operation names. The user wants these exactly as they are; don't change them.
* **Triggers use the user's FHQ template forms**:
  * An A2 "detected by" trigger (`activationType="EAST D"` etc.) whose detected side is the players' side becomes the template's detection trigger. It is **repeatable** and activated by the detecting side being **present**, with the condition `[FHQ_playableUnits, thisList] call FHQ_fnc_detectedBy`, and every simple flag it sets also gets a `publicVariable`. It fires once any detector inside the area knows about any player, wherever the players are, so shooting into the area from outside still sets it off.
  * **Objective flags become FHQ task state** (`VictoryConditionN`, `obj1`, ...). The user doesn't want the A2 flags kept where a task already says the same thing.
    * Every trigger and waypoint condition that ANDs flags gets one `["task1", ...] call FHQ_fnc_ttAreTasksSuccessful` in their place, after its other terms: `this && {["task1", "task2"] call FHQ_fnc_ttAreTasksSuccessful}`. A condition made only of flags becomes the call alone.
    * The flags' assignments, `publicVariable`s and `init.sqf` defaults are removed.
    * A flag qualifies only when it is exactly "these tasks succeeded": every place that sets it (trigger or waypoint) sets it to 1/true together with at least one task that is never set succeeded anywhere else. It must also only be read as `flag == 1` (or the bare flag, for true/false ones) in an AND.
    * Anything else keeps its flag, and the report says why. Examples: a flag reset to 0 (ep12), or two flags that both mark the same task (ep08, ep10, ep13, Versus 2 ep03).
    * A flag that is set with its task but never read is just removed.
    * The A2 typo `flag = 1` in a condition (ep02's armour column) is read as `flag == 1`.
* **Versus endings** (`briefing.html`): End1 was a cheat ending and is dropped, End2 is the win and End3 the loss. For one-offs, the `win`/`lose` fields of the `OneOff` spec pick the endings.

## History

* **2026-12-05**:
  * Versus (30 episodes) and Versus 2 (7) were converted. The user supplied ep03, ep04 and ep06 from another PC.
  * Gear moved from init code to Eden loadouts.
* **2026-12-07**:
  * Humbug Thiefing (the user's own) and Scud Confiscation (Nouty) were converted.
  * Puff the Magic Dragon was put on hold (see [MISSIONS.md](MISSIONS.md)).
* **2026-12-09**:
  * The converter, A2 sources, reference files and missions moved into this repo.
  * In-game edits to ep01 Coeptus were kept in `@wip\`.
* **2026-12-16**:
  * Detection and win triggers moved to the FHQ template forms (see "Names and endings"). This affected 27 detection triggers and 18 win conditions across the Versus series, Versus 2, Humbug and Scud.
* **2026-12-17**:
  * Objective flags were replaced by FHQ task state in every condition, not just win triggers, including flags set in waypoints.
  * 36 of the 37 Versus and Versus 2 episodes changed. Five keep some flags, for the reasons in the report.
  * The 35 untouched Versus ports in `@wip\` were redeployed.
  * ep02 Soter Avidus (`missions\`) was edited by hand to match.
  * Flying A2 aircraft with a `moveInDriver` pilot are now crewed in Eden, as the user did by hand in ep02. Before, `PHT6V_fnc_flyStart` didn't work over the sea, so the extraction helicopters crashed and vanished. Also, a moveIn init isn't dedicated-server safe.
    * The pilot gets a crew link and loses the moveIn init.
    * The aircraft goes to the pilot's side, starts in the air, and its init loses `flyInHeight` and `flyStart`.
    * This changed 26 aircraft in 20 episodes. The 18 in `@wip\` were redeployed.
* **2026-12-23**:
  * Sunken vehicles and props were fixed in the Arma 2 ports too: `convert.py` now adds each model's height, as `convert_a3.py` did.
    * The 35 untouched Versus and Versus 2 ports in `@wip\` were redeployed. Nothing but object heights changed.
    * ep02 Soter Avidus has Eden edits, so its 16 sunken objects were raised in place. ep01 Coeptus was already fixed by hand.
    * Humbug Thiefing also has Eden edits and still has sunken vehicles. The user is leaving it: they find it too unbalanced to work on.
  * Enemy groups in the Arma 2 ports start on SAFE too. The 35 untouched ports were redeployed. ep01 Coeptus (`missions\`) stays as it is: the user has it ready for playtesting (2026-12-23).
  * ep02 Soter Avidus: both quick reaction convoys now use the convoy script from the user's La Passante (`scripts\convoy.sqf`, by Siil), changed to run more than one convoy.
    * One group per vehicle, vehicles `us_veh1` to `us_veh3` and `uk_veh1` to `uk_veh3`, front to back.
    * They follow invisible markers (`us_wp_1` and up, `uk_wp_1` and up) laid along the real road, from CUP Chernarus's `data\roads\roads.shp`, through Fuiba's old waypoints.
    * They still leave 120 s after the players reach Ivanov (trigger "QRT convoys go"), and attack Tulga after they're hit or reach the end of the road.
  * Vehicles with a random chance to appear had a separate roll for their driver, so they could appear without one. Now the vehicle and its crew share one roll, as in Arma 2.
    * 16 vehicles in ep03, 07, 08, 10, 15, 16, 21, 23 and 30, which were redeployed. The two in ep02 Soter Avidus were fixed by hand.
* **2026-12-25**:
  * PMC Versus Cronos 03 Afflamus: both reinforcement convoys use the same convoy setup as ep02 Soter Avidus (`east_veh`/`west_veh`, `east_wp_`/`west_wp_`), with a visible gunner in each Strider.
    * They still leave when the alarm goes off (trigger "Reinforcements go").
    * Fuiba's western convoy cut across a field with no road, so it now drives through Negades and joins the eastern road behind the other convoy. It drives at 12 m/s instead of 10 to make up for it.
    * Altis roads are in `Addons\map_altis_data.pbo`, `roads\roads.shp`.
  * Convoys in ep02 Soter Avidus froze in the first playtest: only the Land Rover, which has no main gunner, drove off. Fixed in ep02 and Afflamus, not yet confirmed in game:
    * In vehicles with a gun, the **gunner leads the group**, not the driver, as in La Passante and Chedaki Solnichniy. On the Jackal that's the front gunner (turret 0). `convoy.sqf` also enforces this before moving off.
    * The whole convoy crew is placed in Eden, with no `PHT6V_fnc_crewVehicle`. The two Humvees got a gunner each; the Striders no longer get a commander at mission start.
    * Speed orders go to the driver only, as in Siil's script.
    * `convoy_debug = true;` in the debug console shows what each vehicle is doing.
  * **All convoys use the Chedaki Solnichniy version of Siil's `convoy.sqf` from now on**, called once per convoy: `null = ["us_veh%1", "us_wp_%1", "us_veh1", "us_wp_1", "obj2"] execVM "scripts\convoy.sqf";`. ep02 Soter Avidus and Afflamus both use it.
    * The additions for these ports are marked `port:` in the file: optional target marker and speed, stopping at the end of the road, skipping vehicles that didn't appear, the group leader check and `convoy_debug`.
