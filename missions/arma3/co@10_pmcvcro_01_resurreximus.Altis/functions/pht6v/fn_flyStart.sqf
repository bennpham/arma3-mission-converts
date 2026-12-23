/*
 * PHT6V_fnc_flyStart
 * Arma 2 "Flying" special state for an aircraft whose crew is moved in by
 * init: lift it to altitude and get it moving once somebody is at the
 * controls.
 *
 * [vehicle, altitude] call PHT6V_fnc_flyStart   (server)
 */
params ["_veh", ["_alt", 100]];
if (!isServer) exitWith {};

[_veh, _alt] spawn {
	params ["_veh", "_alt"];
	// the pilot is moved in by his own init: give it a moment
	private _tries = 0;
	waitUntil {sleep 0.25; _tries = _tries + 1; isNull _veh || {!isNull driver _veh} || {_tries > 40}};
	if (isNull _veh || {!alive _veh} || {isNull driver _veh}) exitWith {};
	private _pos = getPosATL _veh;
	if ((_pos select 2) < 20) then {
		_veh setPosATL [_pos select 0, _pos select 1, _alt];
	};
	_veh engineOn true;
	_veh flyInHeight _alt;
	private _speed = if (_veh isKindOf "Plane") then {90} else {20};
	_veh setVelocityModelSpace [0, _speed, 0];
};
