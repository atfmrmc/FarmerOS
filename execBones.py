import constant
import go
import u

item_produced=Items.Bone

def target(minimum_quantity):
	return minimum_quantity
	
def start(minimum_quantity):
	timeStartedExec = get_time()
	quantityBeforeExec = num_items(item_produced)
	
	### Logs
	quick_print("------------------------")
	quick_print("::exeBones started.")
	quick_print("------------------------")
	###
	
	word_size = 4

	set_world_size(word_size)
	clear()
	go.toStart()
	
	while num_items(item_produced) < minimum_quantity:
		set_world_size(word_size)
		snake()
		word_size+=2
		
	### Logs
	quick_print("Minimum bones required reached in",u.formatTime(get_time()-timeStartedExec),".")
	quick_print("Current bones:",num_items(item_produced),"(+",num_items(item_produced)-quantityBeforeExec,")")
	quick_print("------------------------")
	quick_print("::exeBones stopped.")
	quick_print("------------------------")
	###
	
############################################################
	
import tile

def snake():
	
	go.toStart()
	change_hat(Hats.Dinosaur_Hat)
	
	max_snake = False
	direction = West
	while max_snake == False:
		x,y,max_range = get_pos_x(),get_pos_y(),get_world_size() - 1
		
		if y == max_range:
			direction = constant.RIGHT_OF[direction]

		if y == 1:
			if x != 0 and x != max_range:
				direction = constant.LEFT_OF[direction]
		
		if x == 0 and y == 0 or x == max_range and y == 0:
			direction = constant.RIGHT_OF[direction]
			
		if move(direction) == False:
			max_snake = True
			break
	
while True:
	start(99999999999999)
	