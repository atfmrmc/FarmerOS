import constant
import u
import tile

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
				
			for j in range(constant.WORLD_SIZE * 100):
				spawnMaze()
				
def spawnMaze():
	if get_entity_type() != Entities.Hedge:	
		tile.pickAndSow(Entities.Bush)
		use_item(Items.Weird_Substance, constant.WORLD_SIZE)
		quick_print("New maze spawned...") 
		
def solve():
	change_hat(Hats.Gold_Hat)
	quick_print("Main drone started seeking...") 
	direction = North
	while  get_entity_type() != Entities.Treasure and get_entity_type() == Entities.Hedge:

			if move(direction):
				direction = constant.RIGHT_OF[direction]

			else:
				direction = constant.LEFT_OF[direction]
	if get_entity_type() == Entities.Treasure:
		quick_print("Main drone found the treasure!") 
		harvest()

def sendDroneLeft():
	change_hat(Hats.Purple_Hat)
	quick_print("Purple_Hat started seeking...")
	direction = North
	while True:
		while  get_entity_type() != Entities.Treasure:
			if move(direction):
				direction = constant.LEFT_OF[direction]
			else:
				direction = constant.RIGHT_OF[direction]
		quick_print("Purple_Hat found the treasure!") 
		harvest()

def sendDroneRight():
	change_hat(Hats.Green_Hat)
	quick_print("Green_Hat started seeking...")
	direction = North
	while True:
		while  get_entity_type() != Entities.Treasure:
			if move(direction):
				direction = constant.RIGHT_OF[direction]

			else:
				direction = constant.LEFT_OF[direction] 
		quick_print("Green_Hat found the treasure!")
		harvest()