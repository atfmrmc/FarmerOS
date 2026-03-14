import constant
import u
import go
import tile

go.toStart()

def for_all(f):
	def row():
		for _ in range(get_world_size()):
			f()
			move(East)
		f()
	for _ in range(get_world_size()):
		if not spawn_drone(row):
			row()
		move(North)

for_all(harvest)