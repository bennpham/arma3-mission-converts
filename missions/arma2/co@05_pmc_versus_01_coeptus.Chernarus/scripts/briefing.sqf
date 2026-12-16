_color = ["GUI", "BCG_RGB"] call BIS_fnc_displayColorGet;
_htmlcolor = _color call BIS_fnc_colorRGBAtoHTML;

#define __color_link(marker, text) "<font color='" + _htmlcolor + "'><marker name='" + marker + "'>" + text + "</marker></font>"
#define __color_text(text) "<font color='" + _htmlcolor + "'>" + text + "</font>"
#define __color_clink(colour, marker, text) "<font color='" + colour + "'><marker name='" + marker + "'>" + text + "</marker></font>"
#define __color_ctext(colour, text) "<font color='" + colour + "'>" + text + "</font>"

/* Briefing
 * The briefing can be defined by calling FHQ_TT_addBriefing.
 * The array is built like this.
 * The first element should be a filter (side, group, faction, or a piece of script)
 * This is followed by pairs of strings, a head line, and an actual text.
 * Briefings are added in the order in which they appear for any unit that matches
 * the last filter.
 */
[
	{true},
		["Situation",
			"June 5th 1998: two days ago the Chernarussian government officially surrendered to the NATO forces after seven months of intensive fighting. The Chernarussian Movement of the Red Star (ChDKZ) had been fighting both the Chernarussian Defence Force (CDF) and the NATO invaders. Now however, the ChDKZ has taken a keen interest and priority to drive the foreign invaders off Chernarus. While the main element of ChDKZ is fighting inland the ChDKZ commander-in-chief Dimitrios Olezka Smirnov has assigned a newly formed Belarussian private military company Versus team (callsign: 'November') to assist in eliminating a <marker name='obj2'>high value target</marker> in the small Skalisty island. Due to ChDKZ's recent financial problems Smirnov has been forced to hire less-than-ideal assistance to deal with its problems. <br/> <br/> The PMC in question has purchased an UH-1H helicopter (callsign 'Terminus One') with all of its money to ensure smooth completion of this mission. Versus has never operated in Chernarus but is eager to solidify business relations with Smirnov and the ChDKZ. Due to this new purchase Versus is not able to equip the operators with ideal weaponry. PMC Versus is hopeful to establish a long lasting business deal with the ChDKZ and gain additional funds. <br/> <br/> The comission for these assigned tasks is $70 000. To avoid enemy suspicion of a third party involment possible political tensions Versus operators have disguised themselves as ChDKZ guerillas. This will also ensure that ChDKZ fighters will not engage Versus personnel."],

		["Enemy",
			"The number and fighting quality of enemy fighters on Skalisty island is estimated to be low. The island functions as a HQ and reception for arriving NATO forces and therefore consist mainly of maintenance forces and light defences. Versus operators will use silenced weapons and the cover of darkness to surprise the enemy. The only way for enemy reinforcements to Skalisty island is via boat or helicopter although intel indicates that most of the NATO airforces are otherwise occupied in the main land. A <marker name='obj1'>unit of three boats</marker> has been tasked to carry reinforcements from <marker name='base1'>nearby garrison</marker> of US FORECON if necessary. <br/> <br/> Versus operators will be <marker name='start'>inserted</marker> in a CRRC boat in the cover of darkness. To enable the elimination of the <marker name='obj2'>high value target</marker> Versus operators (callsign: 'November') must first deny the enemy reinforcements by destroying the <marker name='obj1'>boats</marker>. After the elimination of the HVT Versus operators must enable their immediate extraction by destroying the enemy <marker name='obj3'>AA defences</marker>. The AA defences consist of a single M1097 Avenger weapon system. After all the objectives have been completed the operators are <marker name='obj4'>extracted</marker> by helicopter (callsign: 'Terminus One')."],

		["Mission",
			"<marker name='start'>November</marker> will locate and destroy <marker name='obj1'>three enemy boats</marker> prior to eliminating a <marker name='obj2'>High Value Target</marker> and destroying <marker name='obj3'>anti-air unit</marker> to enable extraction by <marker name='obj4'>helicopter</marker>."],

		["Notes",
			"Original mission: co@05_ace_versus_coeptus.chernarus by Fuiba (Arma 2 + ACE2).<br/><br/>Arma 3 port by Phantom Six.<br/><br/>Requires CBA_A3 and CUP (Terrains, Units, Vehicles, Weapons); ACE3 optional.<br/><br/>Your squad's gear selection from the original lobby is in the ammo cache inside boat."]


] call FHQ_fnc_ttAddBriefing;

[
	{true},
    	["task1", // Task name
		 "Destroy the boats", // Task Description
		 "Destroy the boats", // Task title in briefing
		 "Destroy the boats", // Waypoint text
		 getmarkerpos "obj1", // Optional: Position or object
		 "created", // Optional: Task State Status
		 "destroy" // Optional: Task Type
        ],
    	["task2", // Task name
		 "Eliminate the HVT", // Task Description
		 "Eliminate the HVT", // Task title in briefing
		 "Eliminate the HVT", // Waypoint text
		 getmarkerpos "obj2", // Optional: Position or object
		 "created", // Optional: Task State Status
		 "kill" // Optional: Task Type
        ],
    	["task3", // Task name
		 "Neutralise the AA unit", // Task Description
		 "Neutralise the AA unit", // Task title in briefing
		 "Neutralise the AA unit", // Waypoint text
		 getmarkerpos "obj3", // Optional: Position or object
		 "created", // Optional: Task State Status
		 "destroy" // Optional: Task Type
        ],
    	["task4", // Task name
		 "Extract by helicopter", // Task Description
		 "Extract by helicopter", // Task title in briefing
		 "Extract by helicopter", // Waypoint text
		 getmarkerpos "obj4", // Optional: Position or object
		 "created", // Optional: Task State Status
		 "exit" // Optional: Task Type
        ]
] call FHQ_fnc_ttAddTasks;
