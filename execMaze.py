import constant
import maze

def start(minimum_items):
		
	### Logs
	quick_print("------------------------")
	quick_print("::execMaze started.")
	quick_print("------------------------")
	###
	
	while num_items(Items.Gold) < minimum_items:
		timeStarted = get_time()
		goldBefore = num_items(Items.Gold)
		
		maze.setup()
		maze.solve()
		
		### Logs
		quick_print("Maze solved in",get_time()-timeStarted,"with", num_drones(),"drones.")
		quick_print("Current gold:", num_items(Items.Gold),"(+",num_items(Items.Gold) -goldBefore,")")
		quick_print("------------------------")
		###

	### Logs
	quick_print("------------------------")
	quick_print("::execMaze stopped.")
	quick_print("------------------------")
	###