import sand3d as s3d

HALF_WIDTH = 40
HEIGHT = 30
WALL_THICKNESS = 2
INNER_HALF_WIDTH = HALF_WIDTH - WALL_THICKNESS
BOTTOM_THICKNESS = WALL_THICKNESS

tray = s3d.box("ShelledSquareBox", 2 * HALF_WIDTH, 2 * HALF_WIDTH, BOTTOM_THICKNESS)
tray = s3d.at(tray, z=0)
wall_height = HEIGHT - BOTTOM_THICKNESS
north = s3d.at(s3d.box("wall", 2 * HALF_WIDTH, WALL_THICKNESS, wall_height), y=HALF_WIDTH - WALL_THICKNESS / 2, z=BOTTOM_THICKNESS)
south = s3d.at(s3d.box("wall", 2 * HALF_WIDTH, WALL_THICKNESS, wall_height), y=-HALF_WIDTH + WALL_THICKNESS / 2, z=BOTTOM_THICKNESS)
east = s3d.at(s3d.box("wall", WALL_THICKNESS, 2 * INNER_HALF_WIDTH, wall_height), x=HALF_WIDTH - WALL_THICKNESS / 2, z=BOTTOM_THICKNESS)
west = s3d.at(s3d.box("wall", WALL_THICKNESS, 2 * INNER_HALF_WIDTH, wall_height), x=-HALF_WIDTH + WALL_THICKNESS / 2, z=BOTTOM_THICKNESS)
s3d.join(tray, north, south, east, west)