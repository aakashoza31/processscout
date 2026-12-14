import sand3d as s3d

BODY_WIDTH = 20.0
BODY_LENGTH = 25.0
BODY_THICKNESS = 10.0
MAIN_HOLE_RADIUS = 8.4
MAIN_HOLE_CENTER_Y = -2.76
SPLIT_WIDTH = 1.0
SPLIT_Y0 = 5.62
SIDE_HOLE_RADIUS = 2.5
SIDE_HOLE_CENTER_Y = -8.54
SIDE_HOLE_CENTER_Z = 5.53

body = s3d.box("Body", BODY_WIDTH, BODY_LENGTH, BODY_THICKNESS)
s3d.hole(body, 2 * MAIN_HOLE_RADIUS, on=(0, MAIN_HOLE_CENTER_Y))
split_length = BODY_LENGTH / 2 - SPLIT_Y0
split = s3d.at(s3d.box("split", SPLIT_WIDTH, split_length, BODY_THICKNESS + 2), y=SPLIT_Y0 + split_length / 2, z=-1)
s3d.cut(body, split)
side_tool = s3d.at(s3d.cylinder("side hole tool", 2 * SIDE_HOLE_RADIUS, BODY_WIDTH + 10), x=0, y=SIDE_HOLE_CENTER_Y, z=SIDE_HOLE_CENTER_Z, ry=90)
s3d.cut(body, side_tool)