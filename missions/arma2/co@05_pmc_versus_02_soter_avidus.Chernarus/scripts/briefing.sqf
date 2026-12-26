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
			"June 14th 1998: due to the recent successes of private military company Versus The Chernarussian Movement of the Red Star (ChDKZ) commander-in-chief Dimitrios Olezka Smirnov has tasked Versus to extract ChDKZ high ranking officer <marker name='obj2'>Abram Ivanov</marker> from the village of Tulga. Tulga has eluded occupation by the NATO forces in Chernarus but intel indicates that both US and UK forces have learned the whereabouts of the said officer. PMC Versus has been assigned to quickly make contact with Ivanov and extract him from Chernarus. Survival of Ivanov is essential to further ChDKZ resistance against the NATO forces and eventually the Chernarussion government. <br/> <br/> PMC Versus operators (callsign 'November') will be <marker name='start'>inserted</marker> to Chernarus via CRRC boat to avoid alerting the enemy that ChDKZ knows Ivanov's location has been compromised. operators will then move to the village of Tulga and make contact with Ivanov. Ivanov is imposing as a civilian but has already made preparations to counter the initial reaction force. To enable safe <marker name='obj3'>extraction</marker> by the newly purchased UH-1 helicopter (callsign 'Terminus One') Versus operators must <marker name='obj1'>ambush</marker> and destroy the quick reaction teams tasked by the NATO local command. The comission for these assigned tasks is $100 000. <br/> <br/> To avoid enemy suspicion of a third party involment and possible political tensions Versus operators have disguised themselves as ChDKZ guerillas. This will also ensure that ChDKZ fighters will not engage Versus personnel."],

		["Enemy",
			"The NATO forces in Chernarus are currently occupied in the north-west dealing with the last line of defence of the NAPA forces and are therefore unable to respond quickly to this low threat situation. However, there are two close proximity forward observation bases north and west of Tulga. These bases consist mainly of motorized infantry sections. Intel indicates that these bases are forming quick reactions teams to neutralize Ivanov. To enable safe extraction by helicopter (callsign 'Terminus One') these quick reaction teams must be neutralized. To annul their superior manpower Versus operators (callsign 'November') must ambush and destroy these forces with the help of Ivanov's equipment. <br/> <br/> Intel indicates that the NATO local command also tasked a second unit to help neutralize Ivanov. This unit is en route from the northern airport. Versus operators must complete assigned tasks before this force reaches Tulga since Versus does not have the capability to respond to armored threats. Since whole of Chernarus is occupied by NATO forces random patrols are to be expected especially near the coast."],

		["Mission",
			"<marker name='start'>November</marker> will make contact with <marker name='obj2'>the high value individual</marker> and ambush the <marker name='obj1'>two quick reaction teams</marker> prior to <marker name='obj3'>extraction</marker> by helicopter."],

		["Notes",
			"Original mission: co@05_ace_versus_soter_avidus.chernarus by Fuiba (Arma 2 + ACE2).<br/><br/>Arma 3 port by Phantom Six.<br/><br/>Requires CBA_A3 and CUP (Terrains, Units, Vehicles, Weapons); ACE3 optional.<br/><br/>Your squad's gear selection from the original lobby is in the ammo cache next to the squad leader.<br/><br/>Disclaimer: Sometimes QRF might get stuck due to Arma 3 AI driving issues."]


] call FHQ_fnc_ttAddBriefing;

[
	{true},
    	["task1", // Task name
		 "Ambush the quick reaction teams<br/><br/>Note: If some of the convoy don't show up, you may need Zeus to intervene to account for Arma 3 driving AI getting stuck.", // Task Description
		 "Ambush the quick reaction teams", // Task title in briefing
		 "Ambush the quick reaction teams", // Waypoint text
		 getmarkerpos "obj1", // Optional: Position or object
		 "created", // Optional: Task State Status
		 "attack" // Optional: Task Type
        ],
    	["task2", // Task name
		 "Secure the high value individual", // Task Description
		 "Secure the high value individual", // Task title in briefing
		 "Secure the high value individual", // Waypoint text
		 getmarkerpos "obj2", // Optional: Position or object
		 "created", // Optional: Task State Status
		 "meet" // Optional: Task Type
        ],
    	["task3", // Task name
		 "Extract by helicopter", // Task Description
		 "Extract by helicopter", // Task title in briefing
		 "Extract by helicopter", // Waypoint text
		 getmarkerpos "obj3", // Optional: Position or object
		 "created", // Optional: Task State Status
		 "exit" // Optional: Task Type
        ]
] call FHQ_fnc_ttAddTasks;
