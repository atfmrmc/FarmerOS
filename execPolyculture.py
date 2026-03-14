import constant
import u
import go
import tile

clear()
change_hat(Hats.Green_Hat)

while True:
	startingPosition = u.getCurrentPosition()
	companion = get_companion()

	go.to(u.formatXY(companion[1]))
	tile.pickAndSow(companion[0])