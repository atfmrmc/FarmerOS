import constant

guide = {
	Entities.Grass: {
		"Tilled": False
		},
	Entities.Bush: {
		"Tilled": False
		},
	Entities.Tree: {
		"Tilled": False
		},
	Entities.Carrot: {
		"Tilled": True
		},
	Entities.Pumpkin: {
		"Tilled": True
		},
	Entities.Sunflower: {
		"Tilled": True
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
	
def water():
	if get_water() < 0.1:
		while get_water() != 1 or num_items(Items.Water) != 0:
			use_item(Items.Water)
		
def fertilize():
	if num_items(Items.Fertilizer) != 0:
		use_item(Items.Fertilizer)
	
def sow(entity):
	tilled(guide[entity]["Tilled"])
	plant(entity)

def pickAndSow(entity):
	pick()
	sow(entity)
	
	if constant.ALWAYS_FERZILIZE == True:
		fertilize()

