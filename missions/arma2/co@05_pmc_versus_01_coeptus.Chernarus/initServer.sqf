// In case FHQ_playableUnits isn't init in time and cause script error
playerList = [];
if !(isNil "november1") then {playerList pushBack november1;};
if !(isNil "november3") then {playerList pushBack november3;};
if !(isNil "november2") then {playerList pushBack november2;};
if !(isNil "november5") then {playerList pushBack november5;};
if !(isNil "november4") then {playerList pushBack november4;};
publicVariable "playerList";

// Gear selection pool from the original description.ext
if (!isNil "boat") then {
	boat addWeaponCargoGlobal ["CUP_arifle_M4A1_Aim_Laser_snds", 1];
	boat addWeaponCargoGlobal ["CUP_arifle_M4A1_black", 1];
	boat addWeaponCargoGlobal ["CUP_arifle_AK74M", 1];
	boat addWeaponCargoGlobal ["CUP_arifle_AS_VAL", 1];
	boat addWeaponCargoGlobal ["CUP_smg_bizon_snds", 2];
	boat addWeaponCargoGlobal ["CUP_hgun_PB6P9_snds", 4];
	boat addWeaponCargoGlobal ["Binocular", 2];
	boat addItemCargoGlobal ["NVGoggles", 5];
	boat addMagazineCargoGlobal ["B_IR_Grenade", 5];
	[boat, "CUP_arifle_AK74M", "", "", 6, true] call PHT6V_fnc_addMag;
	[boat, "CUP_arifle_AS_VAL", "", "", 6, true] call PHT6V_fnc_addMag;
	[boat, "CUP_arifle_M4A1", "", "Stanag", 12, true] call PHT6V_fnc_addMag;
	[boat, "CUP_smg_bizon", "", "", 6, true] call PHT6V_fnc_addMag;
	[boat, "CUP_hgun_PB6P9_snds", "", "", 24, true] call PHT6V_fnc_addMag;
	boat addMagazineCargoGlobal ["SmokeShell", 10];
	boat addMagazineCargoGlobal ["SmokeShell", 10];
	boat addMagazineCargoGlobal ["DemoCharge_Remote_Mag", 5];
	[boat, "ACE_epinephrine", 10, "", true] call PHT6V_fnc_addItem;
	[boat, "ACE_fieldDressing", 10, "FirstAidKit", true] call PHT6V_fnc_addItem;
	[boat, "ACE_morphine", 10, "", true] call PHT6V_fnc_addItem;
	[boat, "ACE_personalAidKit", 10, "Medikit", true] call PHT6V_fnc_addItem;
	[boat, "ACE_tourniquet", 10, "", true] call PHT6V_fnc_addItem;
};
