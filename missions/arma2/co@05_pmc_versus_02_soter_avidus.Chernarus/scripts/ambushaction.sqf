/*
 * What a convoy vehicle and its group do when the convoy is hit or reaches the end of its road.
 * By Siil, as used in La Passante; changed to attack a marker afterwards.
 * Called by convoy.sqf: [vehicle, marker to attack or "", hit on the way] execVM "scripts\ambushaction.sqf";
 *
 * ambush_type:  "truck"  everyone gets out
 *               "apc"    the passengers get out, the vehicle fights on
 *               "tank"   nobody gets out
 */
params ["_vehicle", ["_target", ""], ["_ambushed", true]];

private _crew = (crew _vehicle) select {alive _x};
private _grp = group (_crew param [0, objNull]);
private _ambushtype = _vehicle getVariable ["ambush_type", "tank"];

_vehicle forceSpeed 0;
driver _vehicle forceSpeed 0;
doStop _vehicle;
driver _vehicle enableAI "FSM";
if (isNull _grp) exitWith {};
_grp setBehaviour "COMBAT";

// Hit on the way: fight here first
if (_ambushed) then {
	private _wp = _grp addWaypoint [getPos leader _grp, 5];
	_wp setWaypointType "SAD";
	_grp setCurrentWaypoint _wp;
};

sleep 2;

private _troops = switch (_ambushtype) do {
	case "truck": {_crew};
	case "apc": {((fullCrew _vehicle) select {(_x select 1) == "cargo" || {_x select 4}}) apply {_x select 0}};
	default {[]};
};
{
	[_x] orderGetIn false;
	[_x] allowGetIn false;
	unassignVehicle _x;
	moveOut _x;
	sleep 0.2;
} forEach (_troops select {alive _x});

// the driver led the truck; on foot the squad gets its own leader back
private _leader = _vehicle getVariable ["convoy_leader", objNull];
if (_ambushtype == "truck" && {alive _leader} && {group _leader == _grp}) then {_grp selectLeader _leader};

if (_ambushtype != "truck") then {
	sleep (10 + random 10);
	_vehicle forceSpeed -1;
	driver _vehicle forceSpeed -1;
};

if (isNull _grp) exitWith {};
(units _grp) doFollow (leader _grp);  // ends the doStop

if (_target != "") then {
	private _wp = _grp addWaypoint [getMarkerPos _target, 25];
	_wp setWaypointType "SAD";
	_wp setWaypointBehaviour "AWARE";
	_wp setWaypointCombatMode "RED";
	if (!_ambushed) then {_grp setCurrentWaypoint _wp};

	private _guard = _grp addWaypoint [getMarkerPos _target, 25];
	_guard setWaypointType "GUARD";
};
