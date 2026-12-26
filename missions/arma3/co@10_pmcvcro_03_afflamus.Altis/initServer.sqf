// In case FHQ_playableUnits isn't init in time and cause script error
playerList = [];
if !(isNil "perditus1") then {playerList pushBack perditus1;};
if !(isNil "perditus2") then {playerList pushBack perditus2;};
if !(isNil "perditus3") then {playerList pushBack perditus3;};
if !(isNil "perditus4") then {playerList pushBack perditus4;};
if !(isNil "perditus5") then {playerList pushBack perditus5;};
if !(isNil "derelictus1") then {playerList pushBack derelictus1;};
if !(isNil "derelictus2") then {playerList pushBack derelictus2;};
if !(isNil "derelictus3") then {playerList pushBack derelictus3;};
if !(isNil "derelictus4") then {playerList pushBack derelictus4;};
if !(isNil "derelictus5") then {playerList pushBack derelictus5;};
publicVariable "playerList";
