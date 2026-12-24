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
		["Mission",
			"Perditus and Derelictus will eliminate the last of the Nekron Chelia fighters at their <marker name='obj1'>base</marker>, steal an AAF <marker name='obj3'>Zamak truck</marker> filled with explosives and deliver it <marker name='obj4'>north-east</marker>."],

		["Situation",
			"October 21st 2024: PMC Versus local high command (callsign 'Corona') has finally established a satellite link to Versus reconnaissance satellite Hannibal-6 at FOB Aurum. Corona has located the third and final <marker name='obj1'>base</marker> of the Nekron Chelia fighters and has tasked two five operator teams to eliminate the extremists. The <marker name='perditus_start'>point team</marker> (callsign 'Perditus') has been inserted north of the base and the <marker name='derelictus_start'>supporting team</marker> (callsign 'Derelictus') south of the base. Corona reminds the teams to not let any of the NC fighters escape as that would jeopardize Versus presence on Altis.<br/><br/>Corona has been monitoring AAF radio communication channels and learned that an AAF combat engineer team's <marker name='obj3'>temporary observation point</marker> east of the NC base contains plenty of explosives fit for future Versus operations on Altis. The combat engineers are observing the 14 wind turbines on the nearby hills and performing maintenance as needed. Corona has learned that disabling the <marker name='obj2'>key turbine</marker> west of the observation point will render the others unresponsive. This should be enough to cause the combat engineers leave the vicinity of their base and investigate even though it's night.<br/><br/>Versus operators must deliver the AAF <marker name='obj3'>Kamaz truck</marker> containing the explosives <marker name='obj4'>north-east</marker> of the observation point and leave the AO. Corona will provide intel by monitoring the situation via the satellite uplink and AAF radio channels. The Versus operators are equipped with the weapons stolen from the NC earlier this week, enjoy."],

		["Enemy",
			"Corona estimates that the Nekron Chelia fighters at the base are rather poorly armed and disorganized due to the fact that the extremists have no leader and have already lost some 70 percent of their fighters. Versus operators and the NC lack NV capabilities but the sky is clear and visibility good for a night time operation.<br/><br/>The AAF fighters at the observation point however are heavily armed, trained and organized and Derelictus and Perditus are to approach with extreme caution. Corona has also spotted movement near the small airstrip in the south-east. Thermals suggest several vehicles, most likely AAF. The reason for their presence remains unknown.<br/><br/>Perditus and Derelictus are equipped with all the explosives Versus has on Altis and Corona advises the operators to use them wisely and make the acquisition of the Zamak truck priority. Corona has already identified several potential targets all around Altis to help PMC Versus destabilize the Altian government and cause turmoil among the citizens."],

		["Callsigns",
			"Corona: local high command operating at FOB Aurum.<br/>Perditus: surgical element, based at FOB Cuprum.<br/>Derelictus: supporting element, based at FOB Ferrum."],

		["Additional",
			"PMC Versus uses FHQ Task Tracker to provide operators with briefings and tasks."],

		["Notes",
			"Original mission: pmcvcro_02_metamorphoses by Fuiba (Arma 3, Steam Workshop).<br/>CUP port by Phantom Six. Requires CBA_A3 and CUP Weapons; ACE3 optional."]


] call FHQ_fnc_ttAddBriefing;

[
	{true},
    	["task1", // Task name
		 "Eliminate all the Nekron Chelia fighters in the last <marker name='obj1'>base</marker>. Do not let anyone escape.", // Task Description
		 "Clear the base.", // Task title in briefing
		 "Clear the base.", // Waypoint text
		 getmarkerpos "obj1", // Optional: Position or object
		 "created", // Optional: Task State Status
		 "attack" // Optional: Task Type
        ],
    	["task2", // Task name
		 "Disable the <marker name='obj2'>key wind turbine</marker> to draw AAF forces away from the observation point.", // Task Description
		 "Disable the turbine (optional).", // Task title in briefing
		 "Disable the turbine (optional).", // Waypoint text
		 getmarkerpos "obj2", // Optional: Position or object
		 "created", // Optional: Task State Status
		 "destroy" // Optional: Task Type
        ],
    	["task3", // Task name
		 "Steal the <marker name='obj3'>ammo truck containing the explosives</marker> and deliver it <marker name='obj4'>north-east</marker>.", // Task Description
		 "Steal the ammo truck.", // Task title in briefing
		 "Steal the ammo truck.", // Waypoint text
		 getmarkerpos "obj3", // Optional: Position or object
		 "created", // Optional: Task State Status
		 "truck" // Optional: Task Type
        ]
] call FHQ_fnc_ttAddTasks;
