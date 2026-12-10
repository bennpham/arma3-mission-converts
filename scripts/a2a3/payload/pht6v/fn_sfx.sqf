/*
 * PHT6V_fnc_sfx
 * Stand-in for Arma 2 trigger sound effects with vanilla Arma 3 sounds,
 * played with playSound3D (global) from the server.
 *
 * [kind, source, loop] call PHT6V_fnc_sfx          (server; spawns)
 *   kind:   "alarm" | "radio" | "owl" | "pain"
 *   source: object or trigger the sound comes from
 *   loop:   true = repeat while the trigger stays active (A2 "detector"
 *           sounds), up to 3 minutes; false = play once
 *
 * ["kind"] call PHT6V_fnc_sfx  with no source just returns the resolved
 * sound file ("" if none), e.g. for the class check.
 *
 * Each kind lists candidates, first found wins:
 *   ["file", path]            a sound file (checked with fileExists)
 *   ["music", CfgMusic class] the track's file
 *   ["search", keyword]       first CfgSounds class whose name has keyword
 */
params ["_kind", ["_source", objNull], ["_loop", false]];

private _cacheVar = "PHT6V_sfx_" + _kind;
private _path = missionNamespace getVariable _cacheVar;
if (isNil "_path") then {
	private _candidates = switch (_kind) do {
		case "alarm": {[
			["file", "A3\Sounds_F\sfx\alarm_independent.wss"],
			["file", "A3\Sounds_F\sfx\alarm_opfor.wss"],
			["file", "A3\Sounds_F\sfx\alarm_blufor.wss"],
			["search", "alarm"], ["search", "siren"]
		]};
		case "radio": {[
			["music", "AmbientTrack01_F"], ["music", "AmbientTrack01a_F"],
			["music", "LeadTrack01_F"], ["music", "BackgroundTrack01_F"]
		]};
		case "owl": {[["search", "owl"]]};
		case "pain": {[["search", "scream"], ["search", "pain"], ["search", "moan"], ["search", "injured"]]};
		default {[]};
	};
	private _toFile = {
		// config sound paths may start with "\" or "@" and may lack an extension
		params ["_p"];
		if (_p select [0, 1] in ["\", "@"]) then {_p = _p select [1]};
		if (fileExists _p) exitWith {_p};
		private _hit = "";
		{
			if (fileExists (_p + _x)) exitWith {_hit = _p + _x};
		} forEach [".wss", ".ogg", ".wav"];
		_hit
	};
	_path = "";
	{
		_x params ["_type", "_value"];
		private _found = switch (_type) do {
			case "file": {if (fileExists _value) then {_value} else {""}};
			case "music": {
				private _snd = getArray (configFile >> "CfgMusic" >> _value >> "sound");
				if (count _snd > 0) then {[_snd select 0] call _toFile} else {""}
			};
			case "search": {
				private _hit = "";
				{
					if ((toLower configName _x) find _value >= 0) then {
						private _snd = getArray (_x >> "sound");
						if (count _snd > 0 && {(_snd select 0) isEqualType ""}) then {
							_hit = [_snd select 0] call _toFile;
						};
					};
					if (_hit != "") exitWith {};
				} forEach ("true" configClasses (configFile >> "CfgSounds"));
				_hit
			};
			default {""};
		};
		if (_found != "") exitWith {_path = _found};
	} forEach _candidates;
	missionNamespace setVariable [_cacheVar, _path];
	diag_log format ["PHT6V_fnc_sfx: %1 -> %2", _kind, if (_path == "") then {"(none found)"} else {_path}];
};

if (isNull _source || {!isServer} || {_path == ""}) exitWith {_path};

[_path, _source, _loop] spawn {
	params ["_path", "_source", "_loop"];
	private _end = time + 180;
	while {true} do {
		playSound3D [_path, objNull, false, getPosASL _source, 5, 1, 600];
		if (!_loop) exitWith {};
		sleep 6;
		if (time > _end || {isNull _source} || {(_source isKindOf "EmptyDetector") && {!triggerActivated _source}}) exitWith {};
	};
};
_path
