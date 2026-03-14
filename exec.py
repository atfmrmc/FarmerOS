import constant
import go

import execMaze

clear()

go.toStart()

minimum_items = constant.MIN_ITEMS

itemPriority = [Items.Gold]

programs = {Items.Gold:execMaze.start}

quick_print("************************")
quick_print("Farmer OS started...")
quick_print("************************")

while True:
	for i in itemPriority:
		while num_items(i) < minimum_items:
			programs[i](minimum_items)
			
	minimum_items *= 2
	quick_print("Minimum items set to",minimum_items,".")

