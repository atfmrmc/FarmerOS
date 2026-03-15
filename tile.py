import constant

guide = {
	Entities.Grass: {
		"tilled": False,
		"water": False
		},
	Entities.Bush: {
		"tilled": False,
		"water": False
		},
	Entities.Tree: {
		"tilled": False,
		"water": True
		},
	Entities.Carrot: {
		"tilled": True,
		"water": True
		},
	Entities.Pumpkin: {
		"tilled": True,
		"water": True
		},
	Entities.Sunflower: {
		"tilled": True,
		"water": True
		},
	Entities.Cactus: {
		"tilled": True,
		"water": False
		},
	}
	
def pick():
	if can_harvest() and get_entity_type() != Entities.Dead_Pumpkin:
		harvest()

def tilled(required):
	groundType = get_ground_type()
	if required == True and groundType != Grounds.Soil:
		till()
	
	elif required == False and groundType == Grounds.Soil:
		till()
	
def water(required):
	if required and get_water() < 0.1:
		while get_water() <= 0.9 and num_items(Items.Water) != 0:
			use_item(Items.Water)
		
def fertilize():
	if num_items(Items.Fertilizer) != 0:
		use_item(Items.Fertilizer)
	
def sow(entity):
	tilled(guide[entity]["tilled"])
	plant(entity)
	water(guide[entity]["water"])

def pickAndSow(entity):
	pick()
	sow(entity)
	
	if constant.ALWAYS_FERZILIZE == True:
		fertilize()