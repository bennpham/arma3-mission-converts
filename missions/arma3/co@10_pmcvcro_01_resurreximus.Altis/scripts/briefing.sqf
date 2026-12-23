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
			"Perditus and Derelictus will eliminate the local extremist group <marker name='obj1'>courier</marker> and <marker name='obj2'>commander</marker>. Retrieve <marker name='obj3'>two Zamak ammo trucks</marker> from the extremist main base and <marker name='obj4'>two off-road vehicles</marker> from the local civilians. All vehicles are to be delivered to <marker name='fob_cuprum'>FOB Cuprum</marker>."],

		["Situation",
			"October 19th 2024: welcome to Greece, Private Military Company Versus. The reason behind Versus presence on Altis is a contract made with the Takistani militia group Al-Azif. The assignment is simple: PMC Versus is to establish a covert base on the island and use all means imaginable to destabilize the Altian government for the next eight months. To what end, the contract does not say. The commission for this whole operation is 4.2 million euros.<br/><br/>PMC Versus is doing good financially, but smuggling military equipment to Altis has been unsuccessful thus far because of the heavy presence of Altian Armed Forces (AAF) along the coast. PMC Versus high command, however, made a deal with an Altian extremist group, Nekron Chelia. The group saw Versus operators as an aid to their cause for 'freedom in Altis' and promised to supply Versus with weapons and equipment. After negotiating the co-operation details between Versus and Nekron Chelia, Versus local <marker name='fob_aurum'>high command</marker> on Altis (callsign 'Corona') has evaluated the group's methods unsatisfactory. The extremists are reluctant to use their weapons againts Altian citizens or the AAF forces and haven't delivered the weapons and explosives they promised. Instead, the Nekron Chelia courier has delived Versus <marker name='perditus_start'>operators</marker> (callsign 'Perditus') ancient pre-2000 weapons and not nearly enough ammunition.<br/><br/>Corona wants Versus operators to eliminate the whole Nekron Chelia organization structure and assume their identities. This way it will be difficult for the locals to suspect any third party involvement in what is to come. Corona has mobilized an additional Versus <marker name='derelictus_start'>team</marker> (callsign 'Derelictus') to help Perditus eliminate the weapon <marker name='obj1'>courier</marker> and the NC <marker name='obj2'>commander</marker>.<br/><br/>After that, the operators will attack the NC base and steal two <marker name='obj3'>ammo trucks</marker> which are believed to contain lots of weapons and equipment. Lastly, the operators will steal <marker name='obj4'>two off-road vehicles</marker> from the local civilians. Corona plans to attach weaponry on the platforms. All vehicles are to be delivered to the newly established <marker name='fob_cuprum'>FOB Cuprum</marker> which serves as a base to Perditus."],

		["Enemy",
			"Although the Nekron Chelia fighters are expecting to work alongside PMC Versus, an armed approach will most likely result in a firefight since Versus is not supposed to make contact with anyone else besides the courier. Corona estimates that the NC have about 20-30 fighters in total, not all of which are present in the AO.<br/><br/>Corona believes that the Nekron Chelia fighters have just received a shipment of weapons from Northern Africa. It is still unclear whether or not they have had time to familiarize themselves with the new weapons but Corona believes that most of the weapons and ammo are still in the trucks they were delivered in.<br/><br/>Intel indicates that the NC has three bases in the region. The main base with the ammo trucks is located <marker name='obj3'>here</marker> and an auxillary base with the commander <marker name='obj2'>here</marker>. The location of the third base is still unknown. All Versus personnel in the area have already changed uniforms to blend in with the NC and Corona reminds Perditus and Derelictus to double check their targets before engaging to avoid blue on blue fire.<br/><br/>The AAF military presence is concentrated around the gulf of Pyrgos and is not believed to be a problem. The civilians, however are likely to be armed and will not take lightly on fighters wearing NC uniforms."],

		["Callsigns",
			"Corona: local high command operating at FOB Aurum.<br/>Perditus: surgical element, based at FOB Cuprum.<br/>Derelictus: supporting element, based at FOB Ferrum."],

		["Additional",
			"PMC Versus uses FHQ Task Tracker to provide operators with briefings and tasks."],

		["Notes",
			"Original mission: pmcvcro_01_resurreximus by Fuiba (Arma 3, Steam Workshop).<br/>CUP port by Phantom Six. Requires CBA_A3 and CUP Weapons; ACE3 optional."]


] call FHQ_fnc_ttAddBriefing;

[
	{true},
    	["task1", // Task name
		 "Eliminate the <marker name='obj1'>courier</marker> leaving the meeting point.", // Task Description
		 "Eliminate the courier", // Task title in briefing
		 "courier", // Waypoint text
		 getmarkerpos "obj1", // Optional: Position or object
		 "created", // Optional: Task State Status
		 "kill" // Optional: Task Type
        ],
    	["task2", // Task name
		 "Eliminate the Nekron Chelia <marker name='obj2'>commander</marker>.", // Task Description
		 "Eliminate the commander", // Task title in briefing
		 "commander", // Waypoint text
		 getmarkerpos "obj2", // Optional: Position or object
		 "created", // Optional: Task State Status
		 "kill" // Optional: Task Type
        ],
    	["task3", // Task name
		 "Steal two <marker name='obj3'>ammo trucks</marker> from the Nekron Chelia base and deliver them to FOB Cuprum.", // Task Description
		 "Steal the ammo trucks", // Task title in briefing
		 "ammo trucks", // Waypoint text
		 getmarkerpos "obj3", // Optional: Position or object
		 "created", // Optional: Task State Status
		 "truck" // Optional: Task Type
        ],
    	["task4", // Task name
		 "Steal two <marker name='obj4'>off-roads</marker> from the locals and deliver them to FOB Cuprum.", // Task Description
		 "Steal the off-roads", // Task title in briefing
		 "Steal the off-roads", // Waypoint text
		 getmarkerpos "obj4", // Optional: Position or object
		 "created", // Optional: Task State Status
		 "car" // Optional: Task Type
        ]
] call FHQ_fnc_ttAddTasks;
