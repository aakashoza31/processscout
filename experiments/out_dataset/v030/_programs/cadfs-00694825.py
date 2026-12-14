import sand3d as s3d

PART_WIDTH = 30.0
PART_HEIGHT = 30.0
WALL_THICKNESS = 4.0
HOLE_DIAMETER = 3.3
COUNTERSINK_DIAMETER = 6.72
COUNTERSINK_ANGLE = 90.0
HOLE_DEPTH = 40.0
HOLE_Y = 15.0
HOLE_Z = 15.0
BASE_HOLE_X = 15.0
BASE_HOLE_Y = 16.0
SIDE_HOLE_X = 16.0

bracket = s3d.box("corner_bracket", PART_WIDTH, PART_WIDTH, WALL_THICKNESS)
wall_x = s3d.at(s3d.box("wall_x", WALL_THICKNESS, PART_WIDTH, PART_HEIGHT), x=-PART_WIDTH / 2 + WALL_THICKNESS / 2)
wall_y = s3d.at(s3d.box("wall_y", PART_WIDTH, WALL_THICKNESS, PART_HEIGHT), y=-PART_WIDTH / 2 + WALL_THICKNESS / 2)
s3d.join(bracket, wall_x, wall_y)

x_face = s3d.Frame((-PART_WIDTH / 2, 0, HOLE_Z), normal=(-1, 0, 0), up=(0, 0, 1))
y_face = s3d.Frame((SIDE_HOLE_X - PART_WIDTH / 2, -PART_WIDTH / 2, HOLE_Z), normal=(0, -1, 0), up=(0, 0, 1))
base_face = s3d.Frame((BASE_HOLE_X - PART_WIDTH / 2, BASE_HOLE_Y - PART_WIDTH / 2, WALL_THICKNESS), normal=(0, 0, 1))
s3d.hole(bracket, HOLE_DIAMETER, depth=HOLE_DEPTH, on=x_face, csk=(COUNTERSINK_DIAMETER, COUNTERSINK_ANGLE))
s3d.hole(bracket, HOLE_DIAMETER, depth=HOLE_DEPTH, on=y_face, csk=(COUNTERSINK_DIAMETER, COUNTERSINK_ANGLE))
s3d.hole(bracket, HOLE_DIAMETER, depth=HOLE_DEPTH, on=base_face, csk=(COUNTERSINK_DIAMETER, COUNTERSINK_ANGLE))