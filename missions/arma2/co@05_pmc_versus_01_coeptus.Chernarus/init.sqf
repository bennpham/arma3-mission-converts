// Arma 2 mission flags: triggers compare these before they are set
if (isNil "independent_near") then {independent_near = 0;};
if (isNil "missionfailed") then {missionfailed = 0;};
if (isNil "VictoryCondition1") then {VictoryCondition1 = 0;};
if (isNil "VictoryCondition2") then {VictoryCondition2 = 0;};
if (isNil "VictoryCondition3") then {VictoryCondition3 = 0;};
if (isNil "VictoryCondition4") then {VictoryCondition4 = 0;};
// Copy from FHQ missions init.sqf
FHQ_allPlayableUnits = (if (isMultiplayer) then {playableUnits} else {switchableUnits});
FHQ_startingUnits = allUnits + vehicles + allUnitsUAV;

/* Filter out spectators and actual players, and player groups */
FHQ_playableUnits = [];
FHQ_playableGroups = [];
{
    if (side _x != sideLogic) then {
        FHQ_playableUnits pushBack _x;

        if (!((group _x) in FHQ_playableGroups)) then {
           FHQ_playableGroups pushBack (group _x);
        };
    };
} forEach FHQ_allPlayableUnits;

/* When players die, they will be able to see all units, not just
 * players and their own side
 */
{
//	_x setVariable ["WhitelistedSides", ["WEST", "EAST", "RESISTANCE", "CIVILIAN"]];
	_x setVariable ["AllowAI", true];
//	_x setVariable ["ShowControlsHelper", false];
	_x setVariable ["ShowFocusInfo", false];
} forEach FHQ_playableUnits;

publicVariable "FHQ_playableUnits";

//=============================================================================================

call compile preProcessFileLineNumbers "scripts\briefing.sqf";

// Adds extra ace equipments to player's uniforms or vests.
//	Example 1: ammobox1 addItemCargoGlobal ["ACE_bloodIV", 2];
//	Example 2: uniformContainer p1 addMagazineCargoGlobal ["ACE_M84", 6];
if (isServer && isClass (configFile >> "CfgMods" >> "ace")) then {
	{
		vestContainer _x addItemCargoGlobal ["ACE_EarPlugs", 1];
		vestContainer _x addItemCargoGlobal ["ACE_Clacker", 1];

		// Give medics medical supplies
		if (_x getUnitTrait "medic" == true) then {
			backpackContainer _x addItemCargoGlobal ["ACE_bloodIV", 3];
			backpackContainer _x addItemCargoGlobal ["ACE_salineIV", 3];
			backpackContainer _x addItemCargoGlobal ["ACE_bloodIV_500", 2];
			backpackContainer _x addItemCargoGlobal ["ACE_salineIV_500", 2];
			backpackContainer _x addItemCargoGlobal ["ACE_bloodIV_250", 3];
			backpackContainer _x addItemCargoGlobal ["ACE_salineIV_250", 3];
			backpackContainer _x addItemCargoGlobal ["ACE_epinephrine", 6];
			backpackContainer _x addItemCargoGlobal ["ACE_morphine", 8];
			backpackContainer _x addItemCargoGlobal ["ACE_tourniquet", 4];
			backpackContainer _x addItemCargoGlobal ["ACE_splint", 6];
		};

	} forEach FHQ_playableUnits;
};

// Initialize stuff for Zeus on server
if (isMultiplayer && isServer) then {
	{zeus_mod1 addCuratorEditableObjects [[_x],true]} forEach allUnits;
	{zeus_mod2 addCuratorEditableObjects [[_x],true]} forEach allUnits;
	{zeus_mod3 addCuratorEditableObjects [[_x],true]} forEach allUnits;
};

call compile preProcessFileLineNumbers "scripts\infotext.sqf";
