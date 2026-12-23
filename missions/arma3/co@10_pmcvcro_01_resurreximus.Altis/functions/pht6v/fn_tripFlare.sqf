/*
 * PHT6V_fnc_tripFlare
 * Stand-in for an ACE2 M49 trip flare (ACE3 has none): a white illumination
 * flare pops overhead when something walks through the trigger.
 *
 * [trigger] call PHT6V_fnc_tripFlare   (server)
 */
params ["_trigger"];
if (!isServer || {isNull _trigger}) exitWith {};

private _pos = getPosATL _trigger;
private _flare = "F_40mm_White" createVehicle [_pos select 0, _pos select 1, 120];
_flare setPosATL [_pos select 0, _pos select 1, 120];
_flare setVelocity [0, 0, -1];
