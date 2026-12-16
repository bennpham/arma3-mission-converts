/*
 * PHT6V_fnc_addItem
 * Add an item that only exists with a mod (ACE3), with an optional vanilla
 * fallback when the mod isn't loaded. ACE items are gated on
 * isClass (configFile >> "CfgMods" >> "ace"), as in init.sqf.
 *
 * [target, item, count, fallback, cargo] call PHT6V_fnc_addItem
 *   fallback: class used if item doesn't exist ("" = add nothing). At most two
 *             fallback items are given to a unit.
 *   cargo:    true = add to a vehicle/box inventory (call on the server only)
 */
params ["_target", "_item", ["_count", 1], ["_fallback", ""], ["_cargo", false]];

private _exists = {
	isClass (configFile >> "CfgWeapons" >> _this) || {isClass (configFile >> "CfgMagazines" >> _this)}
};
private _cls = _item;
// ACE items only when ACE is loaded (same test as init.sqf)
private _aceItem = (toLower _item) find "ace_" == 0;
if ((_aceItem && {!isClass (configFile >> "CfgMods" >> "ace")}) || {!(_cls call _exists)}) then {
	_cls = _fallback;
	if (!_cargo) then {_count = _count min 2};
};
if (_cls == "" || {!(_cls call _exists)}) exitWith {};

private _isMag = isClass (configFile >> "CfgMagazines" >> _cls);
// binoculars (MX-2A, Rangefinder, ...) are weapons with their own slot
private _isBino = !_isMag && {getNumber (configFile >> "CfgWeapons" >> _cls >> "type") == 4096};
if (_cargo) then {
	switch (true) do {
		case _isMag: {_target addMagazineCargoGlobal [_cls, _count]};
		case _isBino: {_target addWeaponCargoGlobal [_cls, _count]};
		default {_target addItemCargoGlobal [_cls, _count]};
	};
} else {
	switch (true) do {
		case _isMag: {_target addMagazines [_cls, _count]};
		case _isBino: {_target addWeapon _cls};
		default {for "_i" from 1 to _count do {_target addItem _cls}};
	};
};
