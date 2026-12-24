/*
 * PHT6V_fnc_attachWaypoint
 * Arma 2 GETIN waypoints could be attached to a vehicle. Re-attach the
 * converted waypoint at mission start (server side), and let the group use
 * the vehicle.
 *
 * [group, waypointIndex, vehicle] call PHT6V_fnc_attachWaypoint
 */
params ["_grp", "_index", "_veh"];
if (!isServer) exitWith {};

[_grp, _index, _veh] spawn {
	params ["_grp", "_index", "_veh"];
	sleep 0.5;
	if (isNull _veh) exitWith {};
	_grp addVehicle _veh;
	if (_index < count (waypoints _grp)) then {
		[_grp, _index] waypointAttachVehicle _veh;
	};
};
