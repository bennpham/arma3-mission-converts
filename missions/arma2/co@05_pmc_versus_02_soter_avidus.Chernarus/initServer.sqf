// In case FHQ_playableUnits isn't init in time and cause script error
playerList = [];
if !(isNil "november1") then {playerList pushBack november1;};
if !(isNil "november3") then {playerList pushBack november3;};
if !(isNil "november2") then {playerList pushBack november2;};
if !(isNil "november5") then {playerList pushBack november5;};
if !(isNil "november4") then {playerList pushBack november4;};
publicVariable "playerList";

// Gear selection pool from the original description.ext
if (!isNil "ammocache") then {
	ammocache addWeaponCargoGlobal ["CUP_arifle_AK47", 2];
	ammocache addWeaponCargoGlobal ["CUP_arifle_AKMS", 1];
	ammocache addWeaponCargoGlobal ["CUP_arifle_AKM_GL", 1];
	ammocache addWeaponCargoGlobal ["CUP_srifle_LeeEnfield", 5];
	ammocache addWeaponCargoGlobal ["CUP_srifle_CZ550", 1];
	ammocache addWeaponCargoGlobal ["CUP_hgun_Colt1911", 4];
	ammocache addWeaponCargoGlobal ["Binocular", 2];
	[ammocache, "CUP_arifle_AK74M_GL", "GL", "smoke", 10, true] call PHT6V_fnc_addMag;
	[ammocache, "CUP_arifle_AK74M_GL", "GL", "", 10, true] call PHT6V_fnc_addMag;
	[ammocache, "CUP_arifle_AKM", "", "", 20, true] call PHT6V_fnc_addMag;
	[ammocache, "CUP_srifle_LeeEnfield", "", "", 10, true] call PHT6V_fnc_addMag;
	[ammocache, "CUP_srifle_CZ550", "", "", 10, true] call PHT6V_fnc_addMag;
	[ammocache, "CUP_hgun_Colt1911", "", "", 32, true] call PHT6V_fnc_addMag;
	ammocache addMagazineCargoGlobal ["SmokeShell", 5];
	[ammocache, "ACE_epinephrine", 10, "", true] call PHT6V_fnc_addItem;
	[ammocache, "ACE_fieldDressing", 10, "FirstAidKit", true] call PHT6V_fnc_addItem;
	[ammocache, "ACE_morphine", 10, "", true] call PHT6V_fnc_addItem;
	[ammocache, "ACE_personalAidKit", 10, "Medikit", true] call PHT6V_fnc_addItem;
	[ammocache, "ACE_tourniquet", 10, "", true] call PHT6V_fnc_addItem;
	[ammocache, "ACE_CableTie", 10, "", true] call PHT6V_fnc_addItem;
};
