WORLD_SIZE = get_world_size()
CURRENT_POSITION = {"x":get_pos_x(), "y":get_pos_y()}

LEFT_OF = {North:West,East:North,South:East,West:South}
RIGHT_OF = {North:East,East:South,South:West,West:North}
OPPOSITE_OF = {North:South,East:West,South:North,West:East}

ALWAYS_FERZILIZE = False
LOGGING_VERBOSE = False

MIN_ITEMS = 100

