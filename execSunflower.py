import constant
import go
import u

item_produced=Items.Power

def target(minimum_quantity):
	return minimum_quantity * 0.01
	
def start(minimum_quantity):
	timeStartedExec = get_time()
	quantityBeforeExec = num_items(item_produced)
	
	### Logs
	quick_print("------------------------")
	quick_print("::execSunflower started.")
	quick_print("------------------------")
	###

	clear()
	set_world_size(max_drones()-1)
	go.toStart()
	
	while num_items(item_produced) < minimum_quantity * 2 :
		flockSow()
		if isFieldReady() == True:
			flockPick()
		
	### Logs
	quick_print("Minimum power required reached in",u.formatTime(get_time()-timeStartedExec),".")
	quick_print("Current power:",num_items(item_produced),"(+",num_items(item_produced)-quantityBeforeExec,")")
	quick_print("------------------------")
	quick_print("::execSunflower stopped.")
	quick_print("------------------------")
	###
	
############################################################
	
import tile

### Plant Sunflower

def flockSow():
	drones = []
	
	change_hat(Hats.Traffic_Cone)
	go.toStart()
	
	for i in range(get_world_size()):
		drones.append(spawn_drone(sowRow))
		move(North)
	
	for drone in drones:
		wait_for(drone)
	
def sowRow():
	change_hat(Hats.Sunflower_Hat)
	for i in range(get_world_size() - 1):
		tile.sow(Entities.Sunflower)
		move(East)
	tile.sow(Entities.Sunflower)

### Test if field is fully planted

def isFieldReady():
	drones = []
	
	change_hat(Hats.Traffic_Cone)
	go.toStart()	
	
	for i in range(get_world_size()):
		drones.append(spawn_drone(isRowReady))
		move(North)
	
	for drone in drones:
		if wait_for(drone) == False:
			return False
	
	return True


def isRowReady():
	change_hat(Hats.Sunflower_Hat)	
	for i in range(get_world_size() - 1):
		
		if not get_entity_type() == Entities.Sunflower:
			return False
			
		while not can_harvest():
			pass
			
		move(East)
	return True

### When field ready, harvest

currentStage = 15

def flockPick():
	global currentStage
	drones = []
	
	change_hat(Hats.Traffic_Cone)
	
	while currentStage >= 7:
		go.toStart()
		
		for i in range(get_world_size()):
			drones.append(spawn_drone(pickRow))
			move(North)
		
		for drone in drones:
			wait_for(drone)

		currentStage-=1
	
	currentStage = 15
	
def pickRow():
	change_hat(Hats.Wizard_Hat)
	for i in range(get_world_size() - 1):
		if measure() == currentStage:
			tile.pick()
		move(East)
		
	if measure() == currentStage:
		tile.pick()