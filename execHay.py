import constant
import go
import u

def target(minimum_items):
	return minimum_items

def start(minimum_items):
	timeStartedExec = get_time()
	quantityBeforeExec = num_items(Items.Hay)
	
	### Logs
	quick_print("------------------------")
	quick_print("::execHay started.")
	quick_print("------------------------")
	###

	set_world_size(max_drones()-1)
	clear()
	go.toStart()
	
	while num_items(Items.Hay) < minimum_items:
		manageFlock()
		
	### Logs
	quick_print("Minimum hay required reached in",u.formatTime(get_time()-timeStartedExec),".")
	quick_print("Current hay:",num_items(Items.Hay),"(+",num_items(Items.Hay)-quantityBeforeExec,")")
	quick_print("------------------------")
	quick_print("::execHay stopped.")
	quick_print("------------------------")
	###
	
############################################################
	
import tile

def manageFlock():
	change_hat(Hats.Traffic_Cone)
	for i in range(get_world_size() - 1):
		spawn_drone(pickRow)
		move(North)
		
def pickRow():
	for i in range(get_world_size()):
		tile.pick()
		move(East)
			