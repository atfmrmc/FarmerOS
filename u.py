def isEven(n):
	if n % 2 == 0:
		return True
	else:
		return False

def formatXY(xy):
	return {"x":xy[0],"y":xy[1]}
	
def formatTime(time):
	d,h,m,s,mm = 0,0,0,0,0
	
	mm = ((time % 1) * 1000) // 1
	if time >= 1:
		s = (time % 60) // 1
		if time >= 60:
			m  = ((time / 60) % 60) // 1
			if time >= 3600:
				h = ((time / 3600) % 24) // 1
				if time >= 86400:
					d  = (time / 86400) // 1
					
	return str(d)+"d "+str(h)+"h "+str(m)+"m "+str(s)+"s "+str(mm)+"mm"
	
def getCurrentPosition():
	return formatXY([get_pos_x(), get_pos_y()])