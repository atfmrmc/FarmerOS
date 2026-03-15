import constant
import go

import execHay
import execWood
import execCarrot
import execPumpkin
import execMaze
import execSunflower
import execCactus
import execPolyculture
import execBones

clear()
go.toStart()

minimum_items = constant.MIN_ITEMS

itemPriority = [Items.Hay,Items.Wood,Items.Carrot,Items.Power,Items.Pumpkin,Items.Cactus,Items.Weird_Substance,Items.Gold,Items.Bone]

programs = {
Items.Hay:{"exec": execHay.start,"target": execHay.target},
Items.Wood:{"exec": execWood.start,"target": execWood.target},
Items.Carrot:{"exec": execCarrot.start,"target": execCarrot.target},
Items.Pumpkin:{"exec": execPumpkin.start,"target": execPumpkin.target},
Items.Gold:{"exec": execMaze.start,"target": execMaze.target},
Items.Power:{"exec": execSunflower.start,"target": execSunflower.target},
Items.Cactus:{"exec": execCactus.start,"target": execCactus.target},
Items.Weird_Substance:{"exec": execPolyculture.start,"target": execPolyculture.target},
Items.Bone:{"exec":execBones.start,"target":execBones.target}
}

quick_print("************************")
quick_print("Farmer OS started...")
quick_print("************************")
	
while True:		
	for i in itemPriority:
		while num_items(i) < programs[i]["target"](minimum_items):
			### Log
			quick_print(num_items(i) - programs[i]["target"](minimum_items),i,"missing.")
			quick_print("(Current:",num_items(i),", needed",programs[i]["target"](minimum_items),i,")")
			quick_print("Excuting program...")
			###
			programs[i]["exec"](programs[i]["target"](minimum_items))
			continue
		
	minimum_items *= 2
	
	###Log
	quick_print("Minimum items set to",minimum_items,".")
	###
