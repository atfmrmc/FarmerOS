import u 
import crop
import soil

def tend():
	crop.pick()
	sow()
	
def sow():
	worldSize = range(get_world_size())
	soil.untill()
	
	if u.ifEven(get_pos_x()) == True:
		if u.ifEven(get_pos_y()) == True:
			plant(Entities.Tree)
	else:
		if u.ifEven(get_pos_y()) == False:
			plant(Entities.Tree)
			
			
