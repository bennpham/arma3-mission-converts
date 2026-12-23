/*
 * PHT6V_fnc_crewVehicle
 * Arma 2 vehicles placed in a group always spawned fully crewed. The port
 * places one crewman (linked into the vehicle in Eden) and fills the other
 * crew seats here, joining them to the crewman's group so the group keeps
 * its waypoints. Optionally starts the vehicle flying.
 *
 * [crewman, vehicle, fly, altitude] call PHT6V_fnc_crewVehicle   (server)
 */
params ["_unit", "_veh", ["_fly", false], ["_alt", 100]];
if (!isServer) exitWith {};

[_unit, _veh, _fly, _alt] spawn {
	params ["_unit", "_veh", "_fly", "_alt"];
	sleep 0.1;
	if (isNull _veh || {!alive _veh}) exitWith {};
	private _grp = group _unit;
	if (vehicle _unit != _veh) then {
		if ((_veh emptyPositions "driver") > 0) then {_unit moveInDriver _veh} else {_unit moveInGunner _veh};
	};
	createVehicleCrew _veh;
	{
		if (group _x != _grp) then {[_x] joinSilent _grp};
	} forEach (crew _veh);

	if (_fly) then {[_veh, _alt] call PHT6V_fnc_flyStart};
};
