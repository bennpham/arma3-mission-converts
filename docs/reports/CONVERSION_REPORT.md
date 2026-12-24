# Versus A2 -> A3 conversion report (Chernarus)

Converted with `scripts\a2a3\convert.py`. Every unit, vehicle and prop classname in the
output was checked against the CfgVehicles dump (CUP or vanilla A3 addons only).

## Episodes

| Ep | Source | Output |
|---|---|---|
| 01 | co@05_ace_versus_coeptus.chernarus | co@05_ace_versus_01_coeptus.Chernarus |
| 02 | co@05_ace_versus_soter_avidus.chernarus | co@05_ace_versus_02_soter_avidus.Chernarus |
| 03 | co@05_ace_versus_augescimus.chernarus | co@05_ace_versus_03_augescimus.Chernarus |
| 04 | co@05_ace_versus_umbrae.chernarus | co@05_ace_versus_04_umbrae.Chernarus |
| 05 | co@05_ace_versus_aversus.chernarus | co@05_ace_versus_05_aversus.Chernarus |
| 06 | co@05_ace_versus_abyssus_invocat.chernarus | co@05_ace_versus_06_abyssus_invocat.Chernarus |
| 07 | co@05_ace_versus_merces_letifer.chernarus | co@05_ace_versus_07_merces_letifer.Chernarus |
| 08 | co@05_ace_versus_manus_dei.chernarus | co@05_ace_versus_08_manus_dei.Chernarus |
| 09 | co@05_ace_versus_ira_iovis.chernarus | co@05_ace_versus_09_ira_iovis.Chernarus |
| 10 | co@05_ace_versus_somni_aestatis.chernarus | co@05_ace_versus_10_somni_aestatis.Chernarus |
| 11 | co@05_ace_versus_neco_ergo_emereo.chernarus | co@05_ace_versus_11_neco_ergo_emereo.Chernarus |
| 12 | co@05_ace_versus_terminus_salvate.chernarus | co@05_ace_versus_12_terminus_salvate.Chernarus |
| 13 | co@05_ace_versus_axis_mundi.chernarus | co@05_ace_versus_13_axis_mundi.Chernarus |
| 14 | co@05_ace_versus_fultus.chernarus | co@05_ace_versus_14_fultus.Chernarus |
| 15 | co@05_ace_versus_erga_omnes.chernarus | co@05_ace_versus_15_erga_omnes.Chernarus |
| 16 | co@05_ace_versus_fistulae_panos.chernarus | co@05_ace_versus_16_fistulae_panos.Chernarus |
| 17 | co@05_ace_versus_leviathan_subridet.chernarus | co@05_ace_versus_17_leviathan_subridet.Chernarus |
| 18 | co@05_ace_versus_lucifer.chernarus | co@05_ace_versus_18_lucifer.Chernarus |
| 19 | co@05_ace_versus_caedes_et_ins.chernarus | co@05_ace_versus_19_caedes_et_ins.Chernarus |
| 20 | co@05_ace_versus_regnum_aeternum.chernarus | co@05_ace_versus_20_regnum_aeternum.Chernarus |
| 21 | co@05_ace_versus_ebulus.chernarus | co@05_ace_versus_21_ebulus.Chernarus |
| 22 | co@05_ace_versus_iconoclastae.chernarus | co@05_ace_versus_22_iconoclastae.Chernarus |
| 23 | co@05_ace_versus_de_immortalibus.chernarus | co@05_ace_versus_23_de_immortalibus.Chernarus |
| 24 | co@05_ace_versus_trivium.chernarus | co@05_ace_versus_24_trivium.Chernarus |
| 25 | co@05_ace_versus_frangentur.chernarus | co@05_ace_versus_25_frangentur.Chernarus |
| 26 | co@05_ace_versus_hic_sunt_dracones.chernarus | co@05_ace_versus_26_hic_sunt_dracones.Chernarus |
| 27 | co@05_ace_versus_sinister_et_dexter.chernarus | co@05_ace_versus_27_sinister_et_dexter.Chernarus |
| 28 | co@05_ace_versus_erratum_millesimum.chernarus | co@05_ace_versus_28_erratum_millesimum.Chernarus |
| 29 | co@05_ace_versus_sanabilis.chernarus | co@05_ace_versus_29_sanabilis.Chernarus |
| 30 | co@05_ace_versus_corona_martyris.chernarus | co@05_ace_versus_30_corona_martyris.Chernarus |

## Missing (find these later)


## Substitutions that are not like-for-like

- `ACE_A10_CBU87`: A-10 with CBU-87 cluster bombs; CUP A-10 keeps its default loadout
- `ACE_BAF_M119_D`: No BAF M119 in CUP; using US M119
- `ACE_BMD_1_CDF`: BMD-1 has no CUP model; using BMP-2
- `ACE_BMD_2_CDF`: BMD-2 has no CUP model; using BMP-2
- `ACE_BRDM2_SA9_Gue`: BRDM-2 SA-9 has no CUP model; using Hilux Igla
- `ACE_BTR70_CDF`: BTR-70 has no CUP model; using BTR-80
- `ACE_BTR70_GUE`: BTR-70 has no CUP model; using BTR-80 (ION)
- `ACE_BTR70_TK`: BTR-70 has no CUP model; using BTR-60
- `ACE_L39_RU`: No Russian L-39 in CUP; using the Takistani one
- `ACE_M1A1HA_TUSK_CSAMM`: using M1A1 SA TUSK
- `ACE_M1A1HC_TUSK_CSAMM`: using M1A1 SA TUSK
- `ACE_RU_Soldier_RPOM`: RPO flamethrower soldier; using RPG-18 soldier
- `ACE_SandBox`: ACE sandbag box; vanilla support box with 10 ACE sandbags (ACE only)
- `ACE_Tbox_Mortar_60mmHE`: 60 mm shell box; using a vehicle ammo box
- `ACE_Tbox_Mortar_60mmIL`: 60 mm shell box; using a vehicle ammo box
- `ACE_Tbox_Mortar_60mmWP`: 60 mm shell box; using a vehicle ammo box
- `ACE_Truck5t`: M939 5-ton has no CUP model; using MTVR
- `ACE_Truck5tMG`: M939 5-ton gun truck has no CUP model; using MTVR
- `ACE_Truck5tMGOpen`: M939 5-ton gun truck has no CUP model; using MTVR
- `ACE_Truck5tOpen`: M939 5-ton has no CUP model; using MTVR
- `ACE_Truck5tReammo`: M939 has no CUP model; using MTVR ammo
- `ACE_Truck5tRefuel`: M939 has no CUP model; using MTVR refuel
- `ACE_Truck5tRepair`: M939 has no CUP model; using MTVR repair
- `ACE_WeaponBox_Default`: ACE default box; using the vanilla NATO weapons box (its init sets the contents)
- `CDF_WarfareBMGNest_PK`: PK nest gunner; CUP has no static PK, using DShKM
- `Fort_Nest_M240`: M240 nest gunner; CUP has no static M240, using M2
- `Haris_Press_EP1`: using the vanilla journalist
- `Ins_WarfareBMGNest_PK`: PK nest gunner; CUP has no static PK, using DShKM
- `MAZ_543_SCUD_TK_EP1`: SCUD launcher has no CUP model; using BM-21 Grad
- `MtvrSalvage_DES_EP1`: MTVR salvage truck has no CUP model; using MTVR repair
- `Old_moto_TK_Civ_EP1`: Old motorcycle has no CUP model; using TT650
- `Pastor`: A2 German shepherd; vanilla Alsatian
- `Pickup_PK_INS`: PK pickup; using the CUP Datsun PK
- `RU_Housewife5`: Arma 3 has no female civilian; using a villager
- `Secretary3`: Arma 3 has no female civilian; using a functionary
- `USMC_WarfareBMGNest_M240`: M240 nest gunner; CUP has no static M240, using M2
- `ace_arty_120mm_ammo_dm11`: 120 mm shell crate; using a vehicle ammo box
- `ace_arty_120mm_ammo_dm35`: 120 mm shell crate; using a vehicle ammo box

## Dropped classes (all missions)

- `logic MartaManager` x30
- `logic ACE_Wounds_Logic` x30
- `logic BIS_SRRS_Logic` x4
- `logic UAVManager` x3
- `logic BattleFieldClearance` x2
- `logic AlternativeInjurySimulation` x2
- `logic FirstAidSystem` x2
- `RHSDecalsWallFlag90x135` x2
- `ACE_RopeBox` x1

## Class substitutions (all missions)

- `2S6M_Tunguska -> CUP_O_2S6M_RU` x2
- `A10_US_EP1 -> CUP_B_A10_DYN_USA` x3
- `AAV -> CUP_B_AAV_USMC` x2
- `ACE_A10_CBU87 -> CUP_B_A10_DYN_USA` x1
- `ACE_A10_Mk82 -> CUP_B_A10_DYN_USA` x2
- `ACE_AH1W_AGM_W -> CUP_B_AH1Z_Dynamic_USMC` x4
- `ACE_AH6J_DAGR_FLIR -> CUP_B_AH6J_USA` x1
- `ACE_BAF_M119_D -> CUP_B_M119_US` x1
- `ACE_BCS_HMMV_WOODLAND -> CUP_B_nM1025_Unarmed_USA_WDL` x1
- `ACE_BMD_1_CDF -> CUP_B_BMP2_CDF` x1
- `ACE_BMD_2_CDF -> CUP_B_BMP2_CDF` x2
- `ACE_BMP2D_RU -> CUP_O_BMP2_RU` x1
- `ACE_BRDM2_SA9_Gue -> CUP_I_Hilux_igla_NAPA` x1
- `ACE_BTR70_CDF -> CUP_B_BTR80_CDF` x4
- `ACE_BTR70_GUE -> CUP_I_BTR80_ION` x6
- `ACE_BTR70_TK -> CUP_O_BTR60_TK` x1
- `ACE_BandageBoxWest -> CUP_BOX_USMC_Support_F` x8
- `ACE_CSW_Box_2B14 -> CUP_O_2b14_82mm_RU` x1
- `ACE_GUE_Soldier_Engineer -> CUP_I_GUE_Engineer` x10
- `ACE_GUE_Soldier_RPG -> CUP_I_GUE_Soldier_AT` x7
- `ACE_HC130_N -> CUP_B_C130J_USMC` x2
- `ACE_HMMWV_GMV -> CUP_B_nM1025_M2_USA_WDL` x7
- `ACE_INS_Soldier_Engineer -> CUP_O_INS_Soldier_Engineer` x1
- `ACE_Ins_Soldier_RPG -> CUP_O_INS_Soldier_AT` x2
- `ACE_JerryCan_15 -> Land_CanisterFuel_F` x3
- `ACE_L39_RU -> CUP_O_L39_TK` x1
- `ACE_M113A3 -> CUP_B_M113A3_USA` x1
- `ACE_M18_Editor -> Claymore_F` x16
- `ACE_M1A1HA_TUSK_CSAMM -> CUP_B_M1A1SA_TUSK_Woodland_US_Army` x2
- `ACE_M1A1HC_TUSK_CSAMM -> CUP_B_M1A1SA_TUSK_Woodland_US_Army` x1
- `ACE_M224_1 -> CUP_B_M252_USMC` x1
- `ACE_M2A2_W -> CUP_B_M2Bradley_USA_W` x3
- `ACE_M2A3_W -> CUP_B_M2A3Bradley_USA_W` x1
- `ACE_M49_Editor -> trip flare trigger` x42
- `ACE_M6A1_W -> CUP_B_M6LineBacker_USA_W` x1
- `ACE_MagazineBox_GUE -> CUP_BOX_I_NAPA_Ammo_F` x1
- `ACE_MagazineBox_Launchers_RU -> CUP_BOX_RU_WpsLaunch_F` x1
- `ACE_Mi24_V_CDF -> CUP_B_Mi24_D_Dynamic_CDF` x1
- `ACE_Mi24_V_FAB250_CDF -> CUP_B_Mi24_D_Dynamic_CDF` x1
- `ACE_Mi24_V_UPK23_RU -> CUP_O_Mi24_V_Dynamic_RU` x1
- `ACE_MineE_Editor -> CUP_MineE` x26
- `ACE_OrdnanceBox_GUE -> CUP_BOX_I_NAPA_AmmoOrd_F` x1
- `ACE_OrdnanceBox_RU -> CUP_BOX_RU_AmmoOrd_F` x1
- `ACE_RU_Soldier_D -> CUP_O_RU_Explosive_Specialist` x1
- `ACE_RU_Soldier_RPOM -> CUP_O_RU_Soldier_LAT` x1
- `ACE_SandBox -> Box_NATO_Support_F` x1
- `ACE_SoldierE_HMG -> CUP_O_RU_Soldier_MG` x1
- `ACE_Stryker_ICV_M2 -> CUP_B_M1126_ICV_M2_Woodland` x4
- `ACE_Stryker_MGS -> CUP_B_M1128_MGS_Woodland` x4
- `ACE_Stryker_TOW_MG_Slat -> CUP_B_M1135_ATGMV_Woodland` x2
- `ACE_TK_INS_Soldier_AKMS_EP1 -> CUP_O_TK_INS_Soldier` x3
- `ACE_TK_INS_Soldier_AKM_EP1 -> CUP_O_TK_INS_Soldier` x1
- `ACE_Tbox_Mortar_60mmHE -> Box_NATO_AmmoVeh_F` x1
- `ACE_Tbox_Mortar_60mmIL -> Box_NATO_AmmoVeh_F` x1
- `ACE_Tbox_Mortar_60mmWP -> Box_NATO_AmmoVeh_F` x1
- `ACE_Truck5t -> CUP_B_MTVR_USA` x3
- `ACE_Truck5tMG -> CUP_B_MTVR_USA` x1
- `ACE_Truck5tMGOpen -> CUP_B_MTVR_USA` x1
- `ACE_Truck5tOpen -> CUP_B_MTVR_USA` x1
- `ACE_Truck5tReammo -> CUP_B_MTVR_Ammo_USA` x4
- `ACE_Truck5tRefuel -> CUP_B_MTVR_Refuel_USA` x1
- `ACE_Truck5tRepair -> CUP_B_MTVR_Repair_USA` x1
- `ACE_USMC_Soldier_TAR -> CUP_B_USMC_Soldier` x3
- `ACE_USMC_Soldier_Terp -> CUP_B_USMC_Soldier_Light` x6
- `ACE_UralRefuel_INS -> CUP_O_Ural_Refuel_CHDKZ` x3
- `ACE_UralRepair_INS -> CUP_O_Ural_Repair_CHDKZ` x4
- `ACE_Vulcan -> CUP_B_M163_Vulcan_USA` x13
- `ACE_WeaponBox_BIS_US -> CUP_BOX_US_Army_Wps_F` x1
- `ACE_WeaponBox_Default -> Box_NATO_Wps_F` x1
- `ACE_WeaponBox_GUE -> CUP_BOX_I_NAPA_Wps_F` x2
- `ACE_WeaponBox_INS -> CUP_BOX_ChDKZ_Wps_F` x7
- `ACE_WeaponBox_Launchers_USMC -> CUP_BOX_USMC_WpsLaunch_F` x3
- `ACE_WeaponBox_RU -> CUP_BOX_RU_Wps_F` x2
- `ACE_WeaponBox_USMC -> CUP_BOX_USMC_Wps_F` x2
- `AH6J_EP1 -> CUP_B_AH6J_USA` x1
- `ATV_CZ_EP1 -> B_Quadbike_01_F` x1
- `AW159_Lynx_BAF -> CUP_B_AW159_GB` x1
- `An2_1_TK_CIV_EP1 -> CUP_C_AN2_CIV` x1
- `An2_2_TK_CIV_EP1 -> CUP_C_AN2_AEROSCHROT_TK_CIV` x1
- `BAF_ATV_W -> B_Quadbike_01_F` x2
- `BAF_FV510_W -> CUP_B_FV510_GB_W` x3
- `BAF_Jackal2_L2A1_W -> CUP_B_Jackal2_L2A1_GB_W` x7
- `BAF_Offroad_W -> CUP_B_LR_Transport_GB_W` x5
- `BAF_Soldier_AAR_W -> CUP_B_BAF_Soldier_AsstAutoRifleman_DPM` x4
- `BAF_Soldier_AA_W -> CUP_B_BAF_Soldier_AA_DPM` x2
- `BAF_Soldier_AHAT_W -> CUP_B_BAF_Soldier_AsstAT_DPM` x1
- `BAF_Soldier_AMG_W -> CUP_B_BAF_Soldier_AsstAutoRifleman_DPM` x1
- `BAF_Soldier_AR_W -> CUP_B_BAF_Soldier_AutoRifleman_DPM` x11
- `BAF_Soldier_AT_W -> CUP_B_BAF_Soldier_RiflemanAT_DPM` x2
- `BAF_Soldier_EN_MTP -> CUP_B_BAF_Soldier_Engineer_MTP` x2
- `BAF_Soldier_EN_W -> CUP_B_BAF_Soldier_Engineer_DPM` x2
- `BAF_Soldier_FAC_W -> CUP_B_BAF_Soldier_TeamLeader_DPM` x1
- `BAF_Soldier_GL_W -> CUP_B_BAF_Soldier_Grenadier_DPM` x15
- `BAF_Soldier_HAT_W -> CUP_B_BAF_Soldier_AT_DPM` x1
- `BAF_Soldier_L_MTP -> CUP_B_BAF_Soldier_RiflemanLite_MTP` x1
- `BAF_Soldier_L_W -> CUP_B_BAF_Soldier_RiflemanLite_DPM` x4
- `BAF_Soldier_MTP -> CUP_B_BAF_Soldier_Rifleman_MTP` x1
- `BAF_Soldier_Marksman_W -> CUP_B_BAF_Soldier_Marksman_DPM` x6
- `BAF_Soldier_Medic_W -> CUP_B_BAF_Soldier_Medic_DPM` x8
- `BAF_Soldier_N_W -> CUP_B_BAF_Soldier_Rifleman_DPM` x1
- `BAF_Soldier_Officer_MTP -> CUP_B_BAF_Soldier_Officer_MTP` x1
- `BAF_Soldier_SL_W -> CUP_B_BAF_Soldier_SquadLeader_DPM` x5
- `BAF_Soldier_TL_W -> CUP_B_BAF_Soldier_TeamLeader_DPM` x17
- `BAF_Soldier_W -> CUP_B_BAF_Soldier_Rifleman_DPM` x2
- `BAF_creWman_W -> CUP_B_BAF_Soldier_Crew_DPM` x10
- `BMP2_CDF -> CUP_B_BMP2_CDF` x3
- `BMP2_GUE -> CUP_I_BMP2_NAPA` x1
- `BMP2_Gue -> CUP_I_BMP2_NAPA` x3
- `BMP2_HQ_CDF -> CUP_B_BMP_HQ_CDF` x1
- `BMP2_HQ_INS -> CUP_O_BMP_HQ_CHDKZ` x1
- `BRDM2_ATGM_CDF -> CUP_B_BRDM2_ATGM_CDF` x2
- `BRDM2_ATGM_TK_EP1 -> CUP_O_BRDM2_ATGM_TKA` x1
- `BRDM2_Gue -> CUP_I_BRDM2_NAPA` x3
- `BRDM2_HQ_Gue -> CUP_I_BRDM2_HQ_NAPA` x3
- `BTR40_MG_TK_INS_EP1 -> CUP_O_BTR40_MG_TKM` x2
- `CDF_Commander -> CUP_B_CDF_Commander_FST` x3
- `CDF_Soldier -> CUP_B_CDF_Soldier_FST` x37
- `CDF_Soldier_AR -> CUP_B_CDF_Soldier_AR_FST` x6
- `CDF_Soldier_Crew -> CUP_B_CDF_Crew_FST` x3
- `CDF_Soldier_Engineer -> CUP_B_CDF_Engineer_FST` x1
- `CDF_Soldier_GL -> CUP_B_CDF_Soldier_GL_FST` x19
- `CDF_Soldier_Light -> CUP_B_CDF_Soldier_Light_FST` x1
- `CDF_Soldier_MG -> CUP_B_CDF_Soldier_MG_FST` x21
- `CDF_Soldier_Marksman -> CUP_B_CDF_Soldier_Marksman_FST` x5
- `CDF_Soldier_Medic -> CUP_B_CDF_Medic_FST` x8
- `CDF_Soldier_Militia -> CUP_B_CDF_Militia_FST` x117
- `CDF_Soldier_Officer -> CUP_B_CDF_Officer_FST` x9
- `CDF_Soldier_Pilot -> CUP_B_CDF_Pilot_FST` x8
- `CDF_Soldier_RPG -> CUP_B_CDF_Soldier_LAT_FST` x31
- `CDF_Soldier_Strela -> CUP_B_CDF_Soldier_AA_FST` x2
- `CDF_Soldier_TL -> CUP_B_CDF_Soldier_TL_FST` x15
- `CDF_WarfareBMGNest_PK -> Fort_Nest` x2
- `CDF_WarfareBMGNest_PK -> Fort_Nest + CUP_B_DSHKM_CDF` x2
- `CIV_Contractor1_BAF -> CUP_I_PMC_Contractor1` x3
- `CIV_Contractor2_BAF -> CUP_I_PMC_Contractor2` x3
- `CZ_Soldier_SL_DES_EP1 -> CUP_B_CZ_Soldier_SL_DES` x5
- `CampEast -> CampEast_EP1` x26
- `Citizen1 -> CUP_C_C_Citizen_01` x4
- `Citizen2 -> CUP_C_C_Citizen_02` x1
- `D30_Ins -> CUP_O_D30_ChDKZ` x2
- `DSHKM_CDF -> CUP_B_DSHKM_CDF` x4
- `DSHKM_Gue -> CUP_I_DSHKM_NAPA` x11
- `F35B -> CUP_B_F35B_USMC` x5
- `FR_AR -> CUP_B_FR_Soldier_AR` x10
- `FR_Assault_GL -> CUP_B_FR_Soldier_Assault_GL` x4
- `FR_Assault_R -> CUP_B_FR_Soldier_Assault` x11
- `FR_Commander -> CUP_B_FR_Commander` x1
- `FR_Corpsman -> CUP_B_FR_Medic` x10
- `FR_GL -> CUP_B_FR_Soldier_GL` x4
- `FR_Marksman -> CUP_B_FR_Soldier_Marksman` x5
- `FR_R -> CUP_B_FR_Soldier_Operator` x5
- `FR_Sapper -> CUP_B_FR_Soldier_Exp` x1
- `FR_TL -> CUP_B_FR_Soldier_TL` x10
- `Fishing_Boat -> CUP_C_Fishing_Boat_Chernarus` x3
- `Fort_Nest_M240 -> Fort_Nest` x5
- `Functionary1 -> CUP_C_C_Functionary_01` x1
- `Functionary2 -> CUP_C_C_Functionary_02` x1
- `GAZ_Vodnik -> CUP_O_GAZ_Vodnik_PK_RU` x2
- `GAZ_Vodnik_HMG -> CUP_O_GAZ_Vodnik_KPVT_RU` x1
- `GRAD_INS -> CUP_O_BM21_CHDKZ` x1
- `GUE_Commander -> CUP_I_GUE_Commander` x9
- `GUE_Soldier_1 -> CUP_I_GUE_Soldier_AKM` x23
- `GUE_Soldier_2 -> CUP_I_GUE_Soldier_AKS74` x26
- `GUE_Soldier_3 -> CUP_I_GUE_Soldier_AKSU` x21
- `GUE_Soldier_AR -> CUP_I_GUE_Soldier_AR` x24
- `GUE_Soldier_AT -> CUP_I_GUE_Soldier_AT` x27
- `GUE_Soldier_CO -> CUP_I_GUE_Officer` x38
- `GUE_Soldier_Crew -> CUP_I_GUE_Crew` x6
- `GUE_Soldier_GL -> CUP_I_GUE_Soldier_GL` x30
- `GUE_Soldier_MG -> CUP_I_GUE_Soldier_MG` x28
- `GUE_Soldier_Medic -> CUP_I_GUE_Medic` x26
- `GUE_Soldier_Pilot -> CUP_I_GUE_Pilot` x26
- `GUE_Soldier_Sab -> CUP_I_GUE_Saboteur` x12
- `GUE_Soldier_Scout -> CUP_I_GUE_Soldier_Scout` x6
- `GUE_Soldier_Sniper -> CUP_I_GUE_Sniper` x9
- `GUE_Villager3 -> CUP_I_GUE_Villager` x1
- `GUE_Villager4 -> CUP_I_GUE_Villager` x1
- `GUE_Woodlander1 -> CUP_I_GUE_Woodman` x3
- `GUE_Woodlander2 -> CUP_I_GUE_Gamekeeper` x3
- `GUE_Woodlander3 -> CUP_I_GUE_Forester` x4
- `GUE_Worker2 -> CUP_I_GUE_Local` x3
- `HMMWV -> CUP_B_nM1025_Unarmed_USMC_WDL` x5
- `HMMWV_Ambulance -> CUP_B_nM997_USMC_WDL` x2
- `HMMWV_Armored -> CUP_B_nM1025_M240_USMC_WDL` x2
- `HMMWV_Avenger -> CUP_B_nM1097_AVENGER_USMC_WDL` x1
- `HMMWV_M2 -> CUP_B_nM1025_M2_USMC_WDL` x9
- `HMMWV_Mk19 -> CUP_B_nM1025_Mk19_USMC_WDL` x1
- `HMMWV_TOW -> CUP_B_nM1036_TOW_USMC_WDL` x2
- `Haris_Press_EP1 -> C_journalist_F` x1
- `INS_Soldier_1 -> CUP_O_INS_Soldier` x3
- `INS_Soldier_2 -> CUP_O_INS_Soldier_AK74` x7
- `INS_Soldier_AA -> CUP_O_INS_Soldier_AA` x1
- `INS_Soldier_AR -> CUP_O_INS_Soldier_AR` x7
- `INS_Soldier_AT -> CUP_O_INS_Soldier_AT` x5
- `INS_Soldier_GL -> CUP_O_INS_Soldier_GL` x3
- `INS_Soldier_MG -> CUP_O_INS_Soldier_MG` x2
- `Ins_Bardak -> CUP_O_INS_Story_Bardak` x1
- `Ins_Commander -> CUP_O_INS_Commander` x9
- `Ins_Lopotev -> CUP_O_INS_Story_Lopotev` x1
- `Ins_Soldier_1 -> CUP_O_INS_Soldier` x84
- `Ins_Soldier_2 -> CUP_O_INS_Soldier_AK74` x1
- `Ins_Soldier_AA -> CUP_O_INS_Soldier_AA` x4
- `Ins_Soldier_AR -> CUP_O_INS_Soldier_AR` x2
- `Ins_Soldier_AT -> CUP_O_INS_Soldier_AT` x2
- `Ins_Soldier_CO -> CUP_O_INS_Officer` x16
- `Ins_Soldier_Crew -> CUP_O_INS_Crew` x3
- `Ins_Soldier_GL -> CUP_O_INS_Soldier_GL` x1
- `Ins_Soldier_MG -> CUP_O_INS_Soldier_MG` x4
- `Ins_Soldier_Medic -> CUP_O_INS_Medic` x4
- `Ins_Soldier_Sapper -> CUP_O_INS_Soldier_Exp` x1
- `Ins_Soldier_Sniper -> CUP_O_INS_Sniper` x4
- `Ins_Villager3 -> CUP_O_INS_Villager3` x3
- `Ins_Villager4 -> CUP_O_INS_Villager4` x3
- `Ins_WarfareBMGNest_PK -> Fort_Nest` x1
- `Ins_Woodlander1 -> CUP_O_INS_Woodlander1` x3
- `Ins_Woodlander2 -> CUP_O_INS_Woodlander2` x3
- `Ins_Woodlander3 -> CUP_O_INS_Woodlander3` x3
- `Ins_Worker2 -> CUP_O_INS_Worker2` x3
- `KORD -> CUP_O_KORD_RU` x1
- `KORD_high -> CUP_O_KORD_high_RU` x1
- `Ka52 -> CUP_O_Ka52_RU` x1
- `Kamaz -> CUP_O_Kamaz_RU` x1
- `KamazReammo -> CUP_O_Kamaz_Reammo_RU` x1
- `LAV25 -> CUP_B_LAV25_USMC` x7
- `Lada1 -> CUP_C_Lada_White_CIV` x1
- `Lada2 -> CUP_C_Lada_Red_CIV` x1
- `LadaLM -> CUP_LADA_LM_CIV` x3
- `LandRover_CZ_EP1 -> CUP_B_LR_Transport_CZ_W` x1
- `LandRover_MG_TK_INS_EP1 -> CUP_O_LR_MG_TKM` x1
- `LandRover_SPG9_TK_INS_EP1 -> CUP_O_LR_SPG9_TKM` x1
- `LandRover_Special_CZ_EP1 -> CUP_B_LR_Special_CZ_W` x1
- `Land_IED_v1_PMC -> CUP_IED_V1` x3
- `M1030_US_DES_EP1 -> CUP_B_M1030_USMC` x2
- `M1A1 -> CUP_B_M1A1FEP_Woodland_USMC` x1
- `M1A2_TUSK_MG -> CUP_B_M1A2SEP_TUSK_Woodland_US_Army` x5
- `M2HD_mini_TriPod -> CUP_B_M2StaticMG_MiniTripod_USMC` x4
- `M2StaticMG -> CUP_B_M2StaticMG_USMC` x9
- `M2StaticMG_US_EP1 -> CUP_B_M2StaticMG_US` x2
- `MAP_BoatSmall_1 -> Land_RowBoat_V1_F` x1
- `MAP_sign_danger_mines -> CUP_SignM_Mines` x3
- `MAZ_543_SCUD_TK_EP1 -> CUP_O_BM21_TKA` x1
- `MH6J_EP1 -> CUP_B_MH6J_USA` x8
- `MK19_TriPod -> CUP_B_MK19_TriPod_USMC` x2
- `MLRS -> B_MBT_01_mlrs_F` x3
- `MQ9PredatorB -> CUP_B_USMC_DYN_MQ9` x4
- `MTVR -> CUP_B_MTVR_USMC` x3
- `MV22 -> CUP_B_MV22_USMC` x1
- `MVD_Soldier -> CUP_O_MVD_Soldier` x1
- `MVD_Soldier_TL -> CUP_O_MVD_Soldier_TL` x1
- `Mi17_CDF -> CUP_B_Mi17_CDF` x10
- `Mi17_Ins -> CUP_O_Mi8_CHDKZ` x1
- `MtvrRefuel -> CUP_B_MTVR_Refuel_USMC` x5
- `MtvrRepair -> CUP_B_MTVR_Repair_USMC` x3
- `MtvrSalvage_DES_EP1 -> CUP_B_MTVR_Repair_USA` x1
- `Offroad_DSHKM_Gue -> CUP_I_Hilux_DSHKM_NAPA` x3
- `Offroad_DSHKM_INS -> CUP_O_Hilux_DSHKM_CHDKZ` x2
- `Offroad_SPG9_Gue -> CUP_I_Hilux_SPG9_NAPA` x2
- `Old_moto_TK_Civ_EP1 -> CUP_C_TT650_TK_CIV` x3
- `Pastor -> Alsatian_Random_F` x1
- `Pickup_PK_GUE -> CUP_I_Datsun_PK` x3
- `Pickup_PK_INS -> CUP_O_Datsun_PK` x1
- `Policeman -> CUP_C_C_Policeman_01` x18
- `Priest -> CUP_C_C_Priest_01` x31
- `Profiteer1 -> CUP_C_C_Profiteer_01` x2
- `Profiteer2 -> CUP_C_C_Profiteer_02` x2
- `Profiteer3 -> CUP_C_C_Profiteer_03` x2
- `Profiteer4 -> CUP_C_C_Profiteer_04` x2
- `RHIB -> CUP_B_RHIB_USMC` x12
- `RUS_Commander -> CUP_O_RU_Officer_VDV` x1
- `RUS_Soldier_GL -> CUP_O_RU_Soldier_GL_VDV` x1
- `RU_Citizen3 -> CUP_C_R_Citizen_03` x1
- `RU_Housewife5 -> CUP_C_R_Villager_01` x1
- `RU_Priest -> CUP_C_R_Priest_01` x75
- `RU_Soldier -> CUP_O_RU_Soldier` x13
- `RU_Soldier2 -> CUP_O_RU_Soldier` x2
- `RU_Soldier_AR -> CUP_O_RU_Soldier_AR` x5
- `RU_Soldier_AT -> CUP_O_RU_Soldier_AT` x10
- `RU_Soldier_GL -> CUP_O_RU_Soldier_GL` x8
- `RU_Soldier_HAT -> CUP_O_RU_Soldier_HAT` x2
- `RU_Soldier_LAT -> CUP_O_RU_Soldier_LAT` x4
- `RU_Soldier_MG -> CUP_O_RU_Soldier_MG` x4
- `RU_Soldier_Officer -> CUP_O_RU_Officer` x1
- `RU_Soldier_SL -> CUP_O_RU_Soldier_SL` x4
- `RU_Soldier_TL -> CUP_O_RU_Soldier_TL` x4
- `RU_Villager2 -> CUP_C_R_Villager_02` x1
- `RU_Woodlander4 -> CUP_C_R_Woodlander_04` x1
- `S1203_TK_CIV_EP1 -> CUP_C_S1203_CIV` x1
- `SPG9_Gue -> CUP_I_SPG9_NAPA` x2
- `SUV_PMC -> CUP_I_SUV_ION` x1
- `SUV_PMC_BAF -> CUP_I_SUV_ION` x1
- `SchoolTeacher -> CUP_C_C_Schoolteacher_01` x1
- `SearchLight -> CUP_B_SearchLight_static_USMC` x1
- `Secretary3 -> CUP_C_C_Functionary_jacket_02` x1
- `Skoda -> CUP_C_Skoda_White_CIV` x1
- `SkodaBlue -> CUP_C_Skoda_Blue_CIV` x1
- `SkodaGreen -> CUP_C_Skoda_Green_CIV` x2
- `Smallboat_1 -> C_Rubberboat` x1
- `Soldier_AA_PMC -> CUP_I_PMC_Soldier_AA` x3
- `Soldier_AT_PMC -> CUP_I_PMC_Soldier_AT` x2
- `Soldier_Bodyguard_AA12_PMC -> CUP_I_PMC_Bodyguard_AA12` x6
- `Soldier_Bodyguard_M4_PMC -> CUP_I_PMC_Bodyguard_M4` x2
- `Soldier_Crew_PMC -> CUP_I_PMC_Crew` x2
- `Soldier_Engineer_PMC -> CUP_I_PMC_Engineer` x2
- `Soldier_MG_PKM_PMC -> CUP_I_PMC_Soldier_MG_PKM` x2
- `Soldier_MG_PMC -> CUP_I_PMC_Soldier_MG` x1
- `Soldier_Medic_PMC -> CUP_I_PMC_Medic` x6
- `Soldier_PMC -> CUP_I_PMC_Soldier` x2
- `Soldier_Pilot_PMC -> CUP_I_PMC_Pilot` x19
- `Soldier_Sniper_KSVK_PMC -> CUP_I_PMC_Sniper_KSVK` x2
- `Soldier_Sniper_PMC -> CUP_I_PMC_Sniper` x4
- `Soldier_TL_PMC -> CUP_I_PMC_Soldier_TL` x15
- `Stinger_Pod_US_EP1 -> CUP_B_CUP_Stinger_AA_pod_US` x3
- `Su25_CDF -> CUP_B_Su25_Dyn_CDF` x1
- `Su34 -> CUP_O_SU34_RU` x4
- `T34 -> CUP_I_T34_NAPA` x1
- `T72_CDF -> CUP_B_T72_CDF` x1
- `T72_Gue -> CUP_I_T72_NAPA` x4
- `T90 -> CUP_O_T90_RU` x1
- `TK_GUE_Soldier_2_EP1 -> CUP_I_TK_GUE_Soldier_AK_47S` x1
- `TK_GUE_Soldier_3_EP1 -> CUP_I_TK_GUE_Soldier` x2
- `TK_GUE_Soldier_AAT_EP1 -> CUP_I_TK_GUE_Soldier_AAT` x1
- `TK_GUE_Soldier_AT_EP1 -> CUP_I_TK_GUE_Soldier_AT` x1
- `TK_GUE_Soldier_HAT_EP1 -> CUP_I_TK_GUE_Soldier_HAT` x1
- `TK_INS_Soldier_3_EP1 -> CUP_O_TK_INS_Soldier` x1
- `TK_INS_Soldier_4_EP1 -> CUP_O_TK_INS_Soldier_FNFAL` x1
- `TK_INS_Soldier_AAT_EP1 -> CUP_O_TK_INS_Soldier_AAT` x2
- `TK_INS_Soldier_MG_EP1 -> CUP_O_TK_INS_Soldier_MG` x1
- `TK_INS_Soldier_TL_EP1 -> CUP_O_TK_INS_Soldier_TL` x1
- `TK_INS_Warlord_EP1 -> CUP_O_TK_INS_Commander` x1
- `TOW_TriPod -> CUP_B_TOW_TriPod_USMC` x6
- `TT650_Civ -> CUP_C_TT650_CIV` x3
- `TT650_Gue -> CUP_I_TT650_NAPA` x1
- `TT650_TK_CIV_EP1 -> CUP_C_TT650_TK_CIV` x2
- `TT650_TK_EP1 -> CUP_O_TT650_TKA` x2
- `Tractor -> CUP_C_Tractor_CIV` x1
- `UAZ_AGS30_CDF -> CUP_B_UAZ_AGS30_CDF` x1
- `UAZ_AGS30_TK_EP1 -> CUP_O_UAZ_AGS30_TKA` x1
- `UAZ_CDF -> CUP_B_UAZ_Unarmed_CDF` x1
- `UAZ_INS -> CUP_O_UAZ_Unarmed_CHDKZ` x2
- `UAZ_MG_CDF -> CUP_B_UAZ_MG_CDF` x4
- `UAZ_MG_INS -> CUP_O_UAZ_MG_CHDKZ` x1
- `UAZ_RU -> CUP_O_UAZ_Unarmed_RU` x3
- `UH1H_TK_GUE_EP1 -> CUP_I_UH1H_TK_GUE` x16
- `UH1Y -> CUP_B_UH1Y_Gunship_Dynamic_USMC` x3
- `UH60M_EP1 -> CUP_B_UH60M_US` x2
- `USMC_Soldier -> CUP_B_USMC_Soldier` x127
- `USMC_Soldier2 -> CUP_B_USMC_Soldier` x11
- `USMC_SoldierM_Marksman -> CUP_B_USMC_Soldier_Marksman` x1
- `USMC_SoldierS_Engineer -> CUP_B_USMC_Engineer` x8
- `USMC_SoldierS_Spotter -> CUP_B_USMC_Spotter` x1
- `USMC_Soldier_AA -> CUP_B_USMC_Soldier_AA` x8
- `USMC_Soldier_AR -> CUP_B_USMC_Soldier_AR` x68
- `USMC_Soldier_AT -> CUP_B_USMC_Soldier_AT` x30
- `USMC_Soldier_Crew -> CUP_B_USMC_Crew` x30
- `USMC_Soldier_GL -> CUP_B_USMC_Soldier_GL` x11
- `USMC_Soldier_HAT -> CUP_B_USMC_Soldier_HAT` x2
- `USMC_Soldier_LAT -> CUP_B_USMC_Soldier_LAT` x51
- `USMC_Soldier_MG -> CUP_B_USMC_Soldier_MG` x5
- `USMC_Soldier_Medic -> CUP_B_USMC_Medic` x12
- `USMC_Soldier_Officer -> CUP_B_USMC_Officer` x15
- `USMC_Soldier_Pilot -> CUP_B_USMC_Pilot` x28
- `USMC_Soldier_SL -> CUP_B_USMC_Soldier_SL` x19
- `USMC_Soldier_TL -> CUP_B_USMC_Soldier_TL` x74
- `USMC_WarfareBMGNest_M240 -> Fort_Nest` x1
- `US_Soldier_AAR_EP1 -> CUP_B_US_Soldier_AAR_UCP` x1
- `US_Soldier_AR_EP1 -> CUP_B_US_Soldier_AR_UCP` x2
- `US_Soldier_AT_EP1 -> CUP_B_US_Soldier_AT_UCP` x1
- `US_Soldier_EP1 -> CUP_B_US_Soldier_UCP` x7
- `US_Soldier_GL_EP1 -> CUP_B_US_Soldier_GL_UCP` x2
- `US_Soldier_Officer_EP1 -> CUP_B_US_Officer_UCP` x1
- `US_Soldier_SL_EP1 -> CUP_B_US_Soldier_SL_UCP` x1
- `US_Soldier_TL_EP1 -> CUP_B_US_Soldier_TL_UCP` x3
- `UralCivil2 -> CUP_C_Ural_Civ_02` x1
- `UralOpen_INS -> CUP_O_Ural_Open_CHDKZ` x1
- `UralReammo_INS -> CUP_O_Ural_Reammo_CHDKZ` x1
- `UralRefuel_CDF -> CUP_B_Ural_Refuel_CDF` x2
- `UralRefuel_INS -> CUP_O_Ural_Refuel_CHDKZ` x1
- `UralRepair_CDF -> CUP_B_Ural_Repair_CDF` x2
- `UralRepair_INS -> CUP_O_Ural_Repair_CHDKZ` x2
- `Ural_CDF -> CUP_B_Ural_CDF` x5
- `Ural_INS -> CUP_O_Ural_CHDKZ` x1
- `Ural_ZU23_Gue -> CUP_I_Ural_ZU23_NAPA` x1
- `V3S_Gue -> CUP_V3S_Open_NAPA` x4
- `VWGolf -> CUP_C_Golf4_red_Civ` x2
- `Volha_2_TK_CIV_EP1 -> CUP_C_Volha_Gray_TKCIV` x1
- `Worker4 -> CUP_C_C_Worker_04` x1
- `ZSU_INS -> CUP_O_ZSU23_ChDKZ` x1
- `ZU23_CDF -> CUP_B_ZU23_CDF` x1
- `Zodiac -> CUP_B_Zodiac_USMC` x6
- `ace_arty_120mm_ammo_dm11 -> Box_NATO_AmmoVeh_F` x1
- `ace_arty_120mm_ammo_dm35 -> Box_NATO_AmmoVeh_F` x1
- `ace_arty_m119 -> CUP_B_M119_USMC` x7
- `car_hatchback -> C_Hatchback_01_F` x1
- `datsun1_civil_1_open -> CUP_C_Datsun_Plain` x1
- `datsun1_civil_2_covered -> CUP_C_Datsun_Covered` x1
- `detected-by trigger -> FHQ_fnc_detectedBy` x21
- `dum_rasovna -> Land_Dum_rasovna` x1
- `hilux1_civil_1_open -> CUP_O_Hilux_unarmed_CR_CIV` x4
- `hilux1_civil_3_open -> CUP_O_Hilux_unarmed_CR_CIV_White` x1
- `marker AntiAir -> b_antiair` x5
- `marker FOB -> b_installation` x5
- `marker Faction_BritishArmedForces_BAF -> flag_UK` x5
- `marker Faction_CDF -> mil_flag` x9
- `marker Faction_GUE -> mil_flag` x3
- `marker Faction_INS -> mil_flag` x28
- `marker Faction_NATO_EP1 -> flag_NATO` x29
- `marker Faction_RU -> flag_Russia` x7
- `marker Faction_TKM_EP1 -> mil_flag` x9
- `marker Faction_US -> flag_USA` x10
- `marker Faction_USA_EP1 -> flag_USA` x7
- `marker HQ -> b_hq` x1
- `marker waypoint -> mil_circle` x1
- `objective flag -> FHQ task state` x87
- `smallboat_2 -> C_Rubberboat` x1
- `unread objective flag removed` x1

## Ep 01 - co@05_ace_versus_coeptus.chernarus

| | A2 | A3 |
|---|---|---|
| diary records |  | 3 |
| empty objects | 23 | 23 |
| groups |  | 19 |
| logics | 2 |  |
| markers | 9 | 9 |
| tasks |  | 4 |
| triggers | 9 | 9 |
| units | 56 | 56 |
| waypoints | 73 | 73 |

Dropped: `logic MartaManager` x1, `logic ACE_Wounds_Logic` x1

Review:
- group 18 USMC_Soldier_Officer: CUP_B_USMC_Officer: HandGrenade overfills the vest
- group 18 USMC_Soldier_Officer: CUP_B_USMC_Officer: SmokeShell overfills the vest
- object gunship1: A2 FLY aircraft: crewed in Eden by its moveInDriver pilot, placed 40 m up so it starts flying
- trigger 5: A2 'GUER' WEST D trigger -> FHQ detection (WEST present, FHQ_fnc_detectedBy on FHQ_playableUnits)
- group 1 wp2: set to AWARE: the group starts SAFE and would walk from here
- group 2 wp2: set to AWARE: the group starts SAFE and would walk from here
- group 3 wp2: set to AWARE: the group starts SAFE and would walk from here
- group 5 wp2: set to AWARE: the group starts SAFE and would walk from here
- FHQ tasks: flag independent_near left as is: it is also set without a task, or to another value
- FHQ tasks: flag VictoryCondition1 -> state of task1: 0 condition(s) now FHQ_fnc_ttAreTasksSuccessful, its assignments and publicVariable removed
- FHQ tasks: flag VictoryCondition2 -> state of task2: 2 condition(s) now FHQ_fnc_ttAreTasksSuccessful, its assignments and publicVariable removed
- FHQ tasks: flag VictoryCondition3 -> state of task3: 2 condition(s) now FHQ_fnc_ttAreTasksSuccessful, its assignments and publicVariable removed
- FHQ tasks: flag VictoryCondition4 -> state of task4: 1 condition(s) now FHQ_fnc_ttAreTasksSuccessful, its assignments and publicVariable removed

## Ep 02 - co@05_ace_versus_soter_avidus.chernarus

| | A2 | A3 |
|---|---|---|
| crewed vehicles | 10 | 10 |
| diary records |  | 3 |
| empty objects | 5 | 5 |
| groups |  | 11 |
| logics | 2 |  |
| markers | 21 | 21 |
| tasks |  | 3 |
| triggers | 8 | 8 |
| units | 35 | 35 |
| waypoints | 39 | 39 |

Dropped: `logic MartaManager` x1, `logic ACE_Wounds_Logic` x1

Review:
- object gunship1: A2 FLY aircraft: crewed in Eden by its moveInDriver pilot, placed 40 m up so it starts flying
- group 8 wp2: set to AWARE: the group starts SAFE and would walk from here
- object ACE_WeaponBox_RU: magazine ACE_KORD_CSWDM has no Arma 3 equivalent; dropped
- FHQ tasks: condition 'VictoryCondition1 = 1;' sets VictoryCondition1 instead of comparing it (A2 typo); read as VictoryCondition1 == 1
- FHQ tasks: flag VictoryCondition1 -> state of task1: 3 condition(s) now FHQ_fnc_ttAreTasksSuccessful, its assignments and publicVariable removed
- FHQ tasks: flag VictoryCondition2 -> state of task2: 2 condition(s) now FHQ_fnc_ttAreTasksSuccessful, its assignments and publicVariable removed
- FHQ tasks: flag VictoryCondition3 -> state of task3: 1 condition(s) now FHQ_fnc_ttAreTasksSuccessful, its assignments and publicVariable removed

## Ep 03 - co@05_ace_versus_augescimus.chernarus

| | A2 | A3 |
|---|---|---|
| crewed vehicles | 7 | 7 |
| diary records |  | 3 |
| empty objects | 15 | 15 |
| groups |  | 38 |
| logics | 2 |  |
| markers | 12 | 12 |
| tasks |  | 3 |
| triggers | 11 | 11 |
| units | 80 | 80 |
| waypoints | 69 | 69 |

Dropped: `logic MartaManager` x1, `logic ACE_Wounds_Logic` x1

Review:
- group 11 wp1: waypoint was attached to a map building (house position 0); kept at its position, attachment dropped
- group 17 wp1: waypoint was attached to a map building (house position 24); kept at its position, attachment dropped
- group 18 wp1: waypoint was attached to a map building (house position 23); kept at its position, attachment dropped
- group 19 wp1: waypoint was attached to a map building (house position 22); kept at its position, attachment dropped
- object gunship1: A2 FLY aircraft: crewed in Eden by its moveInDriver pilot, placed 40 m up so it starts flying
- object chopper1: A2 FLY aircraft: crewed in Eden by its moveInDriver pilot, placed 30 m up so it starts flying
- object chopper2: A2 FLY aircraft: crewed in Eden by its moveInDriver pilot, placed 30 m up so it starts flying
- trigger 7: A2 'GUER' WEST D trigger -> FHQ detection (WEST present, FHQ_fnc_detectedBy on FHQ_playableUnits)
- group 3 aa1: magazine Stinger: no magazine found for CUP_launch_FIM92Stinger  ; dropped
- group 4 aa2: magazine Stinger: no magazine found for CUP_launch_FIM92Stinger  ; dropped
- group 5 aa3: magazine Stinger: no magazine found for CUP_launch_FIM92Stinger  ; dropped
- object ACE_WeaponBox_RU: magazine ACE_TOW_CSWDM has no Arma 3 equivalent; dropped
- FHQ tasks: flag VictoryCondition1 -> state of task1: 7 condition(s) now FHQ_fnc_ttAreTasksSuccessful, its assignments and publicVariable removed
- FHQ tasks: flag VictoryCondition2 -> state of task2: 2 condition(s) now FHQ_fnc_ttAreTasksSuccessful, its assignments and publicVariable removed
- FHQ tasks: flag VictoryCondition3 -> state of task3: 1 condition(s) now FHQ_fnc_ttAreTasksSuccessful, its assignments and publicVariable removed

## Ep 04 - co@05_ace_versus_umbrae.chernarus

| | A2 | A3 |
|---|---|---|
| crewed vehicles | 4 | 4 |
| diary records |  | 3 |
| empty objects | 19 | 19 |
| groups |  | 44 |
| logics | 3 | 1 |
| markers | 10 | 10 |
| tasks |  | 4 |
| triggers | 13 | 13 |
| units | 85 | 85 |
| waypoints | 74 | 74 |

Dropped: `logic MartaManager` x1, `logic ACE_Wounds_Logic` x1

Review:
- group 7 wp1: waypoint was attached to a map building (house position 3); kept at its position, attachment dropped
- group 8 wp1: waypoint was attached to a map building (house position 6); kept at its position, attachment dropped
- group 9 wp1: waypoint was attached to a map building (house position 4); kept at its position, attachment dropped
- group 10 wp1: waypoint was attached to a map building (house position 1); kept at its position, attachment dropped
- group 29 wp1: waypoint was attached to a map building (house position 5); kept at its position, attachment dropped
- group 30 wp1: waypoint was attached to a map building (house position 9); kept at its position, attachment dropped
- group 31 wp1: waypoint was attached to a map building (house position 7); kept at its position, attachment dropped
- group 38 wp1: waypoint was attached to a map building; kept at its position, attachment dropped
- group 11 wp2: set to AWARE: the group starts SAFE and would walk from here
- group 12 wp2: set to AWARE: the group starts SAFE and would walk from here
- group 36 wp2: set to AWARE: the group starts SAFE and would walk from here
- trigger 7: check A2-specific code: 'setFriend' in: Resistance setFriend [West, 0]
- trigger 8: check A2-specific code: 'setFriend' in: Resistance setFriend [West, 1]
- trigger 12: check A2-specific code: 'setFriend' in: Resistance setFriend [West, 0]
- FHQ tasks: flag VictoryCondition1 -> state of task1: 6 condition(s) now FHQ_fnc_ttAreTasksSuccessful, its assignments and publicVariable removed
- FHQ tasks: flag VictoryCondition2 -> state of task2: 7 condition(s) now FHQ_fnc_ttAreTasksSuccessful, its assignments and publicVariable removed
- FHQ tasks: flag VictoryCondition3 -> state of task3: 7 condition(s) now FHQ_fnc_ttAreTasksSuccessful, its assignments and publicVariable removed
- FHQ tasks: flag VictoryCondition4 -> state of task4: 1 condition(s) now FHQ_fnc_ttAreTasksSuccessful, its assignments and publicVariable removed
- collect.sqf: task variable tskEvidence1 not found in briefing; statement dropped
- collect.sqf: copied and translated; check by hand

## Ep 05 - co@05_ace_versus_aversus.chernarus

| | A2 | A3 |
|---|---|---|
| crewed vehicles | 6 | 6 |
| diary records |  | 3 |
| empty objects | 27 | 27 |
| groups |  | 14 |
| logics | 2 |  |
| markers | 12 | 12 |
| tasks |  | 4 |
| triggers | 10 | 10 |
| units | 54 | 54 |
| waypoints | 52 | 52 |

Dropped: `logic MartaManager` x1, `logic ACE_Wounds_Logic` x1

Review:
- group 5 wp2: set to AWARE: the group starts SAFE and would walk from here
- group 6 wp2: set to AWARE: the group starts SAFE and would walk from here
- group 7 wp5: set to AWARE: the group starts SAFE and would walk from here
- group 9 wp4: set to AWARE: the group starts SAFE and would walk from here
- object ACE_WeaponBox_Launchers_USMC: magazine Stinger: no magazine found for CUP_launch_FIM92Stinger  ; dropped
- FHQ tasks: flag VictoryCondition1 -> state of task1: 4 condition(s) now FHQ_fnc_ttAreTasksSuccessful, its assignments and publicVariable removed
- FHQ tasks: flag VictoryCondition2 -> state of task2: 4 condition(s) now FHQ_fnc_ttAreTasksSuccessful, its assignments and publicVariable removed
- FHQ tasks: flag VictoryCondition3 -> state of task3: 4 condition(s) now FHQ_fnc_ttAreTasksSuccessful, its assignments and publicVariable removed
- FHQ tasks: flag VictoryCondition4 -> state of task4: 1 condition(s) now FHQ_fnc_ttAreTasksSuccessful, its assignments and publicVariable removed

## Ep 06 - co@05_ace_versus_abyssus_invocat.chernarus

| | A2 | A3 |
|---|---|---|
| crewed vehicles | 8 | 8 |
| diary records |  | 3 |
| empty objects | 18 | 18 |
| groups |  | 15 |
| logics | 2 |  |
| markers | 15 | 15 |
| tasks |  | 3 |
| triggers | 8 | 8 |
| units | 30 | 30 |
| waypoints | 38 | 38 |

Dropped: `logic MartaManager` x1, `logic ACE_Wounds_Logic` x1

Review:
- group 16 Kramer: unit set to FLY in A2 (paradrop?); placed at its map position
- trigger vCOND2: check A2-specific code: 'setFriend' in: Resistance setFriend [West, 1]
- trigger compromised: check A2-specific code: 'setFriend' in: Resistance setFriend [West, 0]
- FHQ tasks: flag VictoryCondition1 -> state of task1: 1 condition(s) now FHQ_fnc_ttAreTasksSuccessful, its assignments and publicVariable removed
- FHQ tasks: flag VictoryCondition2 -> state of task2: 1 condition(s) now FHQ_fnc_ttAreTasksSuccessful, its assignments and publicVariable removed
- FHQ tasks: flag VictoryCondition3 -> state of task3: 1 condition(s) now FHQ_fnc_ttAreTasksSuccessful, its assignments and publicVariable removed

## Ep 07 - co@05_ace_versus_merces_letifer.chernarus

| | A2 | A3 |
|---|---|---|
| crewed vehicles | 9 | 9 |
| diary records |  | 3 |
| empty objects | 21 | 21 |
| groups |  | 19 |
| logics | 2 |  |
| markers | 18 | 18 |
| tasks |  | 3 |
| triggers | 14 | 14 |
| units | 77 | 77 |
| waypoints | 28 | 28 |

Dropped: `logic MartaManager` x1, `logic ACE_Wounds_Logic` x1

Review:
- object gunship1: A2 FLY aircraft: crewed in Eden by its moveInDriver pilot, placed 40 m up so it starts flying
- group 6 wp2: set to AWARE: the group starts SAFE and would walk from here
- group 15 wp4: set to AWARE: the group starts SAFE and would walk from here
- group 16 wp4: set to AWARE: the group starts SAFE and would walk from here
- FHQ tasks: flag VictoryCondition1 -> state of task1: 3 condition(s) now FHQ_fnc_ttAreTasksSuccessful, its assignments and publicVariable removed
- FHQ tasks: flag VictoryCondition2 -> state of task2: 3 condition(s) now FHQ_fnc_ttAreTasksSuccessful, its assignments and publicVariable removed
- FHQ tasks: flag VictoryCondition3 -> state of task3: 1 condition(s) now FHQ_fnc_ttAreTasksSuccessful, its assignments and publicVariable removed

## Ep 08 - co@05_ace_versus_manus_dei.chernarus

| | A2 | A3 |
|---|---|---|
| crewed vehicles | 8 | 8 |
| diary records |  | 3 |
| empty objects | 18 | 18 |
| groups |  | 25 |
| logics | 2 |  |
| markers | 10 | 10 |
| tasks |  | 4 |
| triggers | 11 | 11 |
| units | 74 | 74 |
| waypoints | 53 | 53 |

Dropped: `logic MartaManager` x1, `logic ACE_Wounds_Logic` x1

Review:
- group 26 Pickman: unit set to FLY in A2 (paradrop?); placed at its map position
- trigger NOTICED: A2 'GUER' WEST D trigger -> FHQ detection (WEST present, FHQ_fnc_detectedBy on FHQ_playableUnits)
- group 2 wp2: set to AWARE: the group starts SAFE and would walk from here
- group 4 wp2: set to AWARE: the group starts SAFE and would walk from here
- group 19 wp2: set to AWARE: the group starts SAFE and would walk from here
- object ACE_WeaponBox_Launchers_USMC: magazine Stinger: no magazine found for CUP_launch_FIM92Stinger  ; dropped
- FHQ tasks: flag VictoryCondition2 left as is: each of its tasks is also set succeeded without it
- FHQ tasks: flag VictoryCondition1 -> state of task1: 2 condition(s) now FHQ_fnc_ttAreTasksSuccessful, its assignments and publicVariable removed
- FHQ tasks: flag VictoryCondition3 -> state of task3: 2 condition(s) now FHQ_fnc_ttAreTasksSuccessful, its assignments and publicVariable removed
- FHQ tasks: flag VictoryCondition4 -> state of task4: 1 condition(s) now FHQ_fnc_ttAreTasksSuccessful, its assignments and publicVariable removed

## Ep 09 - co@05_ace_versus_ira_iovis.chernarus

| | A2 | A3 |
|---|---|---|
| diary records |  | 3 |
| empty objects | 45 | 45 |
| groups |  | 33 |
| logics | 6 |  |
| markers | 11 | 11 |
| tasks |  | 3 |
| triggers | 13 | 13 |
| units | 57 | 57 |
| waypoints | 42 | 42 |

Dropped: `logic MartaManager` x1, `logic BattleFieldClearance` x1, `logic AlternativeInjurySimulation` x1, `logic FirstAidSystem` x1, `logic BIS_SRRS_Logic` x1, `logic ACE_Wounds_Logic` x1

Review:
- group 29 wp2: waypoint was attached to a map building; kept at its position, attachment dropped
- object gunship1: A2 FLY aircraft: crewed in Eden by its moveInDriver pilot, placed 40 m up so it starts flying
- trigger 5: A2 'GUER' EAST D trigger -> FHQ detection (EAST present, FHQ_fnc_detectedBy on FHQ_playableUnits)
- trigger 7: A2 soundDet effect 'RadioMusic2_EP1' -> vanilla 'radio' sound
- trigger 11: A2 'GUER' EAST D trigger -> FHQ detection (EAST present, FHQ_fnc_detectedBy on FHQ_playableUnits)
- group 0 november3: magazine ACE_1Rnd_CS_GP25 has no Arma 3 equivalent; dropped
- object ACE_WeaponBox_BIS_US: magazine ACE_M224HE_CSWDM has no Arma 3 equivalent; dropped
- object ACE_WeaponBox_BIS_US: magazine ACE_M224WP_CSWDM has no Arma 3 equivalent; dropped
- FHQ tasks: flag VictoryCondition1 -> state of task1: 4 condition(s) now FHQ_fnc_ttAreTasksSuccessful, its assignments and publicVariable removed
- FHQ tasks: flag VictoryCondition2 -> state of task2: 2 condition(s) now FHQ_fnc_ttAreTasksSuccessful, its assignments and publicVariable removed
- FHQ tasks: flag VictoryCondition3 -> state of task3: 1 condition(s) now FHQ_fnc_ttAreTasksSuccessful, its assignments and publicVariable removed
- gear pool: magazine ACE_1Rnd_CS_GP25 has no Arma 3 equivalent; dropped

## Ep 10 - co@05_ace_versus_somni_aestatis.chernarus

| | A2 | A3 |
|---|---|---|
| crewed vehicles | 4 | 4 |
| diary records |  | 3 |
| empty objects | 21 | 21 |
| groups |  | 35 |
| logics | 2 |  |
| markers | 18 | 18 |
| tasks |  | 2 |
| triggers | 8 | 8 |
| units | 45 | 45 |
| waypoints | 33 | 33 |

Dropped: `logic MartaManager` x1, `logic ACE_Wounds_Logic` x1

Review:
- trigger 0: A2 soundDet effect 'OwlSfx' -> vanilla 'owl' sound
- trigger 0: A2 'GUER' WEST D trigger -> FHQ detection (WEST present, FHQ_fnc_detectedBy on FHQ_playableUnits)
- FHQ tasks: flag VictoryCondition1 left as is: each of its tasks is also set succeeded without it
- FHQ tasks: flag VictoryCondition2 left as is: each of its tasks is also set succeeded without it

## Ep 11 - co@05_ace_versus_neco_ergo_emereo.chernarus

| | A2 | A3 |
|---|---|---|
| crewed vehicles | 1 | 1 |
| diary records |  | 3 |
| empty objects | 15 | 15 |
| groups |  | 8 |
| logics | 7 | 1 |
| markers | 13 | 13 |
| tasks |  | 3 |
| triggers | 10 | 10 |
| units | 31 | 31 |
| waypoints | 24 | 24 |

Dropped: `logic BIS_SRRS_Logic` x1, `logic MartaManager` x1, `logic AlternativeInjurySimulation` x1, `logic BattleFieldClearance` x1, `logic FirstAidSystem` x1, `logic ACE_Wounds_Logic` x1

Review:
- group 0 escort3: CUP_C_C_Policeman_01: CUP_8Rnd_762x25_TT overfills the uniform
- group 0 escort2: CUP_C_C_Policeman_01: CUP_8Rnd_762x25_TT overfills the uniform
- group 0 escort1: CUP_C_C_Policeman_01: CUP_8Rnd_762x25_TT overfills the uniform
- group 6 Policeman: CUP_C_C_Policeman_01: CUP_30Rnd_45ACP_M3A1_M overfills the uniform
- group 7 Policeman: CUP_C_C_Policeman_01: CUP_8Rnd_762x25_TT overfills the uniform
- group 8 escort3_1: CUP_C_C_Policeman_01: CUP_8Rnd_762x25_TT overfills the uniform
- group 9 escort3_1_1: CUP_C_C_Policeman_01: CUP_8Rnd_762x25_TT overfills the uniform
- object gunship1: A2 FLY aircraft: crewed in Eden by its moveInDriver pilot, placed 40 m up so it starts flying
- group 6 wp2: set to AWARE: the group starts SAFE and would walk from here
- FHQ tasks: flag freed left as is: it is also set without a task, or to another value
- FHQ tasks: flag VictoryCondition1 -> state of task1: 2 condition(s) now FHQ_fnc_ttAreTasksSuccessful, its assignments and publicVariable removed
- FHQ tasks: flag VictoryCondition2 -> state of task2: 2 condition(s) now FHQ_fnc_ttAreTasksSuccessful, its assignments and publicVariable removed
- FHQ tasks: flag VictoryCondition3 -> state of task3: 1 condition(s) now FHQ_fnc_ttAreTasksSuccessful, its assignments and publicVariable removed

## Ep 12 - co@05_ace_versus_terminus_salvate.chernarus

| | A2 | A3 |
|---|---|---|
| crewed vehicles | 4 | 4 |
| diary records |  | 3 |
| empty objects | 11 | 11 |
| groups |  | 15 |
| logics | 2 |  |
| markers | 16 | 16 |
| tasks |  | 3 |
| triggers | 12 | 12 |
| units | 44 | 44 |
| waypoints | 59 | 59 |

Dropped: `logic MartaManager` x1, `logic ACE_Wounds_Logic` x1

Review:
- group 0 november5: CUP_C_C_Profiteer_02: CUP_8Rnd_762x25_TT overfills the uniform
- group 0 november2: CUP_C_C_Profiteer_04: CUP_8Rnd_762x25_TT overfills the uniform
- group 0 november3: CUP_C_C_Profiteer_01: IEDUrbanSmall_Remote_Mag overfills the uniform
- object gunship1: A2 FLY aircraft: crewed in Eden by its moveInDriver pilot, placed 40 m up so it starts flying
- object chopper1: A2 FLY aircraft: crewed in Eden by its moveInDriver pilot, placed 30 m up so it starts flying
- object chopper2: A2 FLY aircraft: crewed in Eden by its moveInDriver pilot, placed 30 m up so it starts flying
- object chopper3: A2 FLY aircraft: crewed in Eden by its moveInDriver pilot, placed 30 m up so it starts flying
- group 6 wp2: set to AWARE: the group starts SAFE and would walk from here
- group 7 wp2: set to AWARE: the group starts SAFE and would walk from here
- group 10 wp2: set to AWARE: the group starts SAFE and would walk from here
- group 12 wp2: set to AWARE: the group starts SAFE and would walk from here
- group 14 wp2: set to AWARE: the group starts SAFE and would walk from here
- FHQ tasks: flag VictoryCondition2 left as is: it is also set without a task, or to another value
- FHQ tasks: flag VictoryCondition1 -> state of task1: 10 condition(s) now FHQ_fnc_ttAreTasksSuccessful, its assignments and publicVariable removed
- FHQ tasks: flag VictoryCondition3 -> state of task3: 1 condition(s) now FHQ_fnc_ttAreTasksSuccessful, its assignments and publicVariable removed

## Ep 13 - co@05_ace_versus_axis_mundi.chernarus

| | A2 | A3 |
|---|---|---|
| crewed vehicles | 13 | 13 |
| diary records |  | 3 |
| empty objects | 34 | 34 |
| groups |  | 38 |
| logics | 2 |  |
| markers | 21 | 21 |
| tasks |  | 4 |
| triggers | 10 | 10 |
| units | 72 | 72 |
| waypoints | 85 | 85 |

Dropped: `logic MartaManager` x1, `logic ACE_Wounds_Logic` x1

Review:
- group 17 wp1: waypoint was attached to a map building (house position 3); kept at its position, attachment dropped
- group 18 wp1: waypoint was attached to a map building (house position 0); kept at its position, attachment dropped
- object hip1: A2 FLY aircraft: crewed in Eden by its moveInDriver pilot, placed 150 m up so it starts flying
- object frogfoot: A2 FLY aircraft: crewed in Eden by its moveInDriver pilot, placed 150 m up so it starts flying
- object terminus1: A2 FLY aircraft: crewed in Eden by its moveInDriver pilot, placed 150 m up so it starts flying
- trigger ALARM: A2 'GUER' WEST D trigger -> FHQ detection (WEST present, FHQ_fnc_detectedBy on FHQ_playableUnits)
- group 2 wp2: set to AWARE: the group starts SAFE and would walk from here
- group 4 wp2: set to AWARE: the group starts SAFE and would walk from here
- group 5 wp2: set to AWARE: the group starts SAFE and would walk from here
- group 6 wp2: set to AWARE: the group starts SAFE and would walk from here
- group 7 wp2: set to AWARE: the group starts SAFE and would walk from here
- group 8 wp2: set to AWARE: the group starts SAFE and would walk from here
- group 9 wp2: set to AWARE: the group starts SAFE and would walk from here
- group 10 wp2: set to AWARE: the group starts SAFE and would walk from here
- FHQ tasks: flag VictoryCondition1 is never read: its assignments and publicVariable removed
- FHQ tasks: flag VictoryCondition2 -> state of task2: 0 condition(s) now FHQ_fnc_ttAreTasksSuccessful, its assignments and publicVariable removed
- FHQ tasks: flag VictoryCondition3 -> state of task3: 2 condition(s) now FHQ_fnc_ttAreTasksSuccessful, its assignments and publicVariable removed
- FHQ tasks: flag VictoryCondition4 -> state of task4: 1 condition(s) now FHQ_fnc_ttAreTasksSuccessful, its assignments and publicVariable removed

## Ep 14 - co@05_ace_versus_fultus.chernarus

| | A2 | A3 |
|---|---|---|
| crewed vehicles | 4 | 4 |
| diary records |  | 3 |
| empty objects | 8 | 8 |
| groups |  | 8 |
| logics | 2 |  |
| markers | 18 | 18 |
| tasks |  | 4 |
| triggers | 9 | 9 |
| units | 63 | 63 |
| waypoints | 31 | 31 |

Dropped: `logic MartaManager` x1, `logic ACE_Wounds_Logic` x1

Review:
- group 3 USMC_Soldier: this setbehaviour "middle"; removed: not a behaviour, so it only gave a script error
- object gunship1: A2 FLY aircraft: crewed in Eden by its moveInDriver pilot, placed 40 m up so it starts flying
- trigger ALARM: A2 'GUER' WEST D trigger -> FHQ detection (WEST present, FHQ_fnc_detectedBy on FHQ_playableUnits)
- FHQ tasks: flag VictoryCondition1 -> state of task1: 6 condition(s) now FHQ_fnc_ttAreTasksSuccessful, its assignments and publicVariable removed
- FHQ tasks: flag VictoryCondition2 -> state of task2: 3 condition(s) now FHQ_fnc_ttAreTasksSuccessful, its assignments and publicVariable removed
- FHQ tasks: flag VictoryCondition3 -> state of task3: 3 condition(s) now FHQ_fnc_ttAreTasksSuccessful, its assignments and publicVariable removed
- FHQ tasks: flag VictoryCondition4 -> state of task4: 1 condition(s) now FHQ_fnc_ttAreTasksSuccessful, its assignments and publicVariable removed

## Ep 15 - co@05_ace_versus_erga_omnes.chernarus

| | A2 | A3 |
|---|---|---|
| crewed vehicles | 16 | 16 |
| diary records |  | 3 |
| empty objects | 63 | 62 |
| groups |  | 24 |
| logics | 2 |  |
| markers | 21 | 21 |
| tasks |  | 4 |
| triggers | 11 | 11 |
| units | 47 | 47 |
| waypoints | 35 | 35 |

Dropped: `logic MartaManager` x1, `logic ACE_Wounds_Logic` x1, `ACE_RopeBox` x1

Review:
- trigger 7: A2 'GUER' EAST D trigger -> FHQ detection (EAST present, FHQ_fnc_detectedBy on FHQ_playableUnits)
- trigger 8: A2 'GUER' WEST D trigger -> FHQ detection (WEST present, FHQ_fnc_detectedBy on FHQ_playableUnits)
- trigger 9: A2 'GUER' WEST D trigger -> FHQ detection (WEST present, FHQ_fnc_detectedBy on FHQ_playableUnits)
- group 19 wp2: set to AWARE: the group starts SAFE and would walk from here
- group 23 wp2: set to AWARE: the group starts SAFE and would walk from here
- FHQ tasks: flag VictoryCondition1 -> state of task1: 3 condition(s) now FHQ_fnc_ttAreTasksSuccessful, its assignments and publicVariable removed
- FHQ tasks: flag VictoryCondition2 -> state of task2: 3 condition(s) now FHQ_fnc_ttAreTasksSuccessful, its assignments and publicVariable removed
- FHQ tasks: flag VictoryCondition3 -> state of task3: 3 condition(s) now FHQ_fnc_ttAreTasksSuccessful, its assignments and publicVariable removed
- FHQ tasks: flag VictoryCondition4 -> state of task4: 1 condition(s) now FHQ_fnc_ttAreTasksSuccessful, its assignments and publicVariable removed
- briefing: link to marker 'start' (not in the original mission) removed

## Ep 16 - co@05_ace_versus_fistulae_panos.chernarus

| | A2 | A3 |
|---|---|---|
| crewed vehicles | 3 | 3 |
| diary records |  | 3 |
| empty objects | 16 | 16 |
| groups |  | 27 |
| logics | 2 |  |
| markers | 15 | 15 |
| tasks |  | 2 |
| triggers | 10 | 10 |
| units | 69 | 69 |
| waypoints | 40 | 40 |

Dropped: `logic MartaManager` x1, `logic ACE_Wounds_Logic` x1

Review:
- trigger detection: A2 'GUER' WEST D trigger -> FHQ detection (WEST present, FHQ_fnc_detectedBy on FHQ_playableUnits)
- group 23 wp2: set to AWARE: the group starts SAFE and would walk from here
- FHQ tasks: flag VictoryCondition1 -> state of task1: 2 condition(s) now FHQ_fnc_ttAreTasksSuccessful, its assignments and publicVariable removed
- FHQ tasks: flag VictoryCondition2 -> state of task2: 1 condition(s) now FHQ_fnc_ttAreTasksSuccessful, its assignments and publicVariable removed
- gear pool: magazine ACE_TripFlare_M has no Arma 3 equivalent; dropped

## Ep 17 - co@05_ace_versus_leviathan_subridet.chernarus

| | A2 | A3 |
|---|---|---|
| crewed vehicles | 2 | 2 |
| diary records |  | 3 |
| empty objects | 26 | 25 |
| groups |  | 31 |
| logics | 4 | 2 |
| markers | 19 | 19 |
| tasks |  | 3 |
| triggers | 12 | 12 |
| units | 73 | 73 |
| waypoints | 71 | 71 |

Dropped: `logic MartaManager` x1, `logic ACE_Wounds_Logic` x1, `RHSDecalsWallFlag90x135` x1

Review:
- logic logic1: logic init kept; check it runs as expected
- logic logic2: logic init kept; check it runs as expected
- trigger 8: A2 'GUER' EAST D trigger -> FHQ detection (EAST present, FHQ_fnc_detectedBy on FHQ_playableUnits)
- trigger 9: A2 sound effect 'ACE_Suffering16' -> vanilla 'pain' sound
- trigger 10: A2 voice effect 'ACE_BrutalScream1' -> vanilla 'pain' sound
- FHQ tasks: flag VictoryCondition1 -> state of task1: 3 condition(s) now FHQ_fnc_ttAreTasksSuccessful, its assignments and publicVariable removed
- FHQ tasks: flag VictoryCondition2 -> state of task2: 2 condition(s) now FHQ_fnc_ttAreTasksSuccessful, its assignments and publicVariable removed
- FHQ tasks: flag VictoryCondition3 -> state of task3: 1 condition(s) now FHQ_fnc_ttAreTasksSuccessful, its assignments and publicVariable removed
- collect.sqf: task variable tskEvidence1 not found in briefing; statement dropped
- collect.sqf: copied and translated; check by hand
- collect2.sqf: task variable tskEvidence2 not found in briefing; statement dropped
- collect2.sqf: copied and translated; check by hand

## Ep 18 - co@05_ace_versus_lucifer.chernarus

| | A2 | A3 |
|---|---|---|
| crewed vehicles | 3 | 3 |
| diary records |  | 3 |
| empty objects | 31 | 31 |
| groups |  | 19 |
| logics | 2 |  |
| markers | 10 | 10 |
| tasks |  | 2 |
| triggers | 6 | 6 |
| units | 57 | 57 |
| waypoints | 57 | 57 |

Dropped: `logic MartaManager` x1, `logic ACE_Wounds_Logic` x1

Review:
- object hip1: A2 FLY aircraft: crewed in Eden by its moveInDriver pilot, placed 150 m up so it starts flying
- group 5 wp2: set to AWARE: the group starts SAFE and would walk from here
- group 6 wp2: set to AWARE: the group starts SAFE and would walk from here
- group 10 wp2: set to AWARE: the group starts SAFE and would walk from here
- group 15 wp2: set to AWARE: the group starts SAFE and would walk from here
- FHQ tasks: flag VictoryCondition1 -> state of task1: 2 condition(s) now FHQ_fnc_ttAreTasksSuccessful, its assignments and publicVariable removed
- FHQ tasks: flag VictoryCondition2 -> state of task2: 1 condition(s) now FHQ_fnc_ttAreTasksSuccessful, its assignments and publicVariable removed

## Ep 19 - co@05_ace_versus_caedes_et_ins.chernarus

| | A2 | A3 |
|---|---|---|
| diary records |  | 3 |
| empty objects | 18 | 17 |
| groups |  | 54 |
| logics | 2 |  |
| markers | 14 | 14 |
| tasks |  | 3 |
| triggers | 8 | 8 |
| units | 129 | 129 |
| waypoints | 23 | 23 |

Dropped: `logic MartaManager` x1, `logic ACE_Wounds_Logic` x1, `RHSDecalsWallFlag90x135` x1

Review:
- group 7 Priest: CUP_C_C_Priest_01: CUP_30Rnd_9x19_MP5 overfills the uniform
- group 8 Priest: CUP_C_C_Priest_01: CUP_30Rnd_9x19_MP5 overfills the uniform
- group 9 Priest: CUP_C_C_Priest_01: CUP_30Rnd_9x19_MP5 overfills the uniform
- group 10 p1_2_3: CUP_C_R_Priest_01: CUP_30Rnd_9x19_MP5 overfills the uniform
- group 47 Priest: CUP_C_C_Priest_01: CUP_30Rnd_9x19_MP5 overfills the uniform
- group 48 Priest: CUP_C_C_Priest_01: CUP_30Rnd_9x19_MP5 overfills the uniform
- trigger area1: A2 'GUER' EAST D trigger -> FHQ detection (EAST present, FHQ_fnc_detectedBy on FHQ_playableUnits)
- trigger vCOND1: A2 voice effect 'pain07' -> vanilla 'pain' sound
- trigger vCOND2: A2 voice effect 'pain07' -> vanilla 'pain' sound
- trigger area2: A2 'GUER' EAST D trigger -> FHQ detection (EAST present, FHQ_fnc_detectedBy on FHQ_playableUnits)
- FHQ tasks: flag VictoryCondition1 -> state of task1: 2 condition(s) now FHQ_fnc_ttAreTasksSuccessful, its assignments and publicVariable removed
- FHQ tasks: flag VictoryCondition2 -> state of task2: 2 condition(s) now FHQ_fnc_ttAreTasksSuccessful, its assignments and publicVariable removed
- FHQ tasks: flag VictoryCondition3 -> state of task3: 1 condition(s) now FHQ_fnc_ttAreTasksSuccessful, its assignments and publicVariable removed

## Ep 20 - co@05_ace_versus_regnum_aeternum.chernarus

| | A2 | A3 |
|---|---|---|
| crewed vehicles | 2 | 2 |
| diary records |  | 3 |
| empty objects | 53 | 53 |
| groups |  | 22 |
| logics | 2 |  |
| markers | 22 | 22 |
| tasks |  | 2 |
| triggers | 11 | 11 |
| units | 87 | 87 |
| waypoints | 43 | 43 |

Dropped: `logic MartaManager` x1, `logic ACE_Wounds_Logic` x1

Review:
- object plane1: A2 FLY aircraft: crewed in Eden by its moveInDriver pilot, placed 150 m up so it starts flying
- trigger ALARM: A2 'GUER' EAST D trigger -> FHQ detection (EAST present, FHQ_fnc_detectedBy on FHQ_playableUnits)
- group 6 wp2: set to AWARE: the group starts SAFE and would walk from here
- group 0 november5: magazine Igla: no magazine found for CUP_launch_9K32Strela  ; dropped
- object ACE_MagazineBox_Launchers_RU: magazine Igla: no magazine found for CUP_launch_9K32Strela  ; dropped
- FHQ tasks: flag VictoryCondition1 -> state of task1: 2 condition(s) now FHQ_fnc_ttAreTasksSuccessful, its assignments and publicVariable removed
- FHQ tasks: flag VictoryCondition2 -> state of task2: 1 condition(s) now FHQ_fnc_ttAreTasksSuccessful, its assignments and publicVariable removed

## Ep 21 - co@05_ace_versus_ebulus.chernarus

| | A2 | A3 |
|---|---|---|
| crewed vehicles | 6 | 6 |
| diary records |  | 3 |
| empty objects | 37 | 37 |
| groups |  | 26 |
| logics | 2 |  |
| markers | 20 | 20 |
| tasks |  | 4 |
| triggers | 11 | 11 |
| units | 70 | 70 |
| waypoints | 37 | 37 |

Dropped: `logic MartaManager` x1, `logic ACE_Wounds_Logic` x1

Review:
- object gunship1: A2 FLY aircraft: crewed in Eden by its moveInDriver pilot, placed 40 m up so it starts flying
- trigger alarm: A2 'GUER' WEST D trigger -> FHQ detection (WEST present, FHQ_fnc_detectedBy on FHQ_playableUnits)
- group 16 wp2: set to AWARE: the group starts SAFE and would walk from here
- group 4 wp3: task variable task1e not found in briefing; statement dropped
- FHQ tasks: flag VictoryCondition1 -> state of task1: 1 condition(s) now FHQ_fnc_ttAreTasksSuccessful, its assignments and publicVariable removed
- FHQ tasks: flag VictoryCondition2 -> state of task2: 3 condition(s) now FHQ_fnc_ttAreTasksSuccessful, its assignments and publicVariable removed
- FHQ tasks: flag VictoryCondition3 -> state of task3: 2 condition(s) now FHQ_fnc_ttAreTasksSuccessful, its assignments and publicVariable removed
- FHQ tasks: flag VictoryCondition4 -> state of task4: 1 condition(s) now FHQ_fnc_ttAreTasksSuccessful, its assignments and publicVariable removed

## Ep 22 - co@05_ace_versus_iconoclastae.chernarus

| | A2 | A3 |
|---|---|---|
| crewed vehicles | 9 | 9 |
| diary records |  | 3 |
| empty objects | 56 | 56 |
| groups |  | 24 |
| logics | 2 |  |
| markers | 19 | 19 |
| tasks |  | 3 |
| triggers | 9 | 9 |
| units | 60 | 60 |
| waypoints | 28 | 28 |

Dropped: `logic MartaManager` x1, `logic ACE_Wounds_Logic` x1

Review:
- FHQ tasks: flag VictoryCondition1 -> state of task1: 2 condition(s) now FHQ_fnc_ttAreTasksSuccessful, its assignments and publicVariable removed
- FHQ tasks: flag VictoryCondition2 -> state of task2: 2 condition(s) now FHQ_fnc_ttAreTasksSuccessful, its assignments and publicVariable removed
- FHQ tasks: flag VictoryCondition3 -> state of task3: 1 condition(s) now FHQ_fnc_ttAreTasksSuccessful, its assignments and publicVariable removed

## Ep 23 - co@05_ace_versus_de_immortalibus.chernarus

| | A2 | A3 |
|---|---|---|
| crewed vehicles | 7 | 7 |
| diary records |  | 3 |
| empty objects | 52 | 30 |
| groups |  | 46 |
| logics | 2 |  |
| markers | 19 | 19 |
| tasks |  | 2 |
| triggers | 17 | 17 |
| trip flare triggers |  | 22 |
| units | 75 | 75 |
| waypoints | 85 | 85 |

Dropped: `logic MartaManager` x1, `logic ACE_Wounds_Logic` x1

Review:
- group 33 wp4: waypoint was attached to a map building; kept at its position, attachment dropped
- group 33 wp5: waypoint was attached to a map building; kept at its position, attachment dropped
- group 33 wp6: waypoint was attached to a map building; kept at its position, attachment dropped
- object gunship1: A2 FLY aircraft: crewed in Eden by its moveInDriver pilot, placed 40 m up so it starts flying
- trigger ASOUND: A2 soundDet effect 'AlarmSfx' -> vanilla 'alarm' sound
- trigger 12: A2 'GUER' WEST D trigger -> FHQ detection (WEST present, FHQ_fnc_detectedBy on FHQ_playableUnits)
- group 13 wp2: set to AWARE: the group starts SAFE and would walk from here
- group 14 wp2: set to AWARE: the group starts SAFE and would walk from here
- group 15 wp2: set to AWARE: the group starts SAFE and would walk from here
- group 33 wp2: set to AWARE: the group starts SAFE and would walk from here
- trigger 4: task variable task3a not found in briefing; statement dropped
- trigger 4: task variable task3b not found in briefing; statement dropped
- trigger 4: task variable task3c not found in briefing; statement dropped
- trigger 4: task variable task3d not found in briefing; statement dropped
- trigger 4: task variable task3e not found in briefing; statement dropped
- FHQ tasks: flag VictoryCondition1 -> state of task1: 3 condition(s) now FHQ_fnc_ttAreTasksSuccessful, its assignments and publicVariable removed
- FHQ tasks: flag VictoryCondition2 -> state of task2: 1 condition(s) now FHQ_fnc_ttAreTasksSuccessful, its assignments and publicVariable removed

## Ep 24 - co@05_ace_versus_trivium.chernarus

| | A2 | A3 |
|---|---|---|
| crewed vehicles | 1 | 1 |
| diary records |  | 3 |
| empty objects | 27 | 27 |
| groups |  | 9 |
| logics | 2 |  |
| markers | 23 | 23 |
| tasks |  | 3 |
| triggers | 9 | 9 |
| units | 35 | 35 |
| waypoints | 17 | 17 |

Dropped: `logic MartaManager` x1, `logic ACE_Wounds_Logic` x1

Review:
- object gunship1: A2 FLY aircraft: crewed in Eden by its moveInDriver pilot, placed 40 m up so it starts flying
- trigger ALARM: A2 'GUER' WEST D trigger -> FHQ detection (WEST present, FHQ_fnc_detectedBy on FHQ_playableUnits)
- object BAF_Offroad_W: magazine ACE_M2_CSWDM has no Arma 3 equivalent; dropped
- FHQ tasks: flag VictoryCondition1 -> state of task1: 3 condition(s) now FHQ_fnc_ttAreTasksSuccessful, its assignments and publicVariable removed
- FHQ tasks: flag VictoryCondition2 -> state of task2: 3 condition(s) now FHQ_fnc_ttAreTasksSuccessful, its assignments and publicVariable removed
- FHQ tasks: flag VictoryCondition3 -> state of task3: 1 condition(s) now FHQ_fnc_ttAreTasksSuccessful, its assignments and publicVariable removed

## Ep 25 - co@05_ace_versus_frangentur.chernarus

| | A2 | A3 |
|---|---|---|
| crewed vehicles | 4 | 4 |
| diary records |  | 3 |
| empty objects | 31 | 31 |
| groups |  | 21 |
| logics | 5 |  |
| markers | 22 | 22 |
| tasks |  | 3 |
| triggers | 8 | 8 |
| units | 48 | 48 |
| waypoints | 42 | 42 |

Dropped: `logic UAVManager` x3, `logic MartaManager` x1, `logic ACE_Wounds_Logic` x1

Review:
- object gunship1: A2 FLY aircraft: crewed in Eden by its moveInDriver pilot, placed 40 m up so it starts flying
- trigger Alarm: A2 'GUER' WEST D trigger -> FHQ detection (WEST present, FHQ_fnc_detectedBy on FHQ_playableUnits)
- group 10 wp2: set to AWARE: the group starts SAFE and would walk from here
- group 21 wp2: set to AWARE: the group starts SAFE and would walk from here
- object MTVR: magazine Stinger: no magazine found for CUP_launch_FIM92Stinger  ; dropped
- FHQ tasks: flag VictoryCondition1 -> state of task1: 3 condition(s) now FHQ_fnc_ttAreTasksSuccessful, its assignments and publicVariable removed
- FHQ tasks: flag VictoryCondition2 -> state of task2: 3 condition(s) now FHQ_fnc_ttAreTasksSuccessful, its assignments and publicVariable removed
- FHQ tasks: flag VictoryCondition3 -> state of task3: 1 condition(s) now FHQ_fnc_ttAreTasksSuccessful, its assignments and publicVariable removed

## Ep 26 - co@05_ace_versus_hic_sunt_dracones.chernarus

| | A2 | A3 |
|---|---|---|
| crewed vehicles | 6 | 6 |
| diary records |  | 3 |
| empty objects | 31 | 31 |
| groups |  | 33 |
| logics | 2 |  |
| markers | 16 | 16 |
| tasks |  | 4 |
| triggers | 8 | 8 |
| units | 63 | 63 |
| waypoints | 75 | 75 |

Dropped: `logic MartaManager` x1, `logic ACE_Wounds_Logic` x1

Review:
- object gunship1: A2 FLY aircraft: crewed in Eden by its moveInDriver pilot, placed 40 m up so it starts flying
- FHQ tasks: flag VictoryCondition1 -> state of task1: 4 condition(s) now FHQ_fnc_ttAreTasksSuccessful, its assignments and publicVariable removed
- FHQ tasks: flag VictoryCondition2 -> state of task2: 5 condition(s) now FHQ_fnc_ttAreTasksSuccessful, its assignments and publicVariable removed
- FHQ tasks: flag VictoryCondition3 -> state of task3: 5 condition(s) now FHQ_fnc_ttAreTasksSuccessful, its assignments and publicVariable removed
- FHQ tasks: flag VictoryCondition4 -> state of task4: 1 condition(s) now FHQ_fnc_ttAreTasksSuccessful, its assignments and publicVariable removed

## Ep 27 - co@05_ace_versus_sinister_et_dexter.chernarus

| | A2 | A3 |
|---|---|---|
| crewed vehicles | 4 | 4 |
| diary records |  | 3 |
| empty objects | 56 | 36 |
| groups |  | 14 |
| logics | 2 |  |
| markers | 15 | 15 |
| tasks |  | 3 |
| triggers | 9 | 9 |
| trip flare triggers |  | 20 |
| units | 45 | 45 |
| waypoints | 23 | 23 |

Dropped: `logic MartaManager` x1, `logic ACE_Wounds_Logic` x1

Review:
- object gunship1: A2 FLY aircraft: crewed in Eden by its moveInDriver pilot, placed 40 m up so it starts flying
- object terminus1: A2 FLY aircraft: crewed in Eden by its moveInDriver pilot, placed 40 m up so it starts flying
- group 6 wp2: set to AWARE: the group starts SAFE and would walk from here
- group 7 wp2: set to AWARE: the group starts SAFE and would walk from here
- group 0 november4: magazine Stinger: no magazine found for CUP_launch_FIM92Stinger  ; dropped
- object ACE_MagazineBox_GUE: magazine ACE_DSHKM_CSWDM has no Arma 3 equivalent; dropped
- object ACE_OrdnanceBox_GUE: magazine Stinger: no magazine found for CUP_launch_FIM92Stinger  ; dropped
- FHQ tasks: flag VictoryCondition1 -> state of task1: 5 condition(s) now FHQ_fnc_ttAreTasksSuccessful, its assignments and publicVariable removed
- FHQ tasks: flag VictoryCondition2 -> state of task2: 8 condition(s) now FHQ_fnc_ttAreTasksSuccessful, its assignments and publicVariable removed
- FHQ tasks: flag VictoryCondition3 -> state of task3: 1 condition(s) now FHQ_fnc_ttAreTasksSuccessful, its assignments and publicVariable removed

## Ep 28 - co@05_ace_versus_erratum_millesimum.chernarus

| | A2 | A3 |
|---|---|---|
| crewed vehicles | 6 | 6 |
| diary records |  | 3 |
| empty objects | 14 | 14 |
| groups |  | 13 |
| logics | 2 |  |
| markers | 14 | 14 |
| tasks |  | 3 |
| triggers | 12 | 12 |
| units | 43 | 43 |
| waypoints | 32 | 32 |

Dropped: `logic MartaManager` x1, `logic ACE_Wounds_Logic` x1

Review:
- object heli1: A2 FLY aircraft: crewed in Eden by its moveInDriver pilot, placed 150 m up so it starts flying
- object heli2: A2 FLY aircraft: crewed in Eden by its moveInDriver pilot, placed 150 m up so it starts flying
- group 4 wp2: set to AWARE: the group starts SAFE and would walk from here
- group 5 wp2: set to AWARE: the group starts SAFE and would walk from here
- group 13 wp2: set to AWARE: the group starts SAFE and would walk from here
- FHQ tasks: flag VictoryCondition1 -> state of task1: 2 condition(s) now FHQ_fnc_ttAreTasksSuccessful, its assignments and publicVariable removed
- FHQ tasks: flag VictoryCondition2 -> state of task2: 4 condition(s) now FHQ_fnc_ttAreTasksSuccessful, its assignments and publicVariable removed
- FHQ tasks: flag VictoryCondition3 -> state of task3: 1 condition(s) now FHQ_fnc_ttAreTasksSuccessful, its assignments and publicVariable removed

## Ep 29 - co@05_ace_versus_sanabilis.chernarus

| | A2 | A3 |
|---|---|---|
| crewed vehicles | 4 | 4 |
| diary records |  | 3 |
| empty objects | 16 | 16 |
| groups |  | 19 |
| logics | 3 |  |
| markers | 18 | 18 |
| tasks |  | 2 |
| triggers | 13 | 13 |
| units | 54 | 54 |
| waypoints | 38 | 38 |

Dropped: `logic MartaManager` x1, `logic ACE_Wounds_Logic` x1, `logic BIS_SRRS_Logic` x1

Review:
- trigger ALARM: A2 'GUER' EAST D trigger -> FHQ detection (EAST present, FHQ_fnc_detectedBy on FHQ_playableUnits)
- group 8 wp2: set to AWARE: the group starts SAFE and would walk from here
- group 10 wp2: set to AWARE: the group starts SAFE and would walk from here
- group 11 wp2: set to AWARE: the group starts SAFE and would walk from here
- group 14 wp1: set to AWARE: the group starts SAFE and would walk from here
- group 15 wp1: set to AWARE: the group starts SAFE and would walk from here
- group 16 wp2: set to AWARE: the group starts SAFE and would walk from here
- group 18 wp2: set to AWARE: the group starts SAFE and would walk from here
- FHQ tasks: flag VictoryCondition1 -> state of task1: 1 condition(s) now FHQ_fnc_ttAreTasksSuccessful, its assignments and publicVariable removed
- FHQ tasks: flag VictoryCondition2 -> state of task2: 1 condition(s) now FHQ_fnc_ttAreTasksSuccessful, its assignments and publicVariable removed
- collect.sqf: task variable tskEvidence1 not found in briefing; statement dropped
- collect.sqf: copied and translated; check by hand

## Ep 30 - co@05_ace_versus_corona_martyris.chernarus

| | A2 | A3 |
|---|---|---|
| crewed vehicles | 8 | 8 |
| diary records |  | 3 |
| empty objects | 15 | 15 |
| groups |  | 25 |
| logics | 3 |  |
| markers | 16 | 16 |
| tasks |  | 2 |
| triggers | 8 | 8 |
| units | 51 | 51 |
| waypoints | 47 | 47 |

Dropped: `logic MartaManager` x1, `logic ACE_Wounds_Logic` x1, `logic BIS_SRRS_Logic` x1

Review:
- group 5 wp2: set to AWARE: the group starts SAFE and would walk from here
- group 13 wp2: set to AWARE: the group starts SAFE and would walk from here
- group 14 wp2: set to AWARE: the group starts SAFE and would walk from here
- group 20 wp7: set to AWARE: the group starts SAFE and would walk from here
- group 21 wp3: set to AWARE: the group starts SAFE and would walk from here
- group 25 wp2: set to AWARE: the group starts SAFE and would walk from here
- group 27 wp6: set to AWARE: the group starts SAFE and would walk from here
- FHQ tasks: flag VictoryCondition1 -> state of task1: 6 condition(s) now FHQ_fnc_ttAreTasksSuccessful, its assignments and publicVariable removed
- FHQ tasks: flag VictoryCondition2 -> state of task2: 1 condition(s) now FHQ_fnc_ttAreTasksSuccessful, its assignments and publicVariable removed
