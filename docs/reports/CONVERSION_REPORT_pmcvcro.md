# PMC Versus Cronos: Arma 3 2D editor -> Eden conversion report (Altis)

Converted with `scripts\a2a3\convert_a3.py`. Every unit, vehicle and prop classname in the
output was checked against the CfgVehicles dump (CUP or vanilla A3 addons only).

## Episodes

| Ep | Source | Output |
|---|---|---|
| 01 | co@10_pmcvcro_01_resurreximus.altis | co@10_pmcvcro_01_resurreximus.Altis |
| 02 | co@10_pmcvcro_02_metamorphoses.altis | co@10_pmcvcro_02_metamorphoses.Altis |
| 03 | co@10_pmcvcro_03_afflamus.altis | co@10_pmcvcro_03_afflamus.Altis |
| 04 | co@10_pmcvcro_04_alcyon.altis | co@10_pmcvcro_04_alcyon.Altis |
| 05 | co@10_pmcvcro_05_ignis_graecus.altis | co@10_pmcvcro_05_ignis_graecus.Altis |
| 06 | co@10_pmcvcro_06_semideus_rabiosus.altis | co@10_pmcvcro_06_semideus_rabiosus.Altis |
| 07 | co@10_pmcvcro_07_caesiae_maria.altis | co@10_pmcvcro_07_caesiae_maria.Altis |
| 08 | co@10_pmcvcro_08_canes_currunt.altis | co@10_pmcvcro_08_canes_currunt.Altis |
| 09 | co@10_pmcvcro_09_terriculi.altis | co@10_pmcvcro_09_terriculi.Altis |
| 10 | co@10_pmcvcro_10_argentum_vivum.altis | co@10_pmcvcro_10_argentum_vivum.Altis |

## Missing (find these later)


## Substitutions that are not like-for-like


## Dropped classes (all missions)

- `logic MartaManager` x10

## Class substitutions (all missions)

- `I_Heli_light_03_F -> I_Heli_light_03_dynamicLoadout_F` x3
- `detected-by trigger -> FHQ_fnc_detectedBy` x10
- `objective flag -> FHQ task state` x29

## Ep 01 - co@10_pmcvcro_01_resurreximus.altis

| | Original | Eden |
|---|---|---|
| diary records |  | 5 |
| empty objects | 28 | 28 |
| groups |  | 15 |
| logics | 2 | 1 |
| markers | 21 | 21 |
| tasks |  | 4 |
| triggers | 15 | 15 |
| units | 50 | 50 |
| waypoints | 23 | 23 |

Dropped: `logic MartaManager` x1

Review:
- task task1: no destination in the original; pointed at marker 'obj1' from its text
- task task2: no destination in the original; pointed at marker 'obj2' from its text
- task task3: no destination in the original; pointed at marker 'obj3' from its text
- task task4: waypoint text 'offroads' -> its title 'Steal the off-roads'
- task task4: no destination in the original; pointed at marker 'obj4' from its text
- triggers: names alarm, alarm2 removed: flags have the same names, and the conditions read the flag
- group 2 perditus2: V_TacVest_camo is over its capacity (104 of 100), as in the original
- group 2 perditus4: U_BG_Guerilla2_1 is over its capacity (56 of 30), as in the original
- group 2 perditus4: V_TacVest_oli is over its capacity (144 of 100), as in the original
- group 3 derelictus4: U_BG_Guerilla2_1 is over its capacity (56 of 30), as in the original
- group 3 derelictus4: V_BandollierB_blk is over its capacity (124 of 80), as in the original
- group 6 I_soldier_F: this setBehaviour "AT EASE" removed: not a behaviour, so it only gave a script error
- group 7 I_soldier_F: this setBehaviour "AT EASE" removed: not a behaviour, so it only gave a script error
- group 8 wp1: waypoint was attached to a map building (house position 0); kept at its position, attachment dropped
- group 9 I_soldier_F: this setBehaviour "AT EASE" removed: not a behaviour, so it only gave a script error
- group 10 I_soldier_F: this setBehaviour "AT EASE" removed: not a behaviour, so it only gave a script error
- group 13 wp1: waypoint was attached to a map building (house position 0); kept at its position, attachment dropped
- group 14 I_soldier_F: this setBehaviour "AT EASE" removed: not a behaviour, so it only gave a script error
- group 15 wp1: waypoint was attached to a map building (house position 0); kept at its position, attachment dropped
- group 16 C_man_1_3_F: this setFriend [EAST, 1] removed: setFriend takes a side, so it only gave a script error
- group 16 C_man_polo_6_F: this setFriend [EAST, 1] removed: setFriend takes a side, so it only gave a script error
- group 16 C_man_1_2_F: this setFriend [EAST, 1] removed: setFriend takes a side, so it only gave a script error
- group 16 C_man_polo_2_F: this setFriend [EAST, 1] removed: setFriend takes a side, so it only gave a script error
- group 16 O_Soldier_F: 1 x CUP_15Rnd_9x19_M9 doesn't fit in U_O_CombatUniform_ocamo; left out, as in the game
- group 16 O_Soldier_F: this setFriend [EAST, 1] removed: setFriend takes a side, so it only gave a script error
- trigger 4: 'WEST' GUER D trigger -> FHQ detection (GUER present, FHQ_fnc_detectedBy on FHQ_playableUnits)
- trigger 5: 'WEST' GUER D trigger -> FHQ detection (GUER present, FHQ_fnc_detectedBy on FHQ_playableUnits)
- FHQ tasks: flag obj1 -> state of task1: 1 condition(s) now FHQ_fnc_ttAreTasksSuccessful, its assignments and publicVariable removed
- FHQ tasks: flag obj2 -> state of task2: 1 condition(s) now FHQ_fnc_ttAreTasksSuccessful, its assignments and publicVariable removed
- FHQ tasks: flag obj3 -> state of task3: 1 condition(s) now FHQ_fnc_ttAreTasksSuccessful, its assignments and publicVariable removed
- FHQ tasks: flag obj4 -> state of task4: 1 condition(s) now FHQ_fnc_ttAreTasksSuccessful, its assignments and publicVariable removed
- description.ext CfgWeapons/CfgMagazines (two Makarovs) not carried over: under those names the game never read them as a gear pool

## Ep 02 - co@10_pmcvcro_02_metamorphoses.altis

| | Original | Eden |
|---|---|---|
| crewed vehicles | 1 | 1 |
| diary records |  | 5 |
| empty objects | 30 | 30 |
| groups |  | 15 |
| logics | 4 | 3 |
| markers | 15 | 15 |
| tasks |  | 3 |
| triggers | 15 | 15 |
| units | 59 | 59 |
| waypoints | 38 | 38 |

Dropped: `logic MartaManager` x1

Review:
- task task1: waypoint text 'courier' -> its title 'Clear the base.'
- task task1: no destination in the original; pointed at marker 'obj1' from its text
- task task2: waypoint text 'commander' -> its title 'Disable the turbine (optional).'
- task task2: no destination in the original; pointed at marker 'obj2' from its text
- task task3: waypoint text 'ammo trucks' -> its title 'Steal the ammo truck.'
- task task3: no destination in the original; pointed at marker 'obj3' from its text
- group 2 perditus3: V_BandollierB_oli is over its capacity (92 of 80), as in the original
- group 2 perditus5: V_TacVest_oli is over its capacity (112 of 100), as in the original
- group 3 derelictus5: U_BG_Guerrilla_6_1 is over its capacity (31 of 30), as in the original
- logic 13: logic init kept; check it runs as expected
- logic 16: logic init kept; check it runs as expected
- group 9 wp1: waypoint was attached to a map building (house position 0); kept at its position, attachment dropped
- group 10 I_soldier_F: this setBehaviour "AT EASE" removed: not a behaviour, so it only gave a script error
- group 16 wp2: set to AWARE: the group starts SAFE and would walk from here
- trigger 7: 'WEST' EAST D trigger -> FHQ detection (EAST present, FHQ_fnc_detectedBy on FHQ_playableUnits)
- trigger 9: 'WEST' GUER D trigger -> FHQ detection (GUER present, FHQ_fnc_detectedBy on FHQ_playableUnits)
- FHQ tasks: flag obj2 left as is: it is also set without a task, or to another value
- FHQ tasks: flag obj1 -> state of task1: 1 condition(s) now FHQ_fnc_ttAreTasksSuccessful, its assignments and publicVariable removed
- FHQ tasks: flag obj3 -> state of task3: 1 condition(s) now FHQ_fnc_ttAreTasksSuccessful, its assignments and publicVariable removed
- description.ext CfgWeapons/CfgMagazines (two Makarovs) not carried over: under those names the game never read them as a gear pool

## Ep 03 - co@10_pmcvcro_03_afflamus.altis

| | Original | Eden |
|---|---|---|
| crewed vehicles | 5 | 5 |
| diary records |  | 5 |
| empty objects | 17 | 17 |
| groups |  | 18 |
| logics | 4 | 3 |
| markers | 16 | 16 |
| tasks |  | 3 |
| triggers | 11 | 11 |
| units | 41 | 41 |
| waypoints | 28 | 28 |

Dropped: `logic MartaManager` x1

Review:
- task task1: waypoint text 'courier' -> its title 'Eliminate the foreman.'
- task task1: no destination in the original; pointed at marker 'obj1' from its text
- task task2: waypoint text 'commander' -> its title 'Destroy the containers.'
- task task2: no destination in the original; pointed at marker 'obj1' from its text
- task task3: waypoint text 'ammo trucks' -> its title 'Leave the AO.'
- task task3: no destination in the original; pointed at marker 'obj3' from its text
- group 2 perditus3: V_BandollierB_oli is over its capacity (92 of 80), as in the original
- group 2 perditus5: V_TacVest_oli is over its capacity (112 of 100), as in the original
- group 3 derelictus5: U_BG_Guerrilla_6_1 is over its capacity (31 of 30), as in the original
- logic 22: logic init kept; check it runs as expected
- logic 23: logic init kept; check it runs as expected
- trigger 2: 'WEST' GUER D trigger -> FHQ detection (GUER present, FHQ_fnc_detectedBy on FHQ_playableUnits)
- FHQ tasks: flag obj1 -> state of task1: 2 condition(s) now FHQ_fnc_ttAreTasksSuccessful, its assignments and publicVariable removed
- FHQ tasks: flag obj2 -> state of task2: 2 condition(s) now FHQ_fnc_ttAreTasksSuccessful, its assignments and publicVariable removed
- FHQ tasks: flag obj3 -> state of task3: 1 condition(s) now FHQ_fnc_ttAreTasksSuccessful, its assignments and publicVariable removed
- description.ext CfgWeapons/CfgMagazines (two Makarovs) not carried over: under those names the game never read them as a gear pool

## Ep 04 - co@10_pmcvcro_04_alcyon.altis

| | Original | Eden |
|---|---|---|
| crewed vehicles | 9 | 9 |
| diary records |  | 5 |
| empty objects | 48 | 48 |
| groups |  | 26 |
| logics | 2 | 1 |
| markers | 16 | 16 |
| tasks |  | 4 |
| triggers | 17 | 17 |
| units | 61 | 61 |
| waypoints | 58 | 58 |

Dropped: `logic MartaManager` x1

Review:
- task task1: waypoint text 'courier' -> its title 'Destroy the tank (optional).'
- task task1: no destination in the original; pointed at marker 'obj1' from its text
- task task2: waypoint text 'commander' -> its title 'Destroy the helicopters.'
- task task2: no destination in the original; pointed at marker 'obj2' from its text
- task task3: waypoint text 'ammo trucks' -> its title 'Seize Cap Makrinos.'
- task task3: no destination in the original; pointed at marker 'obj3' from its text
- task task4: waypoint text 'ammo trucks' -> its title 'Return to the insertion point.'
- task task4: no destination in the original; pointed at marker 'insertion' from its text
- group 2 perditus3: V_BandollierB_oli is over its capacity (92 of 80), as in the original
- group 2 perditus5: V_TacVest_oli is over its capacity (112 of 100), as in the original
- group 3 derelictus5: U_BG_Guerrilla_6_1 is over its capacity (31 of 30), as in the original
- group 14 wp2: set to AWARE: the group starts SAFE and would walk from here
- group 24 wp6: waypoint was attached to a map building (house position 1); kept at its position, attachment dropped
- object chopper1: flying aircraft: crewed in Eden by its moveInDriver pilot, placed 50 m up so it starts flying
- object chopper2: flying aircraft: crewed in Eden by its moveInDriver pilot, placed 50 m up so it starts flying
- trigger 9: 'WEST' GUER D trigger -> FHQ detection (GUER present, FHQ_fnc_detectedBy on FHQ_playableUnits)
- trigger 10: 'WEST' GUER D trigger -> FHQ detection (GUER present, FHQ_fnc_detectedBy on FHQ_playableUnits)
- FHQ tasks: flag obj1 -> state of task1: 2 condition(s) now FHQ_fnc_ttAreTasksSuccessful, its assignments and publicVariable removed
- FHQ tasks: flag obj2 -> state of task2: 3 condition(s) now FHQ_fnc_ttAreTasksSuccessful, its assignments and publicVariable removed
- FHQ tasks: flag obj3 -> state of task3: 2 condition(s) now FHQ_fnc_ttAreTasksSuccessful, its assignments and publicVariable removed
- FHQ tasks: flag obj4 -> state of task4: 1 condition(s) now FHQ_fnc_ttAreTasksSuccessful, its assignments and publicVariable removed
- description.ext CfgWeapons/CfgMagazines (two Makarovs) not carried over: under those names the game never read them as a gear pool

## Ep 05 - co@10_pmcvcro_05_ignis_graecus.altis

| | Original | Eden |
|---|---|---|
| crewed vehicles | 2 | 2 |
| diary records |  | 5 |
| empty objects | 25 | 25 |
| groups |  | 22 |
| logics | 2 | 1 |
| markers | 13 | 13 |
| tasks |  | 3 |
| triggers | 12 | 12 |
| units | 46 | 46 |
| waypoints | 35 | 35 |

Dropped: `logic MartaManager` x1

Review:
- task task1: waypoint text 'courier' -> its title 'Eliminate the plantation owner.'
- task task1: no destination in the original; pointed at marker 'obj1' from its text
- task task2: waypoint text 'commander' -> its title 'Destroy the boxes.'
- task task2: no destination in the original; pointed at marker 'obj1' from its text
- task task3: waypoint text 'ammo trucks' -> its title 'Disappear north.'
- task task3: no destination in the original; pointed at marker 'obj3' from its text
- unit inits: perdistussquad -> perditussquad (4 inits): the triggers read perditussquad, so the original's typo broke the "cannot raise Perditus" check
- group 2 perditus2: V_TacVest_camo is over its capacity (178 of 100), as in the original
- group 2 perditus4: its init gear was replaced at mission start by loadouts\nov04.sqf; the Eden loadout is the script's
- group 2 perditus4: V_TacVest_oli is over its capacity (112 of 100), as in the original
- group 3 derelictus2: V_TacVest_camo is over its capacity (162 of 100), as in the original
- group 3 derelictus3: U_BG_Guerilla2_3 is over its capacity (32 of 30), as in the original
- group 20 wp6: waypoint was attached to a map building (house position 0); kept at its position, attachment dropped
- trigger 5: 'WEST' GUER D trigger -> FHQ detection (GUER present, FHQ_fnc_detectedBy on FHQ_playableUnits)
- FHQ tasks: flag obj1 -> state of task1: 3 condition(s) now FHQ_fnc_ttAreTasksSuccessful, its assignments and publicVariable removed
- FHQ tasks: flag obj2 -> state of task2: 3 condition(s) now FHQ_fnc_ttAreTasksSuccessful, its assignments and publicVariable removed
- FHQ tasks: flag obj3 -> state of task3: 1 condition(s) now FHQ_fnc_ttAreTasksSuccessful, its assignments and publicVariable removed
- description.ext CfgWeapons/CfgMagazines (two Makarovs) not carried over: under those names the game never read them as a gear pool

## Ep 06 - co@10_pmcvcro_06_semideus_rabiosus.altis

| | Original | Eden |
|---|---|---|
| crewed vehicles | 3 | 3 |
| diary records |  | 5 |
| empty objects | 39 | 39 |
| groups |  | 25 |
| logics | 2 | 1 |
| markers | 16 | 16 |
| tasks |  | 5 |
| triggers | 11 | 11 |
| units | 52 | 52 |
| waypoints | 24 | 24 |

Dropped: `logic MartaManager` x1

Review:
- task task1: waypoint text 'courier' -> its title 'Destroy Bluking karts.'
- task task1: no destination in the original; pointed at marker 'obj1' from its text
- task task2: waypoint text 'commander' -> its title 'Destroy Vrana karts.'
- task task2: no destination in the original; pointed at marker 'obj2' from its text
- task task3: waypoint text 'ammo trucks' -> its title 'Eliminate the reporters.'
- task task3: no destination in the original; pointed at marker 'obj3' from its text
- task task4: waypoint text 'ammo trucks' -> its title 'Eliminate the manager.'
- task task4: no destination in the original; pointed at marker 'obj4' from its text
- task task5: waypoint text 'ammo trucks' -> its title 'Disappear.'
- task task5: no destination in the original; pointed at marker 'obj5' from its text
- unit inits: perdistussquad -> perditussquad (5 inits): the triggers read perditussquad, so the original's typo broke the "cannot raise Perditus" check
- FHQ tasks: flag obj1 -> state of task1: 3 condition(s) now FHQ_fnc_ttAreTasksSuccessful, its assignments and publicVariable removed
- FHQ tasks: flag obj2 -> state of task2: 3 condition(s) now FHQ_fnc_ttAreTasksSuccessful, its assignments and publicVariable removed
- FHQ tasks: flag obj3 -> state of task3: 3 condition(s) now FHQ_fnc_ttAreTasksSuccessful, its assignments and publicVariable removed
- FHQ tasks: flag obj4 -> state of task4: 3 condition(s) now FHQ_fnc_ttAreTasksSuccessful, its assignments and publicVariable removed
- FHQ tasks: flag obj5 -> state of task5: 1 condition(s) now FHQ_fnc_ttAreTasksSuccessful, its assignments and publicVariable removed
- description.ext CfgWeapons/CfgMagazines (two Makarovs) not carried over: under those names the game never read them as a gear pool

## Ep 07 - co@10_pmcvcro_07_caesiae_maria.altis

| | Original | Eden |
|---|---|---|
| crewed vehicles | 2 | 2 |
| diary records |  | 5 |
| empty objects | 44 | 44 |
| groups |  | 17 |
| logics | 2 | 1 |
| markers | 16 | 16 |
| tasks |  | 4 |
| triggers | 11 | 11 |
| units | 44 | 44 |
| waypoints | 50 | 50 |

Dropped: `logic MartaManager` x1

Review:
- task task1: waypoint text 'courier' -> its title 'Ambush the transport.'
- task task1: no destination in the original; pointed at marker 'obj1' from its text
- task task2: waypoint text 'commander' -> its title 'Seize the camp.'
- task task2: no destination in the original; pointed at marker 'obj2' from its text
- task task3: waypoint text 'ammo trucks' -> its title 'Cover the prison break.'
- task task3: no destination in the original; pointed at marker 'obj3' from its text
- task task4: waypoint text 'ammo trucks' -> its title 'Disappear.'
- task task4: no destination in the original; pointed at marker 'obj4' from its text
- trigger !alive p1 AND !alive p2 AND !alive p3 AND !alive p4 AND !alive p5 AND !alive p6: LOOSE type removed: it also sets end1, whose trigger ends the mission as failed 10-30 s later, after the radio call
- group 2 perditus3: V_BandollierB_oli is over its capacity (92 of 80), as in the original
- group 2 perditus5: V_TacVest_oli is over its capacity (112 of 100), as in the original
- group 3 derelictus5: U_BG_Guerrilla_6_1 is over its capacity (31 of 30), as in the original
- trigger 4: 'WEST' GUER D trigger -> FHQ detection (GUER present, FHQ_fnc_detectedBy on FHQ_playableUnits)
- FHQ tasks: flag obj2 left as is: condition 'alarm1 == 1 OR obj2 == 1;' is not a plain AND
- FHQ tasks: flag obj3 left as is: it is also set without a task, or to another value
- FHQ tasks: flag obj1 -> state of task1: 2 condition(s) now FHQ_fnc_ttAreTasksSuccessful, its assignments and publicVariable removed
- FHQ tasks: flag obj4 -> state of task4: 1 condition(s) now FHQ_fnc_ttAreTasksSuccessful, its assignments and publicVariable removed
- JBOY\ scripts, Sound\ and CfgSounds kept as they were; their code is at the end of init.sqf
- description.ext CfgWeapons/CfgMagazines (two Makarovs) not carried over: under those names the game never read them as a gear pool

## Ep 08 - co@10_pmcvcro_08_canes_currunt.altis

| | Original | Eden |
|---|---|---|
| crewed vehicles | 3 | 3 |
| diary records |  | 5 |
| empty objects | 20 | 20 |
| groups |  | 12 |
| logics | 2 | 1 |
| markers | 17 | 17 |
| tasks |  | 3 |
| triggers | 10 | 10 |
| units | 55 | 55 |
| waypoints | 41 | 41 |

Dropped: `logic MartaManager` x1

Review:
- task task1: waypoint text 'courier' -> its title 'Deliver the backpack.'
- task task1: no destination in the original; pointed at marker 'fob_cuprum' from its text
- task task2: waypoint text 'commander' -> its title 'Reach the safe house.'
- task task2: no destination in the original; pointed at marker 'obj2' from its text
- task task3: waypoint text 'courier' -> its title 'Destroy the helicopters (optional).'
- task task3: no destination in the original; still none
- group 3 derelictus1: V_PlateCarrierIA1_dgtl is over its capacity (124 of 120), as in the original
- group 3 derelictus2: U_BG_leader is over its capacity (48 of 40), as in the original
- group 3 derelictus3: U_BG_Guerilla2_3 is over its capacity (32 of 30), as in the original
- group 3 derelictus3: V_TacVest_oli is over its capacity (116 of 100), as in the original
- group 3 derelictus4: U_BG_Guerilla2_1 is over its capacity (32 of 30), as in the original
- group 3 derelictus4: V_BandollierB_blk is over its capacity (92 of 80), as in the original
- group 3 derelictus5: V_PlateCarrierIA1_dgtl is over its capacity (128 of 120), as in the original
- group 7 wp2: set to AWARE: the group starts SAFE and would walk from here
- group 9 wp1: set to AWARE: the group starts SAFE and would walk from here
- object chopper1: flying aircraft: crewed in Eden by its moveInDriver pilot, placed 150 m up so it starts flying
- object chopper2: flying aircraft: crewed in Eden by its moveInDriver pilot, placed 150 m up so it starts flying
- FHQ tasks: flag obj1 -> state of task1: 3 condition(s) now FHQ_fnc_ttAreTasksSuccessful, its assignments and publicVariable removed
- FHQ tasks: flag obj2 -> state of task2: 1 condition(s) now FHQ_fnc_ttAreTasksSuccessful, its assignments and publicVariable removed
- FHQ tasks: flag obj3 -> state of task3: 0 condition(s) now FHQ_fnc_ttAreTasksSuccessful, its assignments and publicVariable removed
- description.ext CfgWeapons/CfgMagazines (two Makarovs) not carried over: under those names the game never read them as a gear pool

## Ep 09 - co@10_pmcvcro_09_terriculi.altis

| | Original | Eden |
|---|---|---|
| diary records |  | 5 |
| empty objects | 20 | 20 |
| groups |  | 9 |
| logics | 2 | 1 |
| markers | 10 | 10 |
| tasks |  | 3 |
| triggers | 11 | 11 |
| units | 38 | 38 |
| waypoints | 10 | 10 |

Dropped: `logic MartaManager` x1

Review:
- task task1: waypoint text 'courier' -> its title 'Defend FOB Aurum.'
- task task1: no destination in the original; pointed at marker 'fob_aurum' from its text
- task task2: waypoint text 'commander' -> its title 'Investigate the area.'
- task task2: no destination in the original; pointed at marker 'obj2' from its text
- task task3: waypoint text 'courier' -> its title 'Corona must survive.'
- task task3: no destination in the original; still none
- unit inits: perdistussquad -> perditussquad (5 inits): the triggers read perditussquad, so the original's typo broke the "cannot raise Perditus" check
- trigger !alive corona1: LOOSE type removed: it also sets end1, whose trigger ends the mission as failed 10-30 s later, after the radio call
- group 2 perditus1: keeps the kit from its init; loadouts\nov01.sqf not used
- group 2 perditus2: keeps the kit from its init; loadouts\nov02.sqf not used
- group 2 perditus3: keeps the kit from its init; loadouts\nov03.sqf not used
- group 2 perditus4: keeps the kit from its init; loadouts\nov04.sqf not used
- group 2 perditus5: keeps the kit from its init; loadouts\nov05.sqf not used
- group 3 derelictus1: keeps the kit from its init; loadouts\nov06.sqf not used
- group 3 derelictus2: keeps the kit from its init; loadouts\nov07.sqf not used
- group 3 derelictus3: keeps the kit from its init; loadouts\nov08.sqf not used
- group 3 derelictus4: keeps the kit from its init; loadouts\nov09.sqf not used
- group 3 derelictus5: keeps the kit from its init; loadouts\nov10.sqf not used
- group 4 d13: 1 x CUP_30Rnd_9x19_MP5 doesn't fit in U_B_Wetsuit; left out, as in the game
- group 5 wp1: set to AWARE: the group starts SAFE and would walk from here
- group 6 d23: 1 x CUP_30Rnd_9x19_MP5 doesn't fit in U_B_Wetsuit; left out, as in the game
- group 6 d21: 1 x CUP_30Rnd_9x19_MP5 doesn't fit in U_B_Wetsuit; left out, as in the game
- group 6 B_diver_F: 1 x CUP_30Rnd_9x19_MP5 doesn't fit in U_B_Wetsuit; left out, as in the game
- FHQ tasks: flag obj1 -> state of task1: 1 condition(s) now FHQ_fnc_ttAreTasksSuccessful, its assignments and publicVariable removed
- FHQ tasks: flag obj2 -> state of task2: 1 condition(s) now FHQ_fnc_ttAreTasksSuccessful, its assignments and publicVariable removed
- description.ext CfgWeapons/CfgMagazines (two Makarovs) not carried over: under those names the game never read them as a gear pool

## Ep 10 - co@10_pmcvcro_10_argentum_vivum.altis

| | Original | Eden |
|---|---|---|
| diary records |  | 5 |
| empty objects | 32 | 32 |
| groups |  | 15 |
| logics | 3 | 2 |
| markers | 9 | 9 |
| tasks |  | 3 |
| triggers | 16 | 16 |
| units | 44 | 44 |
| waypoints | 36 | 36 |

Dropped: `logic MartaManager` x1

Review:
- task task1: waypoint text 'courier' -> its title 'Clear the LZ and exfiltrate'
- task task1: no destination in the original; pointed at marker 'end' from its text
- task task2: waypoint text 'commander' -> its title 'Corona must survive.'
- task task2: no destination in the original; still none
- task task3: waypoint text 'ammo trucks' -> its title 'Terminus must survive.'
- task task3: no destination in the original; still none
- unit inits: perdistussquad -> perditussquad (5 inits): the triggers read perditussquad, so the original's typo broke the "cannot raise Perditus" check
- trigger !alive corona1: LOOSE type removed: it also sets end1, whose trigger ends the mission as failed 10-30 s later, after the radio call
- trigger !alive terminus1 AND !alive terminus2: LOOSE type removed: it also sets end1, whose trigger ends the mission as failed 10-30 s later, after the radio call
- group 1 derelictus5: U_BG_Guerrilla_6_1 is over its capacity (34 of 30), as in the original
- group 8 I_Soldier_AA_F: unit set to FLY in the original (paradrop?); placed at its map position
- object terminus1: flying aircraft: crewed in Eden by its moveInDriver pilot, placed 50 m up so it starts flying
- object terminus2: flying aircraft: crewed in Eden by its moveInDriver pilot, placed 50 m up so it starts flying
- trigger ALARM: 'WEST' GUER D trigger -> FHQ detection (GUER present, FHQ_fnc_detectedBy on FHQ_playableUnits)
- FHQ tasks: flag obj1 -> state of task1, task2, task3: 1 condition(s) now FHQ_fnc_ttAreTasksSuccessful, its assignments and publicVariable removed
- description.ext CfgWeapons/CfgMagazines (two Makarovs) not carried over: under those names the game never read them as a gear pool
