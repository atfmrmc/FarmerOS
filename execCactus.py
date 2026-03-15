import constant
import go
import u

item_produced=Items.Cactus
plant_produced=Entities.Cactus

def target(minimum_quantity):
	return minimum_quantity
	
def start(minimum_quantity):
	timeStartedExec = get_time()
	quantityBeforeExec = num_items(item_produced)
	
	### Logs
	quick_print("------------------------")
	quick_print("::exeCactus started.")
	quick_print("------------------------")
	###

	set_world_size(max_drones()-1)
	clear()
	go.toStart()
	
	while num_items(item_produced) < minimum_quantity:
		deployFlock()
		deploySort()
		
	### Logs
	quick_print("Minimum cactus required reached in",u.formatTime(get_time()-timeStartedExec),".")
	quick_print("Current cactus:",num_items(item_produced),"(+",num_items(item_produced)-quantityBeforeExec,")")
	quick_print("------------------------")
	quick_print("::exeCactus stopped.")
	quick_print("------------------------")
	###
	
############################################################
	
import tile

### Plant Cactus

def deployFlock():
	drones = []
	
	change_hat(Hats.Traffic_Cone)
	go.toStart()
	
	for i in range(get_world_size()):
		drones.append(spawn_drone(sowRow))
		move(North)
		
	for drone in drones:
		wait_for(drone)
	
def sowRow():
	change_hat(Hats.Green_Hat)
	for i in range(get_world_size()):
		tile.sow(plant_produced)

		if get_pos_x() < get_world_size() - 1:
			move(East)

deployDirection = North
sortersDirection = East

def deploySort():
	global deployDirection
	global sortersDirection
	
	change_hat(Hats.Traffic_Cone)
	go.toStart()
	
	
	c = 0
	verifySort = 0
	while True:	
		drones = []
		
		if u.isEven(c):
			deployDirection = North
			sortersDirection = East
		else: 
			deployDirection = constant.RIGHT_OF[deployDirection]
			sortersDirection = constant.LEFT_OF[sortersDirection]
		
		for i in range(get_world_size()):
			drones.append(spawn_drone(sortRow))
			move(deployDirection)
		
		fieldSorted = True
		for drone in drones:
			if wait_for(drone) == False:
				fieldSorted = False
		
		if fieldSorted:
			verifySort += 1
			if verifySort == 2:
				break
		else:
			verifySort = 0
			
		c+=1
	
	harvest()
	return
		
def sortRow():
	change_hat(Hats.Green_Hat)
	last_tile = measure()
	sorted = True
	
	for i in range(get_world_size() - 1):
		move(sortersDirection)
		
		if measure() < last_tile:
			sorted = False
			swap(constant.OPPOSITE_OF[sortersDirection])
		
		last_tile = measure()

	return sorted