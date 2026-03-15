import constant
import go
import u

item_produced=Items.Pumpkin
plant_produced=Entities.Pumpkin

def target(minimum_quantity):
	return minimum_quantity
	
def start(minimum_quantity):
	timeStartedExec = get_time()
	quantityBeforeExec = num_items(item_produced)
	
	### Logs
	quick_print("------------------------")
	quick_print("::execPumpkin started.")
	quick_print("------------------------")
	###

	set_world_size(max_drones()-1)
	clear()
	go.toStart()
	
	while num_items(item_produced) < minimum_quantity:
		deployFlock()
		
	### Logs
	quick_print("Minimum pumpkins required reached in",u.formatTime(get_time()-timeStartedExec),".")
	quick_print("Current pumpkins:",num_items(item_produced),"(+",num_items(item_produced)-quantityBeforeExec,")")
	quick_print("------------------------")
	quick_print("::execPumpkin stopped.")
	quick_print("------------------------")
	###
	
############################################################
	
import tile

### Plant Sunflower

def deployFlock():
	drones = []
	
	change_hat(Hats.Traffic_Cone)
	go.toStart()
	
	for i in range(get_world_size()):
		drones.append(spawn_drone(sowRow))
		move(North)
	
	harvestReady = True
	for drone in drones:
		if wait_for(drone) == False:
			harvestReady = False
	
	if harvestReady:
		harvest()
	
def sowRow():
	change_hat(Hats.Pumpkin_Hat)
	
	rowReady = True
	for i in range(get_world_size()):
		
		if get_entity_type() != plant_produced:
			rowReady = False
			tile.sow(plant_produced)
		
		if get_pos_x() < get_world_size() - 1:
			move(East)
			
	return rowReady