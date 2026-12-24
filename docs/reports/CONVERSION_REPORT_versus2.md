# Versus 2 A2 -> A3 conversion report (Thirsk)

Converted with `scripts\a2a3\convert.py`. Every unit, vehicle and prop classname in the
output was checked against the CfgVehicles dump (CUP or vanilla A3 addons only).

## Episodes

| Ep | Source | Output |
|---|---|---|
| 01 | co@05_ace_versus2_imperium.thirsk | co@05_ace_versus2_01_imperium.Thirsk |
| 02 | co@05_ace_versus2_archipirata.thirsk | co@05_ace_versus2_02_archipirata.Thirsk |
| 03 | co@05_ace_versus2_pro_pecunia.thirsk | co@05_ace_versus2_03_pro_pecunia.Thirsk |
| 04 | co@05_ace_versus2_flagellum.thirsk | co@05_ace_versus2_04_flagellum.Thirsk |
| 05 | co@05_ace_versus2_lex_talionis.thirsk | co@05_ace_versus2_05_lex_talionis.Thirsk |
| 06 | co@05_ace_versus2_caveat.thirsk | co@05_ace_versus2_06_caveat.Thirsk |
| 07 | co@05_ace_versus2_iugulatus.thirsk | co@05_ace_versus2_07_iugulatus.Thirsk |

## Missing (find these later)


## Substitutions that are not like-for-like

- `ACE_ConcertinaWire`: ACE2 concertina wire; using the A2-style razor wire fence
- `ACE_Pomz_Editor`: POMZ stake mine (lethal tripwire); using the vanilla APERS tripwire mine
- `Old_bike_TK_CIV_EP1`: Bicycle has no CUP/A3 model; using a TT650 motorbike
- `Pastor`: A2 German shepherd; vanilla Alsatian
- `Pickup_PK_INS`: PK pickup; using the CUP Datsun PK
- `car_sedan`: A2 sedan has no CUP model; using the vanilla hatchback

## Dropped classes (all missions)

- `logic ACE_Wounds_Logic` x7
- `logic MartaManager` x7
- `logic BIS_SRRS_Logic` x7
- `RHSDecalsWallFlag90x135` x1

## Class substitutions (all missions)

- `ACE_ConcertinaWire -> Fort_RazorWire` x2
- `ACE_Pomz_Editor -> APERSTripMine` x13
- `ACE_WeaponBox_RU -> CUP_BOX_RU_Wps_F` x1
- `ACamp -> ACamp_EP1` x1
- `ATV_CZ_EP1 -> B_Quadbike_01_F` x7
- `An2_TK_EP1 -> CUP_O_AN2_TK` x1
- `ArmoredSUV_PMC -> CUP_I_SUV_Armored_ION` x1
- `Assistant -> CUP_C_C_Assistant_01` x2
- `BAF_L2A1_Tripod_W -> CUP_B_L111A1_BAF_WDL` x7
- `CDF_Soldier -> CUP_B_CDF_Soldier_FST` x2
- `CIV_Contractor1_BAF -> CUP_I_PMC_Contractor1` x7
- `CZ_Special_Forces_Scout_DES_EP1 -> CUP_B_CZ_SpecOps_Scout_DES` x1
- `CampEast -> CampEast_EP1` x14
- `Citizen1 -> CUP_C_C_Citizen_01` x1
- `Citizen2 -> CUP_C_C_Citizen_02` x4
- `Citizen3 -> CUP_C_C_Citizen_03` x2
- `Citizen4 -> CUP_C_C_Citizen_04` x1
- `Functionary1 -> CUP_C_C_Functionary_01` x13
- `Functionary2 -> CUP_C_C_Functionary_02` x6
- `GUE_Soldier_Sniper -> CUP_I_GUE_Sniper` x5
- `Ins_Soldier_1 -> CUP_O_INS_Soldier` x17
- `Ins_Villager3 -> CUP_O_INS_Villager3` x27
- `Ins_Villager4 -> CUP_O_INS_Villager4` x18
- `Ins_Woodlander1 -> CUP_O_INS_Woodlander1` x37
- `Ins_Woodlander2 -> CUP_O_INS_Woodlander2` x16
- `Ins_Woodlander3 -> CUP_O_INS_Woodlander3` x31
- `Ins_Worker2 -> CUP_O_INS_Worker2` x25
- `Kamaz -> CUP_O_Kamaz_RU` x7
- `Mi17_Civilian -> CUP_C_Mi17_Civilian_RU` x1
- `Old_bike_TK_CIV_EP1 -> CUP_C_TT650_CIV` x5
- `PBX -> CUP_C_PBX_CIV` x6
- `Pastor -> Alsatian_Random_F` x3
- `Pickup_PK_GUE -> CUP_I_Datsun_PK` x1
- `Pickup_PK_INS -> CUP_O_Datsun_PK` x2
- `Pilot -> CUP_C_C_Pilot_01` x2
- `Priest -> CUP_C_C_Priest_01` x16
- `Profiteer1 -> CUP_C_C_Profiteer_01` x2
- `Profiteer2 -> CUP_C_C_Profiteer_02` x2
- `Profiteer4 -> CUP_C_C_Profiteer_04` x1
- `RHIB -> CUP_B_RHIB_USMC` x3
- `RU_Functionary1 -> CUP_C_R_Functionary_01` x1
- `RU_Functionary2 -> CUP_C_R_Functionary_02` x1
- `RU_Priest -> CUP_C_R_Priest_01` x14
- `RU_Profiteer2 -> CUP_C_R_Profiteer_02` x1
- `RU_Profiteer3 -> CUP_C_R_Profiteer_03` x2
- `RU_Profiteer4 -> CUP_C_R_Profiteer_04` x1
- `RU_Soldier -> CUP_O_RU_Soldier` x4
- `RU_Villager1 -> CUP_C_R_Villager_01` x1
- `RU_Villager2 -> CUP_C_R_Villager_02` x1
- `RU_Villager3 -> CUP_C_R_Villager_03` x2
- `RU_Woodlander1 -> CUP_C_R_Woodlander_01` x1
- `RU_Woodlander2 -> CUP_C_R_Woodlander_02` x1
- `RU_Woodlander3 -> CUP_C_R_Woodlander_03` x1
- `RU_Woodlander4 -> CUP_C_R_Woodlander_04` x1
- `RU_Worker1 -> CUP_C_R_Worker_01` x2
- `RU_Worker2 -> CUP_C_R_Worker_02` x1
- `RU_Worker3 -> CUP_C_R_Worker_03` x2
- `RU_Worker4 -> CUP_C_R_Worker_04` x2
- `Rocker1 -> CUP_C_C_Rocker_01` x1
- `Rocker2 -> CUP_C_C_Rocker_02` x1
- `Rocker3 -> CUP_C_C_Rocker_03` x1
- `Rocker4 -> CUP_C_C_Rocker_04` x1
- `SUV_PMC -> CUP_I_SUV_ION` x21
- `SUV_UN_EP1 -> CUP_I_SUV_UNO` x1
- `SchoolTeacher -> CUP_C_C_Schoolteacher_01` x1
- `Skoda -> CUP_C_Skoda_White_CIV` x1
- `SkodaRed -> CUP_C_Skoda_Red_CIV` x1
- `Smallboat_1 -> C_Rubberboat` x1
- `Soldier_AT_PMC -> CUP_I_PMC_Soldier_AT` x3
- `Soldier_Crew_PMC -> CUP_I_PMC_Crew` x5
- `Soldier_Engineer_PMC -> CUP_I_PMC_Engineer` x3
- `Soldier_GL_M16A2_PMC -> CUP_I_PMC_Soldier_GL_M16A2` x1
- `Soldier_MG_PKM_PMC -> CUP_I_PMC_Soldier_MG_PKM` x4
- `Soldier_Medic_PMC -> CUP_I_PMC_Medic` x6
- `Soldier_PMC -> CUP_I_PMC_Soldier` x4
- `Soldier_Pilot_PMC -> CUP_I_PMC_Pilot` x2
- `Soldier_TL_PMC -> CUP_I_PMC_Soldier_TL` x13
- `T34 -> CUP_I_T34_NAPA` x1
- `TK_CIV_Worker02_EP1 -> CUP_C_TK_Man_02` x1
- `TT650_Civ -> CUP_C_TT650_CIV` x2
- `TT650_TK_CIV_EP1 -> CUP_C_TT650_TK_CIV` x7
- `UH1H_TK_GUE_EP1 -> CUP_I_UH1H_TK_GUE` x2
- `USVehicleBox -> CUP_BOX_US_ARMY_AmmoVeh_F` x7
- `UralCivil2 -> CUP_C_Ural_Civ_02` x2
- `V3S_Civ -> CUP_C_V3S_Covered_TKC` x2
- `V3S_Gue -> CUP_V3S_Open_NAPA` x2
- `V3S_Open_TK_CIV_EP1 -> CUP_C_V3S_Open_TKC` x2
- `VWGolf -> CUP_C_Golf4_red_Civ` x1
- `Villager1 -> CUP_C_C_Villager_01` x3
- `Villager2 -> CUP_C_C_Villager_02` x8
- `Villager4 -> CUP_C_C_Villager_04` x1
- `VolhaLimo_TK_CIV_EP1 -> CUP_C_Volha_Limo_TKCIV` x1
- `Volha_1_TK_CIV_EP1 -> CUP_C_Volha_Blue_TKCIV` x2
- `Volha_2_TK_CIV_EP1 -> CUP_C_Volha_Gray_TKCIV` x3
- `Woodlander2 -> CUP_C_C_Woodlander_02` x1
- `Woodlander3 -> CUP_C_C_Woodlander_03` x2
- `Worker1 -> CUP_C_C_Worker_01` x2
- `Worker2 -> CUP_C_C_Worker_02` x1
- `Worker3 -> CUP_C_C_Worker_03` x3
- `Worker4 -> CUP_C_C_Worker_04` x4
- `car_sedan -> C_Hatchback_01_F` x1
- `datsun1_civil_1_open -> CUP_C_Datsun_Plain` x2
- `datsun1_civil_2_covered -> CUP_C_Datsun_Covered` x1
- `datsun1_civil_3_open -> CUP_C_Datsun_4seat` x2
- `detected-by trigger -> FHQ_fnc_detectedBy` x4
- `hilux1_civil_1_open -> CUP_O_Hilux_unarmed_CR_CIV` x4
- `hilux1_civil_2_covered -> CUP_O_Hilux_unarmed_CR_CIV_Red` x1
- `hilux1_civil_3_open_EP1 -> CUP_O_Hilux_unarmed_TK_CIV_White` x1
- `objective flag -> FHQ task state` x30

## Ep 01 - co@05_ace_versus2_imperium.thirsk

| | A2 | A3 |
|---|---|---|
| crewed vehicles | 1 | 1 |
| diary records |  | 3 |
| empty objects | 38 | 38 |
| groups |  | 28 |
| logics | 3 |  |
| markers | 6 | 6 |
| tasks |  | 3 |
| triggers | 8 | 8 |
| units | 38 | 38 |
| waypoints | 40 | 40 |

Dropped: `logic ACE_Wounds_Logic` x1, `logic MartaManager` x1, `logic BIS_SRRS_Logic` x1

Review:
- group 1 Functionary1: CUP_C_C_Functionary_01: CUP_40Rnd_46x30_MP7 overfills the uniform
- group 1 Functionary1: CUP_C_C_Functionary_01: SmokeShellOrange overfills the uniform
- group 1 Functionary1: CUP_C_C_Functionary_01: CUP_12Rnd_45ACP_mk23 overfills the uniform
- object gunship1: A2 FLY aircraft: crewed in Eden by its moveInDriver pilot, placed 40 m up so it starts flying
- trigger ALARM1: A2 'GUER' EAST D trigger -> FHQ detection (EAST present, FHQ_fnc_detectedBy on FHQ_playableUnits)
- FHQ tasks: flag VictoryCondition1 -> state of task1: 4 condition(s) now FHQ_fnc_ttAreTasksSuccessful, its assignments and publicVariable removed
- FHQ tasks: flag VictoryCondition2 -> state of task2: 4 condition(s) now FHQ_fnc_ttAreTasksSuccessful, its assignments and publicVariable removed
- FHQ tasks: flag VictoryCondition3 -> state of task3: 1 condition(s) now FHQ_fnc_ttAreTasksSuccessful, its assignments and publicVariable removed

## Ep 02 - co@05_ace_versus2_archipirata.thirsk

| | A2 | A3 |
|---|---|---|
| diary records |  | 3 |
| empty objects | 39 | 39 |
| groups |  | 21 |
| logics | 3 |  |
| markers | 12 | 12 |
| tasks |  | 5 |
| triggers | 13 | 13 |
| units | 41 | 41 |
| waypoints | 42 | 42 |

Dropped: `logic ACE_Wounds_Logic` x1, `logic MartaManager` x1, `logic BIS_SRRS_Logic` x1

Review:
- group 10 Functionary2: CUP_C_C_Functionary_02: CUP_40Rnd_46x30_MP7 overfills the uniform
- group 10 Functionary2: CUP_C_C_Functionary_02: SmokeShellOrange overfills the uniform
- group 10 Functionary2: CUP_C_C_Functionary_02: CUP_12Rnd_45ACP_mk23 overfills the uniform
- trigger 10: A2 'GUER' EAST D trigger -> FHQ detection (EAST present, FHQ_fnc_detectedBy on FHQ_playableUnits)
- group 18 wp2: set to AWARE: the group starts SAFE and would walk from here
- group 19 wp2: set to AWARE: the group starts SAFE and would walk from here
- group 20 wp2: set to AWARE: the group starts SAFE and would walk from here
- FHQ tasks: flag VictoryCondition1 -> state of task1: 3 condition(s) now FHQ_fnc_ttAreTasksSuccessful, its assignments and publicVariable removed
- FHQ tasks: flag VictoryCondition2 -> state of task2: 3 condition(s) now FHQ_fnc_ttAreTasksSuccessful, its assignments and publicVariable removed
- FHQ tasks: flag VictoryCondition3 -> state of task3: 3 condition(s) now FHQ_fnc_ttAreTasksSuccessful, its assignments and publicVariable removed
- FHQ tasks: flag VictoryCondition4 -> state of task4: 3 condition(s) now FHQ_fnc_ttAreTasksSuccessful, its assignments and publicVariable removed
- FHQ tasks: flag VictoryCondition5 -> state of task5: 1 condition(s) now FHQ_fnc_ttAreTasksSuccessful, its assignments and publicVariable removed

## Ep 03 - co@05_ace_versus2_pro_pecunia.thirsk

| | A2 | A3 |
|---|---|---|
| diary records |  | 3 |
| empty objects | 29 | 29 |
| groups |  | 19 |
| logics | 3 |  |
| markers | 6 | 6 |
| tasks |  | 5 |
| triggers | 13 | 13 |
| units | 52 | 52 |
| waypoints | 42 | 42 |

Dropped: `logic ACE_Wounds_Logic` x1, `logic MartaManager` x1, `logic BIS_SRRS_Logic` x1

Review:
- group 1 Functionary1: CUP_C_C_Functionary_01: CUP_40Rnd_46x30_MP7 overfills the uniform
- group 1 Functionary1: CUP_C_C_Functionary_01: SmokeShellOrange overfills the uniform
- group 1 Functionary1: CUP_C_C_Functionary_01: CUP_12Rnd_45ACP_mk23 overfills the uniform
- object gunship1: A2 FLY aircraft: crewed in Eden by its moveInDriver pilot, placed 40 m up so it starts flying
- FHQ tasks: flag VictoryCondition3 left as is: each of its tasks is also set succeeded without it
- FHQ tasks: flag VictoryCondition1 -> state of task1: 4 condition(s) now FHQ_fnc_ttAreTasksSuccessful, its assignments and publicVariable removed
- FHQ tasks: flag VictoryCondition2 -> state of task2: 3 condition(s) now FHQ_fnc_ttAreTasksSuccessful, its assignments and publicVariable removed
- FHQ tasks: flag VictoryCondition4 -> state of task4: 2 condition(s) now FHQ_fnc_ttAreTasksSuccessful, its assignments and publicVariable removed
- FHQ tasks: flag VictoryCondition5 -> state of task5: 1 condition(s) now FHQ_fnc_ttAreTasksSuccessful, its assignments and publicVariable removed

## Ep 04 - co@05_ace_versus2_flagellum.thirsk

| | A2 | A3 |
|---|---|---|
| diary records |  | 3 |
| empty objects | 33 | 32 |
| groups |  | 22 |
| logics | 3 |  |
| markers | 7 | 7 |
| tasks |  | 4 |
| triggers | 10 | 10 |
| units | 57 | 57 |
| waypoints | 20 | 20 |

Dropped: `logic ACE_Wounds_Logic` x1, `logic MartaManager` x1, `logic BIS_SRRS_Logic` x1, `RHSDecalsWallFlag90x135` x1

Review:
- group 1 Functionary1: CUP_C_C_Functionary_01: CUP_40Rnd_46x30_MP7 overfills the uniform
- group 1 Functionary1: CUP_C_C_Functionary_01: SmokeShellOrange overfills the uniform
- group 1 Functionary1: CUP_C_C_Functionary_01: CUP_12Rnd_45ACP_mk23 overfills the uniform
- group 7 Priest: CUP_C_C_Priest_01: CUP_30Rnd_9x19_MP5 overfills the uniform
- group 22 Priest: CUP_C_C_Priest_01: CUP_30Rnd_9x19_MP5 overfills the uniform
- group 23 Priest: CUP_C_C_Priest_01: CUP_30Rnd_9x19_MP5 overfills the uniform
- trigger area1: A2 'GUER' EAST D trigger -> FHQ detection (EAST present, FHQ_fnc_detectedBy on FHQ_playableUnits)
- trigger area2: A2 'GUER' EAST D trigger -> FHQ detection (EAST present, FHQ_fnc_detectedBy on FHQ_playableUnits)
- FHQ tasks: flag VictoryCondition1 -> state of task1: 3 condition(s) now FHQ_fnc_ttAreTasksSuccessful, its assignments and publicVariable removed
- FHQ tasks: flag VictoryCondition2 -> state of task2: 3 condition(s) now FHQ_fnc_ttAreTasksSuccessful, its assignments and publicVariable removed
- FHQ tasks: flag VictoryCondition3 -> state of task3: 3 condition(s) now FHQ_fnc_ttAreTasksSuccessful, its assignments and publicVariable removed
- FHQ tasks: flag VictoryCondition4 -> state of task4: 1 condition(s) now FHQ_fnc_ttAreTasksSuccessful, its assignments and publicVariable removed
- briefing: link to marker 'obj4' (not in the original mission) removed
- task task4: destination marker 'obj4' is not in the original mission (A2 put it at the map corner); destination removed

## Ep 05 - co@05_ace_versus2_lex_talionis.thirsk

| | A2 | A3 |
|---|---|---|
| diary records |  | 3 |
| empty objects | 31 | 31 |
| groups |  | 29 |
| logics | 3 |  |
| markers | 9 | 9 |
| tasks |  | 5 |
| triggers | 11 | 11 |
| units | 67 | 67 |
| waypoints | 43 | 43 |

Dropped: `logic ACE_Wounds_Logic` x1, `logic MartaManager` x1, `logic BIS_SRRS_Logic` x1

Review:
- group 5 Functionary2: CUP_C_C_Functionary_02: CUP_40Rnd_46x30_MP7 overfills the uniform
- group 5 Functionary2: CUP_C_C_Functionary_02: SmokeShellOrange overfills the uniform
- group 5 Functionary2: CUP_C_C_Functionary_02: CUP_12Rnd_45ACP_mk23 overfills the uniform
- group 13 c3: CUP_C_C_Functionary_02: CUP_8Rnd_762x25_TT overfills the uniform
- group 24 Assistant: CUP_C_C_Assistant_01: CUP_8Rnd_762x25_TT overfills the uniform
- group 6 wp2: set to AWARE: the group starts SAFE and would walk from here
- group 7 wp2: set to AWARE: the group starts SAFE and would walk from here
- group 10 wp2: set to AWARE: the group starts SAFE and would walk from here
- group 11 wp2: set to AWARE: the group starts SAFE and would walk from here
- group 25 wp1: set to AWARE: the group starts SAFE and would walk from here
- FHQ tasks: flag VictoryCondition1 -> state of task1: 4 condition(s) now FHQ_fnc_ttAreTasksSuccessful, its assignments and publicVariable removed
- FHQ tasks: flag VictoryCondition2 -> state of task2: 3 condition(s) now FHQ_fnc_ttAreTasksSuccessful, its assignments and publicVariable removed
- FHQ tasks: flag VictoryCondition3 -> state of task3: 3 condition(s) now FHQ_fnc_ttAreTasksSuccessful, its assignments and publicVariable removed
- FHQ tasks: flag VictoryCondition4 -> state of task4: 3 condition(s) now FHQ_fnc_ttAreTasksSuccessful, its assignments and publicVariable removed
- FHQ tasks: flag VictoryCondition5 -> state of task5: 1 condition(s) now FHQ_fnc_ttAreTasksSuccessful, its assignments and publicVariable removed

## Ep 06 - co@05_ace_versus2_caveat.thirsk

| | A2 | A3 |
|---|---|---|
| diary records |  | 3 |
| empty objects | 26 | 26 |
| groups |  | 10 |
| logics | 3 |  |
| markers | 9 | 9 |
| tasks |  | 4 |
| triggers | 8 | 8 |
| units | 31 | 31 |
| waypoints | 16 | 16 |

Dropped: `logic ACE_Wounds_Logic` x1, `logic MartaManager` x1, `logic BIS_SRRS_Logic` x1

Review:
- group 5 Functionary2: CUP_C_C_Functionary_02: CUP_40Rnd_46x30_MP7 overfills the uniform
- group 5 Functionary2: CUP_C_C_Functionary_02: SmokeShellOrange overfills the uniform
- group 5 Functionary2: CUP_C_C_Functionary_02: CUP_12Rnd_45ACP_mk23 overfills the uniform
- group 6 Worker1: CUP_C_C_Worker_01: CUP_30Rnd_45ACP_M3A1_M overfills the uniform
- group 12 RU_Villager2: CUP_C_R_Villager_02: CUP_30Rnd_45ACP_M3A1_M overfills the uniform
- group 12 RU_Villager3: CUP_C_R_Villager_03: CUP_30Rnd_45ACP_M3A1_M overfills the uniform
- trigger 6: A2 soundDet effect 'RadioMusic2_EP1' -> vanilla 'radio' sound
- group 6 wp3: set to AWARE: the group starts SAFE and would walk from here
- group 7 wp8: set to AWARE: the group starts SAFE and would walk from here
- group 12 wp3: set to AWARE: the group starts SAFE and would walk from here
- FHQ tasks: flag VictoryCondition1 -> state of task1: 2 condition(s) now FHQ_fnc_ttAreTasksSuccessful, its assignments and publicVariable removed
- FHQ tasks: flag VictoryCondition2 -> state of task2: 2 condition(s) now FHQ_fnc_ttAreTasksSuccessful, its assignments and publicVariable removed
- FHQ tasks: flag VictoryCondition3 -> state of task3: 2 condition(s) now FHQ_fnc_ttAreTasksSuccessful, its assignments and publicVariable removed
- FHQ tasks: flag VictoryCondition4 -> state of task4: 1 condition(s) now FHQ_fnc_ttAreTasksSuccessful, its assignments and publicVariable removed

## Ep 07 - co@05_ace_versus2_iugulatus.thirsk

| | A2 | A3 |
|---|---|---|
| diary records |  | 3 |
| empty objects | 26 | 26 |
| groups |  | 23 |
| logics | 4 | 1 |
| markers | 8 | 8 |
| tasks |  | 5 |
| triggers | 9 | 9 |
| units | 63 | 63 |
| waypoints | 18 | 18 |

Dropped: `logic ACE_Wounds_Logic` x1, `logic MartaManager` x1, `logic BIS_SRRS_Logic` x1

Review:
- group 5 Functionary2: CUP_C_C_Functionary_02: CUP_40Rnd_46x30_MP7 overfills the uniform
- group 5 Functionary2: CUP_C_C_Functionary_02: SmokeShellOrange overfills the uniform
- group 5 Functionary2: CUP_C_C_Functionary_02: CUP_12Rnd_45ACP_mk23 overfills the uniform
- group 11 assistant: CUP_C_C_Assistant_01: CUP_17Rnd_9x19_glock17 overfills the uniform
- group 19 Rocker4: CUP_C_C_Rocker_04: CUP_30Rnd_45ACP_M3A1_M overfills the uniform
- group 22 SchoolTeacher: CUP_C_C_Schoolteacher_01: CUP_10x_303_M overfills the uniform
- FHQ tasks: flag VictoryCondition1 -> state of task1: 3 condition(s) now FHQ_fnc_ttAreTasksSuccessful, its assignments and publicVariable removed
- FHQ tasks: flag VictoryCondition2 -> state of task2: 3 condition(s) now FHQ_fnc_ttAreTasksSuccessful, its assignments and publicVariable removed
- FHQ tasks: flag VictoryCondition3 -> state of task3: 3 condition(s) now FHQ_fnc_ttAreTasksSuccessful, its assignments and publicVariable removed
- FHQ tasks: flag VictoryCondition4 -> state of task4: 3 condition(s) now FHQ_fnc_ttAreTasksSuccessful, its assignments and publicVariable removed
- FHQ tasks: flag VictoryCondition5 -> state of task5: 1 condition(s) now FHQ_fnc_ttAreTasksSuccessful, its assignments and publicVariable removed
- POISTAinit.sqf: not referenced by the mission (disabled in A2); not copied
