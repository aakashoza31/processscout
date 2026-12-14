import sand3d as s3d

OUTER_LEFT = -460.51
OUTER_RIGHT = 453.89
OUTER_TOP = 101.73
OUTER_BOTTOM = -203.07
WALL_INSET = 19.05
WALL_HEIGHT = 76.2
FLOOR_THICKNESS = 12.7

WIDTH = OUTER_RIGHT - OUTER_LEFT
DEPTH = OUTER_TOP - OUTER_BOTTOM
WALL_RISE = WALL_HEIGHT - FLOOR_THICKNESS

floor = s3d.box("floor", WIDTH, DEPTH, FLOOR_THICKNESS)
wall_front = s3d.at(s3d.box("front wall", WIDTH, WALL_INSET, WALL_RISE), y=DEPTH / 2 - WALL_INSET / 2, z=FLOOR_THICKNESS)
wall_back = s3d.at(s3d.box("back wall", WIDTH, WALL_INSET, WALL_RISE), y=-DEPTH / 2 + WALL_INSET / 2, z=FLOOR_THICKNESS)
wall_left = s3d.at(s3d.box("left wall", WALL_INSET, DEPTH - 2 * WALL_INSET, WALL_RISE), x=-WIDTH / 2 + WALL_INSET / 2, z=FLOOR_THICKNESS)
wall_right = s3d.at(s3d.box("right wall", WALL_INSET, DEPTH - 2 * WALL_INSET, WALL_RISE), x=WIDTH / 2 - WALL_INSET / 2, z=FLOOR_THICKNESS)
s3d.join(floor, wall_front, wall_back, wall_left, wall_right)