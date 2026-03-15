import constant
import go
import u

def target(minimum_items):
	return minimum_items
	
def start(minimum_items):
	timeStartedExec = get_time()
	quantityBeforeExec = num_items(Items.Wood)
	
	### Logs
	quick_print("------------------------")
	quick_print("::execWood started.")
	quick_print("------------------------")
	###

	set_world_size(max_drones()-1)
	clear()
	go.toStart()
	
	while num_items(Items.Wood) < minimum_items:
		manageFlock()
		
	### Logs
	quick_print("Minimum wood required reached in",u.formatTime(get_time()-timeStartedExec),".")
	quick_print("Current wood:",num_items(Items.Wood),"(+",num_items(Items.Wood)-quantityBeforeExec,")")
	quick_print("------------------------")
	quick_print("::execWood stopped.")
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
	change_hat(Hats.Tree_Hat)
	for i in range(get_world_size()):
		if u.isEven(get_pos_x()) and u.isEven(get_pos_y()) or not u.isEven(get_pos_x()) and not u.isEven(get_pos_y()) :
			tile.pickAndSow(Entities.Tree)
		else:
			tile.pickAndSow(Entities.Bush)
		move(East)