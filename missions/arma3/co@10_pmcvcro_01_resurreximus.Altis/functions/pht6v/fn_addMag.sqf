/*
 * PHT6V_fnc_addMag
 * Add magazines that fit a weapon, resolved from config (see PHT6V_fnc_mag).
 *
 * [target, weapon, muzzle, hint, count, cargo] call PHT6V_fnc_addMag
 *   target: unit, or a vehicle/box when cargo is true
 *   cargo:  true = addMagazineCargoGlobal (call on the server only)
 */
params ["_target", "_weapon", ["_muzzle", ""], ["_hint", ""], ["_count", 1], ["_cargo", false]];

private _mag = [_weapon, _muzzle, _hint] call PHT6V_fnc_mag;
if (_mag == "") exitWith {
	diag_log format ["PHT6V_fnc_addMag: no magazine for %1 / %2 / %3", _weapon, _muzzle, _hint];
};
if (_cargo) then {
	_target addMagazineCargoGlobal [_mag, _count];
} else {
	_target addMagazines [_mag, _count];
};
