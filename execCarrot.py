import constant
import go
import u

item_produced=Items.Carrot

def target(minimum_items):
	return minimum_items


def start(minimum_quantity):
	timeStartedExec = get_time()
	quantityBeforeExec = num_items(item_produced)
	
	### Logs
	quick_print("------------------------")
	quick_print("::execCarrots started.")
	quick_print("------------------------")
	###

	set_world_size(max_drones()-1)
	clear()
	go.toStart()
	
	while num_items(item_produced) < minimum_quantity:
		deployFlock()
		
	### Logs
	quick_print("Minimum carrots required reached in",u.formatTime(get_time()-timeStartedExec),".")
	quick_print("Current carrot:",num_items(item_produced),"(+",num_items(item_produced)-quantityBeforeExec,")")
	quick_print("------------------------")
	quick_print("::execCarrots stopped.")
	quick_print("------------------------")
	###
	
############################################################
	
import tile

def deployFlock():
	change_hat(Hats.Traffic_Cone)
	for i in range(get_world_size() - 1):
		spawn_drone(pickRow)
		move(North)
		
def pickRow():
	change_hat(Hats.Carrot_Hat)
	for i in range(get_world_size() - 1):
		tile.pickAndSow(Entities.Carrot)
		move(East)
	tile.pickAndSow(Entities.Carrot)