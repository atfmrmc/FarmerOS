import constant
import u

moves = []
movesTotal = 0
# Start value is 1, since starting position counts
movesLast = 1

# Moves to specific position
def to(goal):
	current = u.getCurrentPosition()
	
	if goal["y"] > current["y"]:
		for i in range(goal["y"] - current["y"]):
			move(North)
			
	if goal["y"] < current["y"]:
		for i in range(current["y"] - goal["y"]):
			move(South)
			
	if goal["x"] > current["x"]:
		for i in range(goal["x"] - current["x"]):
			move(East)
			
	if goal["x"] < current["x"]:
		for i in range(current["x"] - goal["x"]):
			move(West)

# Moves to 0,0
def toStart():
	to(u.formatXY([0,0]))
	
def toNextTile():
	global movesLast
	direction = North

	if movesLast == constant.WORLD_SIZE:
		move(constant.RIGHT_OF[direction])
		movesLast = 0
		
	move(direction)
	movesLast += 1
	
######################
### ZIGZAG PATTERN ###
######################
# Creates an array with steps to move back and fowards
def createPath():
	global moves
	global movesTotal
	worldSize = get_world_size()
	
	for i in range(2) :
		for j in range(worldSize - 1) :
			if u.ifEven(i):
				moves.append(North)
			else:
				moves.append(South)
		moves.append(East)
	
	movesTotal = len(moves)

# Moves to next step in queue of "moves" 
def toNextTileZ():
	global movesLast
	
	if moves.len() == 0:
		createPath()
	
	if movesLast >= movesTotal:
		movesLast = 0
	
	move(moves[movesLast])
	movesLast += 1

def formatXY(XY):
	if XY["x"] and XY["y"]:
		return XY
	print(XY)