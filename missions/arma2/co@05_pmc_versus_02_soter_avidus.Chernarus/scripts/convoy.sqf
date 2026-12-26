/*
 * Convoy script by Siil, the Chedaki Solnichniy version: call it once per convoy.
 *
 * null = ["VEH_%1", "WP_%1", "VEH_1", "WP_1", "TARGET", 10] execVM "scripts\convoy.sqf";
 *
 *   VEH_%1, VEH_1   the vehicles and the first one, numbered front to back
 *   WP_%1, WP_1     the road markers and the first one, numbered without gaps
 *   TARGET          marker to attack at the end of the road. Optional.
 *   10              speed in m/s. Optional.
 *
 * Changes for these ports are marked "port:".
 * To see what each vehicle is doing: convoy_debug = true; in the debug console.
 */
if (!isServer) exitWith {};   // port:

_convoyarr = [];
_conwparr = [];

_speed = param [5, 10];   // port: was always 10
_target = param [4, ""];   // port:
_boost = 3;
_targetdist = 30;
_P=2;
_I=0.1;
// wpname%1 (in mission name each marker waypoint corresponding wpname1, wpname2, etc.
_templatewp = _this select 1;
// vehname%1 (in mission name each vehicle corresponding vehname1, vehname2, etc.
_templateveh = _this select 0;

_countwp = 0;
_countveh= 0;

// name of the first vehicle in the convoy
_objveh = _this select 2;
// name of the first WP
_objwp = _this select 3;

while { (markerType _objwp) != "" } do {
	_countwp = _countwp + 1;
	_objwp = (format [_templatewp, _countwp+1]);
};
//systemchat format ["countwp %1",_countwp];

// port: a vehicle that didn't appear this time leaves a gap in the numbers, so look past it
for "_i" from 1 to 20 do {
	if (_i > 1) then {_objveh = (format [_templateveh, _i]);};
	if (!isNil _objveh) then {_countveh = _i;};
};

//systemchat format ["countveh %1",_countveh];

for "_i" from 1 to _countveh do {
	_obj = missionNamespace getVariable [format [_templateveh, _i], objNull];
	if (alive driver _obj) then {   // port: only vehicles that are there and have a driver
		// port: whoever commands the vehicle (the gunner, if it has one) must lead the group, or it won't move
		_obj setVariable ["convoy_leader", leader group driver _obj];
		if (group effectiveCommander _obj == group driver _obj) then {(group driver _obj) selectLeader (effectiveCommander _obj);};
		driver _obj disableai "FSM";
		_obj setVariable ["forcedspeed", 0, false];
		_obj forcespeed 0;

		_convoyarr = _convoyarr + [_obj];
	};
};

for "_i" from 1 to _countwp do {
	_obj = (format [_templatewp, _i]);
	_conwparr = _conwparr + [getMarkerPos _obj];
	deleteMarker _obj;
};

sleep 1;

{_x setdriveonpath _conwparr} foreach _convoyarr;

// port: the convoy also stops at the end of the road, or if the lead is stuck for a minute and a half
if (_convoyarr isEqualTo [] or _conwparr isEqualTo []) exitWith {};
_lead = _convoyarr select 0;
_end = _conwparr select (count _conwparr - 1);
_lastpos = getPosATL _lead;
_lastmove = time;
_lastdebug = time;
_arrived = false;

while {({!alive _x or !canmove _x or damage _x >0.2 or !alive driver _x} count _convoyarr == 0) and !_arrived} do {
	{
		_veh_prime=_x;
		_newspeed =0;
		_adjdist = 0;

		_veharr = _convoyarr select {(_veh_prime getreldir _x)<90 or (_veh_prime getreldir _x)>270};
		_veharr=[_veharr - [_veh_prime], [], {_veh_prime distance _x }, "ASCEND"] call BIS_fnc_sortBy;


		if (count _veharr == 0) then {
			_newspeed = _speed;
			//systemchat format ["lead %1 veharr %2",typeof _veh_prime, _veharr];
		} else {
			_veh_front = _veharr select 0;
			_curspeed = _veh_prime getVariable "forcespeed";
			_adjdist = (_veh_prime distance _veh_front)+5;
			_newspeed = _speed - (_targetdist - _adjdist)/2;

			if (_newspeed > _speed+_boost) then {_newspeed = _speed+_boost;};
			if (_newspeed < 0) then {_newspeed = 0;};
			// port: stop 12 m (centre to centre) behind a vehicle that comes earlier in the convoy, or they ram each other
			if (_veh_prime distance _veh_front < 12 and (_convoyarr find _veh_front) < (_convoyarr find _veh_prime)) then {_newspeed = 0;};
		};

		driver _veh_prime forcespeed _newspeed;
		_veh_prime setVariable ["forcedspeed", _newspeed, false];

	sleep 0.1;
	
	} foreach _convoyarr;

	// port:
	if (_lead distance2D _lastpos > 10) then {_lastpos = getPosATL _lead; _lastmove = time;};
	_arrived = (_lead distance2D _end < 25) or (time - _lastmove > 90);
	if (missionNamespace getVariable ["convoy_debug", false] and time - _lastdebug > 5) then {
		_lastdebug = time;
		{
			systemChat format ["%1: told %2 km/h, doing %3 km/h, leader %4", _x, round (3.6 * (_x getVariable ["forcedspeed", 0])), round speed _x, assignedVehicleRole leader driver _x];
		} foreach _convoyarr;
	};
};

// port: also passes the marker to attack, and whether the convoy was hit on the way
_hit = {!alive _x or !canmove _x or damage _x >0.2 or !alive driver _x} count _convoyarr > 0;
if (missionNamespace getVariable ["convoy_debug", false]) then {systemChat format ["%1 convoy stopped, %2 m from the end, hit on the way: %3", _lead, round (_lead distance2D _end), _hit];};
{null = [_x, _target, _hit] execVM "scripts\ambushaction.sqf";} foreach _convoyarr;
ambushed = 1;
