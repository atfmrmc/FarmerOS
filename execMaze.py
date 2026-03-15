import constant
import go
import u

def target(minimum_items):
	return minimum_items / 2

def start(minimum_items):
	timeStartedExec = get_time()
	goldBeforeExec = num_items(Items.Gold)
	
	### Logs
	quick_print("------------------------")
	quick_print("::execMaze started.")
	quick_print("------------------------")
	###

	set_world_size(0)
	clear()
	go.toStart()
	
	while num_items(Items.Gold) < minimum_items:
		timeStarted = get_time()
		goldBefore = num_items(Items.Gold)
		
		setup()
		solve()
		
		if constant.LOGGING_VERBOSE:
			### Logs
			quick_print("Maze solved in",get_time()-timeStarted,"with", num_drones(),"drones.")
			quick_print("Current gold:", num_items(Items.Gold),"(+",num_items(Items.Gold) -goldBefore,")")
			quick_print("------------------------")
			###

	### Logs
	quick_print("Minimum gold required reached in",u.formatTime(get_time()-timeStartedExec),".")
	quick_print("Current gold:",num_items(Items.Gold),"(+",num_items(Items.Gold)-goldBeforeExec,")")
	quick_print("------------------------")
	quick_print("::execMaze stopped.")
	quick_print("------------------------")
	###

####	

import tile

# Spawns a maze and drones if available
def setup():
	change_hat(Hats.Traffic_Cone)
	spawnMaze()	
	if num_drones() < max_drones():
		i = num_drones()
		for i in range(max_drones() - 1):
			if u.isEven(i):
				spawn_drone(sendDroneLeft)
			else:
				spawn_drone(sendDroneRight)
			
			# Wait for some time before spawning another drone
			#for j in range(get_world_size() * 100):
				#spawnMaze()

# Plants bush, then uses Weird_Substance enough times to spawn maze on entire map
def spawnMaze():
	if get_entity_type() != Entities.Hedge:	
		tile.pickAndSow(Entities.Bush)
		substance = get_world_size() * 2**(num_unlocked(Unlocks.Mazes) - 1)
		use_item(Items.Weird_Substance, substance)
		if constant.LOGGING_VERBOSE:
			quick_print("New maze spawned...") 

# Used by main drone there is a maze and max amount of drones
def solve():
	change_hat(Hats.Gold_Hat)
	if constant.LOGGING_VERBOSE:
		quick_print("Main drone started seeking...") 
	direction = North
	while  get_entity_type() != Entities.Treasure and get_entity_type() == Entities.Hedge:

			if move(direction):
				direction = constant.RIGHT_OF[direction]

			else:
				direction = constant.LEFT_OF[direction]
	if get_entity_type() == Entities.Treasure:
		if constant.LOGGING_VERBOSE:
			quick_print("Main drone found the treasure!") 
		harvest()

# Drone will keep going left
def sendDroneLeft():
	change_hat(Hats.Purple_Hat)
	if constant.LOGGING_VERBOSE:
		quick_print("Purple_Hat started seeking...")
	direction = North
	while True:
		while  get_entity_type() != Entities.Treasure:
			if move(direction):
				direction = constant.LEFT_OF[direction]
			else:
				direction = constant.RIGHT_OF[direction]
		if constant.LOGGING_VERBOSE:
			quick_print("Purple_Hat found the treasure!") 
		harvest()

# Drone will keep going right
def sendDroneRight():
	change_hat(Hats.Green_Hat)
	if constant.LOGGING_VERBOSE:
		quick_print("Green_Hat started seeking...")
	direction = North
	while True:
		while  get_entity_type() != Entities.Treasure:
			if move(direction):
				direction = constant.RIGHT_OF[direction]

			else:
				direction = constant.LEFT_OF[direction] 
		if constant.LOGGING_VERBOSE:
			quick_print("Green_Hat found the treasure!")
		harvest()