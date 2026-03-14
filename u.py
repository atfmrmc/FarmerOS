def isEven(n):
	if n % 2 == 0:
		return True
	else:
		return False

def formatXY(xy):
	return {"x":xy[0],"y":xy[1]}
	
def getCurrentPosition():
	return formatXY([get_pos_x(), get_pos_y()])