# Ported missions

Every mission converted so far and where it stands. Update the status when a mission moves (see the lifecycle in [CLAUDE.md](../CLAUDE.md)).

| Status | Meaning | Where |
|---|---|---|
| `wip` | converted, untouched | `@wip\` (not tracked) |
| `testing` | being edited in Eden / playtested | `missions\` |
| `published` | confirmed working on a coop night | `missions\` |

**Review items** is the number of things the conversion report asks to check by hand for that mission: overfilled vests, gear removals that found nothing, scripts not carried over, and so on. See [reports/](reports/). **Not like-for-like** lists the substitutions that change what the player sees.

## Versus (Chernarus): Fuiba

* **Original**: `co@05_ace_versus_*.chernarus` by Fuiba (Arma 2 CO + ACE2), 5 players.
* **Mods**: CBA_A3, CUP (Terrains, Units, Vehicles, Weapons); ACE3 optional.
* **Report**: [reports/CONVERSION_REPORT.md](reports/CONVERSION_REPORT.md)

| Ep | Folder | Name | Status | Review items | Not like-for-like |
|---|---|---|---|---|---|
| 01 | `co@05_ace_versus_01_coeptus.Chernarus` | Operation Coeptus | wip | 3 | |
| 02 | `co@05_ace_versus_02_soter_avidus.Chernarus` | Operation Soter Avidus | wip | 2 | `RU_Housewife5` → a villager |
| 03 | `co@05_ace_versus_03_augescimus.Chernarus` | Operation Augescimus | wip | 11 | `ACE_BTR70_GUE` → BTR-80 (ION); `Secretary3` → a functionary |
| 04 | `co@05_ace_versus_04_umbrae.Chernarus` | Operation Umbrae | wip | 13 | `ACE_WeaponBox_Default` → vanilla NATO weapons box; `Old_moto_TK_Civ_EP1` → TT650 |
| 05 | `co@05_ace_versus_05_aversus.Chernarus` | Operation Aversus | wip | 1 | `ACE_BMD_1_CDF` / `ACE_BMD_2_CDF` → BMP-2; `ACE_SandBox` → support box with ACE sandbags (ACE only) |
| 06 | `co@05_ace_versus_06_abyssus_invocat.Chernarus` | Operation Abyssus Invocat | wip | 3 | `ACE_A10_CBU87` → CUP A-10 default loadout; `ACE_M1A1HA_TUSK_CSAMM` → M1A1 SA TUSK; `ACE_Truck5tOpen` → MTVR; `ACE_Truck5tReammo` → MTVR ammo; `MtvrSalvage_DES_EP1` → MTVR repair |
| 07 | `co@05_ace_versus_07_merces_letifer.Chernarus` | Operation Merces Letifer | wip | 1 | `ACE_BMD_2_CDF` → BMP-2; `ACE_BTR70_CDF` → BTR-80; `CDF_WarfareBMGNest_PK` → DShKM |
| 08 | `co@05_ace_versus_08_manus_dei.Chernarus` | Operation Manus Dei | wip | 2 | `ACE_Truck5tRepair` → MTVR repair; `Fort_Nest_M240` → M2; `Haris_Press_EP1` → vanilla journalist |
| 09 | `co@05_ace_versus_09_ira_iovis.Chernarus` | Operation Ira Iovis | wip | 7 | `Old_moto_TK_Civ_EP1` → TT650; `Pastor` → vanilla Alsatian |
| 10 | `co@05_ace_versus_10_somni_aestatis.Chernarus` | Operation Somnia Aestatis | wip | 1 | `ACE_Truck5t` → MTVR |
| 11 | `co@05_ace_versus_11_neco_ergo_emereo.Chernarus` | Operation Neco Ergo Emereo | wip | 8 | `Old_moto_TK_Civ_EP1` → TT650 |
| 12 | `co@05_ace_versus_12_terminus_salvate.Chernarus` | Operation Terminum Salvate | wip | 7 | |
| 13 | `co@05_ace_versus_13_axis_mundi.Chernarus` | Operation Axis Mundi | wip | 5 | `ACE_BTR70_GUE` → BTR-80 (ION); `Fort_Nest_M240` → M2 |
| 14 | `co@05_ace_versus_14_fultus.Chernarus` | Operation Fultus | wip | 1 | `ACE_Truck5t` / `ACE_Truck5tMG` → MTVR |
| 15 | `co@05_ace_versus_15_erga_omnes.Chernarus` | Operation Erga Omnes | wip | 1 | `ace_arty_120mm_ammo_dm11` / `_dm35` → vehicle ammo box; `ACE_M1A1HC_TUSK_CSAMM` → M1A1 SA TUSK; `ACE_Truck5tReammo` → MTVR ammo |
| 16 | `co@05_ace_versus_16_fistulae_panos.Chernarus` | Operation Fistulae Panos | wip | 1 | `ACE_BTR70_TK` → BTR-60 |
| 17 | `co@05_ace_versus_17_leviathan_subridet.Chernarus` | Operation Leviathan Subridet | wip | 8 | |
| 18 | `co@05_ace_versus_18_lucifer.Chernarus` | Operation Lucifer | wip | 1 | `ACE_BTR70_GUE` → BTR-80 (ION); **`MAZ_543_SCUD_TK_EP1` → BM-21 Grad** |
| 19 | `co@05_ace_versus_19_caedes_et_ins.Chernarus` | Operation Caedes Et Instructus | wip | 8 | `Ins_WarfareBMGNest_PK` → DShKM; `Pickup_PK_INS` → CUP Datsun PK |
| 20 | `co@05_ace_versus_20_regnum_aeternum.Chernarus` | Operation Regnum Aeternum | wip | 3 | `ACE_L39_RU` → Takistani L-39 |
| 21 | `co@05_ace_versus_21_ebulus.Chernarus` | Operation Ebulus | wip | 2 | `ACE_BTR70_GUE` → BTR-80 (ION); `ACE_Truck5tMGOpen` → MTVR; `Fort_Nest_M240` / `USMC_WarfareBMGNest_M240` → M2 |
| 22 | `co@05_ace_versus_22_iconoclastae.Chernarus` | Operation Iconoclastae | wip | 0 | `ACE_BTR70_CDF` → BTR-80; `ACE_Tbox_Mortar_60mm*` → vehicle ammo box |
| 23 | `co@05_ace_versus_23_de_immortalibus.Chernarus` | Operation De Immortalibus | wip | 10 | `ACE_BTR70_GUE` → BTR-80 (ION) |
| 24 | `co@05_ace_versus_24_trivium.Chernarus` | Operation Trivium | wip | 2 | `ACE_Truck5t` → MTVR; `ACE_Truck5tReammo` → MTVR ammo |
| 25 | `co@05_ace_versus_25_frangentur.Chernarus` | Operation Frangentur | wip | 2 | |
| 26 | `co@05_ace_versus_26_hic_sunt_dracones.Chernarus` | Operation Hic Sunt Dracones | wip | 1 | |
| 27 | `co@05_ace_versus_27_sinister_et_dexter.Chernarus` | Operation Sinister Et Dexter | wip | 5 | `ACE_BRDM2_SA9_Gue` → Hilux Igla; `ACE_BTR70_GUE` → BTR-80 (ION) |
| 28 | `co@05_ace_versus_28_erratum_millesimum.Chernarus` | Operation Erratum Millesimum | wip | 2 | |
| 29 | `co@05_ace_versus_29_sanabilis.Chernarus` | Operation Sanabilis | wip | 2 | |
| 30 | `co@05_ace_versus_30_corona_martyris.Chernarus` | Operation Corona Martyris | wip | 0 | `ACE_BAF_M119_D` → US M119; `ACE_RU_Soldier_RPOM` → RPG-18 soldier; `ACE_Truck5tRefuel` → MTVR refuel |

Notes:
* **Ep 01**: the `@wip` copy's `mission.sqm` was saved in Eden after conversion, so it differs from a fresh conversion. Don't replace it with `deploy.py --force` unless that save is unwanted.
* **Ep 18** ("destroy a scud launcher"): converted before CWR3 was allowed, so the Scud is a BM-21 Grad. Consider switching it to the CWR3 `cwr3_o_scud`, the same as Scud Confiscation: in Eden, or through a per-mission override in the converter.

## Versus 2 (Thirsk): Fuiba

* **Original**: `co@05_ace_versus2_*.thirsk` by Fuiba (Arma 2 CO + ACE2), 5 players.
* **Mods**: CBA_A3, the Thirsk terrain, CUP (Units, Vehicles, Weapons); ACE3 optional.
* **Report**: [reports/CONVERSION_REPORT_versus2.md](reports/CONVERSION_REPORT_versus2.md)

| Ep | Folder | Name | Status | Review items | Not like-for-like |
|---|---|---|---|---|---|
| 01 | `co@05_ace_versus2_01_imperium.Thirsk` | Operation Imperium Invisitatum | wip | 4 | `ACE_Pomz_Editor` → vanilla APERS tripwire mine; `car_sedan` → vanilla hatchback |
| 02 | `co@05_ace_versus2_02_archipirata.Thirsk` | Operation Archipirata | wip | 3 | `Old_bike_TK_CIV_EP1` → TT650 |
| 03 | `co@05_ace_versus2_03_pro_pecunia.Thirsk` | Operation Pro Pecunia | wip | 4 | `Pastor` → vanilla Alsatian; `Pickup_PK_INS` → CUP Datsun PK |
| 04 | `co@05_ace_versus2_04_flagellum.Thirsk` | Operation Flagellum Finlandiae | wip | 8 | |
| 05 | `co@05_ace_versus2_05_lex_talionis.Thirsk` | Operation Lex Talionis | wip | 5 | |
| 06 | `co@05_ace_versus2_06_caveat.Thirsk` | Operation Caveat Emptor | wip | 7 | `Pastor` → vanilla Alsatian |
| 07 | `co@05_ace_versus2_07_iugulatus.Thirsk` | Operation Iugulatus | wip | 7 | `ACE_ConcertinaWire` → A2-style razor wire fence |

## PMC Versus Cronos (Altis): Fuiba

* **Original**: `pmcvcro_*.altis` by Fuiba (Arma 3 2D editor, Steam Workshop), 10 players.
* **Mods**: CBA_A3, CUP Weapons; ACE3 optional. Units, vehicles and the map are vanilla.
* **Report**: [reports/CONVERSION_REPORT_pmcvcro.md](reports/CONVERSION_REPORT_pmcvcro.md). Most review items only record a change the converter made, such as an objective flag that now reads the task state.

| Ep | Folder | Name | Status | Review items | Not like-for-like |
|---|---|---|---|---|---|
| 01 | `co@10_pmcvcro_01_resurreximus.Altis` | Resurreximus | testing | 32 | |
| 02 | `co@10_pmcvcro_02_metamorphoses.Altis` | Metamorphoses | wip | 20 | |
| 03 | `co@10_pmcvcro_03_afflamus.Altis` | Afflamus | wip | 16 | |
| 04 | `co@10_pmcvcro_04_alcyon.Altis` | Alcyon | wip | 22 | |
| 05 | `co@10_pmcvcro_05_ignis_graecus.Altis` | Ignis Graecus | wip | 18 | |
| 06 | `co@10_pmcvcro_06_semideus_rabiosus.Altis` | Semideus Rabiosus | wip | 17 | |
| 07 | `co@10_pmcvcro_07_caesiae_maria.Altis` | Caesiae Maria | wip | 19 | |
| 08 | `co@10_pmcvcro_08_canes_currunt.Altis` | Canes Currunt | wip | 21 | |
| 09 | `co@10_pmcvcro_09_terriculi.Altis` | Terriculi | wip | 26 | |
| 10 | `co@10_pmcvcro_10_argentum_vivum.Altis` | Argentum Vivum | wip | 16 | |

Notes:
* **Ep 09**: players keep the AK kit from their unit inits instead of the loadout scripts' HK416s, as the briefing's "older small arms" says.

## One-offs

* **Report**: [reports/CONVERSION_REPORT_oneoffs.md](reports/CONVERSION_REPORT_oneoffs.md)

| Folder | Name | Original author | Players | Mods | Status | Review items | Not like-for-like |
|---|---|---|---|---|---|---|---|
| `co09_humbug_thiefing.Zargabad` | Humbug Thiefing | Phantom Six | 9 | CBA_A3, CUP | wip | 12 | `Offroad_DSHKM_TK_GUE_EP1` → Hilux (DShKM); `Old_bike_TK_INS_EP1` → TT650 |
| `co10_scud_confiscation.ProvingGrounds_PMC` | Scud Confiscation | Nouty | 10 | CBA_A3, CUP, Cold War Rearmed III | wip | 9 | `MAZ_543_SCUD_TK_EP1` → CWR3 Scud-B TEL (Soviet markings) |

Notes:
* **Humbug Thiefing**: the RPG gunners' PG-7 rockets overfill their vests, because the A2 script removed their backpacks. Give them a backpack or fewer rockets in Eden. The ALICE and SILVIE ambient modules are dropped.
* **Scud Confiscation**:
  * Task 3 had no destination in A2, so it's pointed at marker `site`.
  * The BAF AT soldier's MAAWS rounds overfill his vest.
  * One waypoint was attached to a map building; it was kept at its position, and the attachment dropped.

## Not converted yet

These A2 missions are in `@source\` but haven't been converted.

| A2 folder | Author | Notes |
|---|---|---|
| `co09_chesty_01_beachhead.chernarus` … `co09_chesty_05_steamroller.chernarus` | ? | 5-mission series |
| `co09_drug_confiscation.chernarus` | ? | |
| `co10_truck_stop_road.takistan` | ? | |
| `co10_puff_the_magic_dragon.takistan` | VanhA | **On hold**, see below |

### Puff the Magic Dragon (on hold)

* **Original**: `co10_puff_the_magic_dragon.takistan` by VanhA of ICON squad (Arma 2 OA), 10 players, Takistan.
  * Its credits also name Shuko's taskmaster, Tajin's sheep bomb and wolffy.au's random house positions.
* **Players**: US Army and Delta Force (`US_Soldier_*_EP1`, `US_Delta_Force_*_EP1`), with HMMWV M1151s and M2 statics.
* **Others in the mission**: Takistani civilians, a field hospital, an Ural wreck, and animals (1 `Sheep`, 2 `Goat`, 3 `Hen`).
* **Why it was skipped (2026-12-07)**: it has many moving parts beyond what the converter handles.
  * SQS intro and outro (`scripts\alku.sqf` → `intro.sqs` with `playMusic`; `Outro.sqs`).
  * The sheep bomb (`scripts\baa.sqf`): a placed PipeBomb satchel is replaced by a live sheep carrying the bomb (`sheepmove.sqf` moves it).
  * A car bomb (`scripts\pam.sqf`): only a Takistani civilian woman can drive it, and it blows on a 30 s timer through `explosion.sqf`.
  * `scripts\eject.sqf` (a group ejects from its vehicle), `osui.sqf` (a group stops being captive) and `ammo.sqf`.
  * crB random house-position and teleport scripts (`crB_scripts\`).
  * `VanhA.h`: a logo overlay (`Images\pic2.paa`).
* **Before picking it up**: confirm in game which sheep, goat and hen classes Arma 3 (vanilla or CUP) has, since the class dump has no animals. Then ask the user. It would be a `OneOff`, with the scripts ported by hand.
