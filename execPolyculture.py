import constant
import go
import u

item_produced=Items.Weird_Substance
minimum_quantity = 1000000

def target(minimum_items):
	return 100000

def start(dontCare):
	timeStartedExec = get_time()
	quantityBeforeExec = num_items(item_produced)
	
	### Logs
	quick_print("------------------------")
	quick_print("::execPolyculture started.")
	quick_print("------------------------")
	###

	set_world_size(0)
	clear()
	go.toStart()
	
	while num_items(item_produced) < minimum_quantity:
		deployFlock()
		
	### Logs
	quick_print("Minimum weird substance required reached in",u.formatTime(get_time()-timeStartedExec),".")
	quick_print("Current weird substance:",num_items(item_produced),"(+",num_items(item_produced)-quantityBeforeExec,")")
	quick_print("------------------------")
	quick_print("::execPolyculture stopped.")
	quick_print("------------------------")
	###
	
############################################################
	
import tile

def deployFlock():
	change_hat(Hats.Traffic_Cone)
	go.toStart()
	for i in range(get_world_size() - 1):
		spawn_drone(sendDrone)
		move(North)
	fiendFriend()
		
def sendDrone():
	change_hat(Hats.Wizard_Hat)
	fiendFriend()
		
def fiendFriend():
	while num_items(item_produced) < minimum_quantity:
		startingPosition = u.getCurrentPosition()
		companion = get_companion()

		if companion:
			go.to(u.formatXY(companion[1]))
			tile.pickAndSow(companion[0])
			tile.fertilize()