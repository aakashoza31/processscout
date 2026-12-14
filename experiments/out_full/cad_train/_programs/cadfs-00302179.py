import sand3d as s3d

LEFT_X = -25.49
LEFT_WALL_WIDTH = 1.75
RIGHT_X = -21.49
OVERALL_WIDTH = RIGHT_X - LEFT_X
HEIGHT = 2.0
BASE_THICKNESS = 0.5
DEPTH = 1.75
WALL_THICKNESS = 0.5
HOLE_RADIUS = 0.397
HOLE_X = -24.73
HOLE_Z = 0.5
HOLE_Y = DEPTH / 2.0

X_CENTER = (LEFT_X + RIGHT_X) / 2.0
part = s3d.at(s3d.box("channel", OVERALL_WIDTH, DEPTH, BASE_THICKNESS), z=0)
left_wall = s3d.at(s3d.box("left wall", LEFT_WALL_WIDTH, DEPTH, HEIGHT), x=LEFT_X + LEFT_WALL_WIDTH / 2.0 - X_CENTER)
right_wall = s3d.at(s3d.box("right wall", WALL_THICKNESS, DEPTH, HEIGHT), x=RIGHT_X - WALL_THICKNESS / 2.0 - X_CENTER)
s3d.join(part, left_wall, right_wall)
hole_frame = s3d.Frame((RIGHT_X - WALL_THICKNESS - X_CENTER, 0, HOLE_Z), normal=(1, 0, 0), up=(0, 1, 0))
s3d.hole(part, 2 * HOLE_RADIUS, depth=WALL_THICKNESS, on=hole_frame)