#define INTERNAL_FUNCTION(x)				\
	class x									\
	{										\
		description = "Internal Function";	\
	};

#define EXPORTED_FUNCTION(x,y)				\
	class x									\
	{										\
		description = y;					\
	};

class FHQ
{
	#include "fhq_ai.hpp"
	#include "fhq_misc.hpp"
	#include "fhq_tasktracker.hpp"
};

class PHT6V
{
	tag = "PHT6V";
	class versusPort
	{
		file = "functions\pht6v";
		class mag {};
		class addMag {};
		class addItem {};
		class crewVehicle {};
		class attachWaypoint {};
		class flyStart {};
		class sfx {};
		class tripFlare {};
	};
};
