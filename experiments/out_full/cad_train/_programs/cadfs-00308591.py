import sand3d as s3d

BASE_WIDTH = 47.0
BASE_LENGTH = 106.0
BASE_THICKNESS = 15.0
WALL_THICKNESS = 2.0
WALL_HEIGHT = 25.0
WALL_OFFSET_FROM_BASE_EDGE = 2.0
HOLE_DIAMETER = 5.5
COUNTERBORE_DIAMETER = 8.0
COUNTERBORE_DEPTH = 6.0

channel = s3d.box("Channel", BASE_WIDTH, BASE_LENGTH, BASE_THICKNESS)
left_x = -BASE_WIDTH / 2 + WALL_OFFSET_FROM_BASE_EDGE + WALL_THICKNESS / 2
right_x = BASE_WIDTH / 2 - WALL_OFFSET_FROM_BASE_EDGE - WALL_THICKNESS / 2
wall_z = BASE_THICKNESS
left_wall = s3d.at(s3d.box("Left wall", WALL_THICKNESS, BASE_LENGTH, WALL_HEIGHT), x=left_x, z=wall_z)
right_wall = s3d.at(s3d.box("Right wall", WALL_THICKNESS, BASE_LENGTH, WALL_HEIGHT), x=right_x, z=wall_z)
s3d.join(channel, left_wall, right_wall)
s3d.hole(channel, HOLE_DIAMETER, depth=BASE_THICKNESS, cbore=(COUNTERBORE_DIAMETER, COUNTERBORE_DEPTH), on=[(0, -38.0), (0, -18.0), (0, -8.0), (0, 12.0)])