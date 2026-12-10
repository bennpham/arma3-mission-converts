/*
 * PHT6V_fnc_mag
 * Pick a magazine class for a weapon from its own config, so the mission
 * never hard-codes a magazine name that might not exist.
 *
 * [weapon, muzzle, hint] call PHT6V_fnc_mag  ->  magazine class or ""
 *   weapon: CfgWeapons class (a CUP/A3 weapon)
 *   muzzle: ""   = the weapon's own magazines
 *           "GL" = the first secondary muzzle (grenade launcher)
 *   hint:   optional case-insensitive part of the magazine name ("smoke",
 *           "red", "buck", "200"...). Falls back to the first magazine.
 */
params ["_weapon", ["_muzzle", ""], ["_hint", ""]];

private _cfg = configFile >> "CfgWeapons" >> _weapon;
if (!isClass _cfg) exitWith {""};

if (_muzzle != "") then {
	private _muzzles = (getArray (_cfg >> "muzzles")) select {!(toLower _x in ["this", "safe"])};
	_cfg = if (_muzzles isEqualTo []) then {configNull} else {_cfg >> (_muzzles select 0)};
};
if (isNull _cfg) exitWith {""};

private _mags = +(getArray (_cfg >> "magazines"));
{
	private _well = configFile >> "CfgMagazineWells" >> _x;
	{ _mags append (getArray _x) } forEach configProperties [_well, "isArray _x", true];
} forEach (getArray (_cfg >> "magazineWell"));

_mags = _mags select {
	private _m = configFile >> "CfgMagazines" >> _x;
	isClass _m && {getNumber (_m >> "scope") >= 2}
};
if (_mags isEqualTo []) exitWith {""};

if (_hint != "") then {
	private _h = toLower _hint;
	private _match = _mags select {(toLower _x) find _h >= 0};
	if !(_match isEqualTo []) then {_mags = _match};
};
_mags select 0
