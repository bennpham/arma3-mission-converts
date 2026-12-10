# One-off missions A2 -> A3 conversion report

Converted with `scripts\a2a3\convert.py`. Every unit, vehicle and prop classname in the
output was checked against the CfgVehicles dump (CUP or vanilla A3 addons only, plus the CWR3 Scud TEL).

## Episodes

| Ep | Source | Output |
|---|---|---|
| humbug | co09_humbug_thiefing.zargabad | co09_humbug_thiefing.Zargabad |
| scud | co10_scud_confiscation.provinggrounds_pmc | co10_scud_confiscation.ProvingGrounds_PMC |

## Missing (find these later)


## Substitutions that are not like-for-like

- `MAZ_543_SCUD_TK_EP1`: SCUD launcher has no CUP model; using the Cold War Rearmed III Scud-B TEL (Soviet markings, it has no Takistani ones)
- `Offroad_DSHKM_TK_GUE_EP1`: Offroad (DShKM) has no CUP Takistani guerrilla copy; using the Hilux (DShKM)
- `Old_bike_TK_INS_EP1`: Bicycle has no CUP/A3 model; using a TT650 motorbike

## Dropped classes (all missions)

- `logic FirstAidSystem` x3
- `logic BattleFieldClearance` x3
- `logic AlternativeInjurySimulation` x3
- `logic FunctionsManager` x1
- `logic Alice2Manager` x1
- `logic SilvieManager` x1

## Class substitutions (all missions)

- `BAF_ASoldier_MTP -> CUP_B_BAF_Soldier_AmmoBearer_MTP` x1
- `BAF_Jackal2_GMG_W -> CUP_B_Jackal2_GMG_GB_W` x2
- `BAF_Soldier_AAT_MTP -> CUP_B_BAF_Soldier_AsstAT_MTP` x1
- `BAF_Soldier_AT_MTP -> CUP_B_BAF_Soldier_RiflemanAT_MTP` x1
- `BAF_Soldier_EN_MTP -> CUP_B_BAF_Soldier_Engineer_MTP` x1
- `BAF_Soldier_GL_MTP -> CUP_B_BAF_Soldier_Grenadier_MTP` x1
- `BAF_Soldier_MG_MTP -> CUP_B_BAF_Soldier_HeavyGunner_MTP` x1
- `BAF_Soldier_Medic_MTP -> CUP_B_BAF_Soldier_Medic_MTP` x1
- `BAF_Soldier_SL_MTP -> CUP_B_BAF_Soldier_SquadLeader_MTP` x1
- `BAF_Soldier_SniperH_MTP -> CUP_B_BAF_Sniper_AS50_MTP` x1
- `BAF_Soldier_spotter_MTP -> CUP_B_BAF_Spotter_L85TWS_MTP` x1
- `BRDM2_TK_EP1 -> CUP_O_BRDM2_TKA` x2
- `BTR40_MG_TK_GUE_EP1 -> CUP_I_BTR40_MG_TKG` x2
- `DSHKM_TK_GUE_EP1 -> CUP_I_DSHKM_TK_GUE` x1
- `HMMWV_M1151_M2_DES_EP1 -> CUP_B_M1151_M2_USA` x4
- `INS_Soldier_1 -> CUP_O_INS_Soldier` x1
- `INS_Soldier_2 -> CUP_O_INS_Soldier_AK74` x2
- `INS_Soldier_AR -> CUP_O_INS_Soldier_AR` x2
- `INS_Soldier_AT -> CUP_O_INS_Soldier_AT` x1
- `INS_Soldier_CO -> CUP_O_INS_Officer` x2
- `INS_Soldier_GL -> CUP_O_INS_Soldier_GL` x2
- `Ins_Commander -> CUP_O_INS_Commander` x1
- `Ins_Lopotev -> CUP_O_INS_Story_Lopotev` x1
- `Ins_Soldier_1 -> CUP_O_INS_Soldier` x2
- `Ins_Soldier_2 -> CUP_O_INS_Soldier_AK74` x2
- `Ins_Soldier_AR -> CUP_O_INS_Soldier_AR` x1
- `M1126_ICV_M2_EP1 -> CUP_B_M1126_ICV_M2_Desert` x2
- `M113_UN_EP1 -> CUP_I_M113A3_UN` x1
- `M2StaticMG_US_EP1 -> CUP_B_M2StaticMG_US` x2
- `MAZ_543_SCUD_TK_EP1 -> cwr3_o_scud` x2
- `Offroad_DSHKM_TK_GUE_EP1 -> CUP_I_Hilux_DSHKM_TK` x2
- `Old_bike_TK_INS_EP1 -> CUP_C_TT650_TK_CIV` x9
- `Pickup_PK_TK_GUE_EP1 -> CUP_I_Datsun_PK_TK` x3
- `Priest -> CUP_C_C_Priest_01` x1
- `SUV_PMC -> CUP_I_SUV_ION` x1
- `SUV_UN_EP1 -> CUP_I_SUV_UNO` x8
- `Soldier_Bodyguard_AA12_PMC -> CUP_I_PMC_Bodyguard_AA12` x2
- `Soldier_Bodyguard_M4_PMC -> CUP_I_PMC_Bodyguard_M4` x2
- `Soldier_MG_PKM_PMC -> CUP_I_PMC_Soldier_MG_PKM` x1
- `T55_TK_EP1 -> CUP_O_T55_TK` x1
- `TK_GUE_Soldier_2_EP1 -> CUP_I_TK_GUE_Soldier_AK_47S` x2
- `TK_GUE_Soldier_3_EP1 -> CUP_I_TK_GUE_Soldier` x1
- `TK_GUE_Soldier_4_EP1 -> CUP_I_TK_GUE_Soldier_M16A2` x1
- `TK_GUE_Soldier_5_EP1 -> CUP_I_TK_GUE_Soldier` x2
- `TK_GUE_Soldier_AAT_EP1 -> CUP_I_TK_GUE_Soldier_AAT` x1
- `TK_GUE_Soldier_AR_EP1 -> CUP_I_TK_GUE_Soldier_AR` x7
- `TK_GUE_Soldier_AT_EP1 -> CUP_I_TK_GUE_Soldier_AT` x6
- `TK_GUE_Soldier_EP1 -> CUP_I_TK_GUE_Guerilla_Enfield` x11
- `TK_GUE_Soldier_HAT_EP1 -> CUP_I_TK_GUE_Soldier_HAT` x1
- `TK_GUE_Soldier_MG_EP1 -> CUP_I_TK_GUE_Soldier_MG` x2
- `TK_GUE_Soldier_TL_EP1 -> CUP_I_TK_GUE_Soldier_TL` x5
- `TK_GUE_Warlord_EP1 -> CUP_I_TK_GUE_Commander` x1
- `TK_INS_Bonesetter_EP1 -> CUP_O_TK_INS_Guerilla_Medic` x1
- `TK_INS_Soldier_3_EP1 -> CUP_O_TK_INS_Soldier` x3
- `TK_INS_Soldier_EP1 -> CUP_O_TK_INS_Soldier_Enfield` x4
- `TK_INS_Warlord_EP1 -> CUP_O_TK_INS_Commander` x1
- `TK_Soldier_AAT_EP1 -> CUP_O_TK_Soldier_AAT` x2
- `TK_Soldier_AMG_EP1 -> CUP_O_TK_Soldier_AMG` x2
- `TK_Soldier_AT_EP1 -> CUP_O_TK_Soldier_AT` x2
- `TK_Soldier_EP1 -> CUP_O_TK_Soldier` x2
- `TK_Soldier_GL_EP1 -> CUP_O_TK_Soldier_GL` x4
- `TK_Soldier_LAT_EP1 -> CUP_O_TK_Soldier_LAT` x2
- `TK_Soldier_MG_EP1 -> CUP_O_TK_Soldier_MG` x3
- `TK_Soldier_SL_EP1 -> CUP_O_TK_Soldier_SL` x2
- `TK_Special_Forces_EP1 -> CUP_O_TK_SpecOps` x4
- `TK_Special_Forces_MG_EP1 -> CUP_O_TK_SpecOps_MG` x1
- `TK_Special_Forces_TL_EP1 -> CUP_O_TK_SpecOps_TL` x1
- `UAZ_AGS30_INS -> CUP_O_UAZ_AGS30_CHDKZ` x1
- `UAZ_INS -> CUP_O_UAZ_Unarmed_CHDKZ` x1
- `UAZ_MG_INS -> CUP_O_UAZ_MG_CHDKZ` x1
- `UH60M_EP1 -> CUP_B_UH60M_US` x2
- `UN_CDF_Soldier_AT_EP1 -> CUP_I_UN_CDF_Soldier_AT_DST` x4
- `UN_CDF_Soldier_B_EP1 -> CUP_I_UN_CDF_Soldier_Backpack_DST` x1
- `UN_CDF_Soldier_EP1 -> CUP_I_UN_CDF_Soldier_DST` x7
- `UN_CDF_Soldier_Guard_EP1 -> CUP_I_UN_CDF_Guard_DST` x14
- `UN_CDF_Soldier_Light_EP1 -> CUP_I_UN_CDF_Soldier_Light_DST` x2
- `UN_CDF_Soldier_MG_EP1 -> CUP_I_UN_CDF_Soldier_MG_DST` x5
- `UN_CDF_Soldier_Officer_EP1 -> CUP_I_UN_CDF_Officer_DST` x1
- `UN_CDF_Soldier_SL_EP1 -> CUP_I_UN_CDF_Soldier_SL_DST` x3
- `US_Soldier_AAT_EP1 -> CUP_B_US_Soldier_AAT_UCP` x2
- `US_Soldier_AR_EP1 -> CUP_B_US_Soldier_AR_UCP` x4
- `US_Soldier_AT_EP1 -> CUP_B_US_Soldier_AT_UCP` x2
- `US_Soldier_Crew_EP1 -> CUP_B_US_Crew_UCP` x2
- `US_Soldier_EP1 -> CUP_B_US_Soldier_UCP` x4
- `US_Soldier_GL_EP1 -> CUP_B_US_Soldier_GL_UCP` x5
- `US_Soldier_LAT_EP1 -> CUP_B_US_Soldier_LAT_UCP` x4
- `US_Soldier_MG_EP1 -> CUP_B_US_Soldier_MG_UCP` x3
- `US_Soldier_Marksman_EP1 -> CUP_B_US_Soldier_Marksman_UCP` x2
- `US_Soldier_Medic_EP1 -> CUP_B_US_Medic_UCP` x4
- `US_Soldier_SL_EP1 -> CUP_B_US_Soldier_SL_UCP` x3
- `US_Soldier_TL_EP1 -> CUP_B_US_Soldier_TL_UCP` x7
- `UralOpen_INS -> CUP_O_Ural_Open_CHDKZ` x1
- `Ural_UN_EP1 -> CUP_I_Ural_UN` x6
- `V3S_TK_EP1 -> CUP_O_V3S_Covered_TKA` x2

## Ep humbug - co09_humbug_thiefing.zargabad

| | A2 | A3 |
|---|---|---|
| crewed vehicles | 15 | 15 |
| diary records |  | 4 |
| empty objects | 32 | 32 |
| groups |  | 40 |
| logics | 6 |  |
| markers | 3 | 3 |
| tasks |  | 3 |
| triggers | 6 | 6 |
| units | 133 | 133 |
| waypoints | 68 | 68 |

Dropped: `logic FunctionsManager` x1, `logic FirstAidSystem` x1, `logic BattleFieldClearance` x1, `logic AlternativeInjurySimulation` x1, `logic Alice2Manager` x1, `logic SilvieManager` x1

Review:
- scripts\lead.sqf: gear script inlined into the unit inits (Eden loadouts); not copied
- group 0 p1: CUP_O_TK_INS_Commander: CUP_PG7V_M overfills the vest
- scripts\rpg.sqf: gear script inlined into the unit inits (Eden loadouts); not copied
- group 0 p2: CUP_O_TK_INS_Soldier: CUP_PG7V_M overfills the vest
- group 0 p3: CUP_O_TK_INS_Soldier: CUP_PG7V_M overfills the vest
- group 0 p4: CUP_O_TK_INS_Soldier: CUP_PG7V_M overfills the vest
- scripts\reg.sqf: gear script inlined into the unit inits (Eden loadouts); not copied
- scripts\med.sqf: gear script inlined into the unit inits (Eden loadouts); not copied
- briefing.sqf: not copied (replaced by the loader briefing (scripts\briefing.sqf))
- fhqtt.sqf: not copied (replaced by the loader's FHQ TaskTracker functions)
- init.sqf: not copied (replaced by the loader init.sqf)
- scripts\infotext.sqf: not copied (replaced by the loader infotext (scripts\infotext.sqf))

## Ep scud - co10_scud_confiscation.provinggrounds_pmc

| | A2 | A3 |
|---|---|---|
| crewed vehicles | 8 | 8 |
| diary records |  | 6 |
| empty objects | 8 | 8 |
| groups |  | 16 |
| logics | 6 |  |
| markers | 4 | 4 |
| tasks |  | 3 |
| triggers | 7 | 7 |
| units | 53 | 53 |
| waypoints | 46 | 46 |

Dropped: `logic FirstAidSystem` x2, `logic BattleFieldClearance` x2, `logic AlternativeInjurySimulation` x2

Review:
- task task3: no destination in A2; pointed at marker 'site'
- group 3 wp2: waypoint was attached to a map building (house position 5); kept at its position, attachment dropped
- group 10 BAF_Soldier_SL_MTP: CUP_B_BAF_Soldier_SquadLeader_MTP: removeMagazine SmokeShellRed: none left in the CUP default loadout
- group 10 BAF_Soldier_SL_MTP: CUP_B_BAF_Soldier_SquadLeader_MTP: removeMagazine SmokeShellGreen: none left in the CUP default loadout
- group 10 BAF_Soldier_AT_MTP: CUP_B_BAF_Soldier_RiflemanAT_MTP: removeMagazine NLAW: none left in the CUP default loadout
- group 10 BAF_Soldier_AT_MTP: CUP_B_BAF_Soldier_RiflemanAT_MTP: CUP_MAAWS_HEAT_M overfills the vest
- no load screen image in the original; using the default loadscreen
- briefing.sqf: not copied (replaced by the loader briefing (scripts\briefing.sqf))
- init.sqf: not copied (replaced by the loader init.sqf)
