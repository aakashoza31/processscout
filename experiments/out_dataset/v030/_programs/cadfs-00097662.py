import sand3d as s3d

PLATE_WIDTH = 30.0
PLATE_Y_MIN = -20.0
PLATE_Y_MAX = 35.0
PLATE_LENGTH = PLATE_Y_MAX - PLATE_Y_MIN
PLATE_THICKNESS = 1.5
WALL_THICKNESS = 1.5
WALL_HEIGHT = 10.0
WALL_TOP = PLATE_THICKNESS + WALL_HEIGHT
LARGE_HOLE_RADIUS = 6.0
LARGE_HOLE_RADIUS_LEFT = 6.25
SMALL_HOLE_RADIUS = 1.0

plate = s3d.at(s3d.box("bracket", PLATE_WIDTH, PLATE_LENGTH, PLATE_THICKNESS), y=0)
s3d.hole(plate, 2 * LARGE_HOLE_RADIUS_LEFT, on=(-8.0, 0.0), depth=PLATE_THICKNESS)
s3d.hole(plate, 2 * LARGE_HOLE_RADIUS, on=(0.0, 18.0), depth=PLATE_THICKNESS)
s3d.hole(plate, 2 * LARGE_HOLE_RADIUS, on=(0.0, -18.0), depth=PLATE_THICKNESS)
s3d.hole(plate, 2 * SMALL_HOLE_RADIUS, on=(-8.0, -10.5), depth=PLATE_THICKNESS)
s3d.hole(plate, 2 * SMALL_HOLE_RADIUS, on=(13.0, -10.5), depth=PLATE_THICKNESS)
s3d.hole(plate, 2 * SMALL_HOLE_RADIUS, on=(-8.0, 10.5), depth=PLATE_THICKNESS)
s3d.hole(plate, 2 * SMALL_HOLE_RADIUS, on=(13.0, 10.5), depth=PLATE_THICKNESS)
front_wall = s3d.at(s3d.box("front wall", PLATE_WIDTH, WALL_THICKNESS, WALL_HEIGHT), y=-26.75, z=PLATE_THICKNESS)
back_wall = s3d.at(s3d.box("back wall", PLATE_WIDTH, WALL_THICKNESS, WALL_HEIGHT), y=26.75, z=PLATE_THICKNESS)
s3d.join(plate, front_wall, back_wall)