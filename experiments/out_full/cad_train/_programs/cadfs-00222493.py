import sand3d as s3d

BODY_WIDTH = 34.51
BODY_LENGTH = 55.76
BODY_DEPTH = 25.4
WALL_OFFSET = 3.14
INNER_Y_MIN = 3.28
INNER_Y_MAX = 52.63
HOLE_X = 16.97
HOLE_Z = 12.05
HOLE_RADIUS = 3.85
NOTCH_Y_MIN = 21.11
NOTCH_Y_MAX = 34.51
NOTCH_Z_MIN = 11.84

INNER_WIDTH = BODY_WIDTH - 2 * WALL_OFFSET
INNER_LENGTH = INNER_Y_MAX - INNER_Y_MIN
NOTCH_LENGTH = NOTCH_Y_MAX - NOTCH_Y_MIN
NOTCH_HEIGHT = BODY_DEPTH - NOTCH_Z_MIN

body = s3d.box("Body", BODY_WIDTH, BODY_LENGTH, BODY_DEPTH)
opening = s3d.at(s3d.box("Opening", INNER_WIDTH, INNER_LENGTH, BODY_DEPTH * 2), y=(INNER_Y_MIN + INNER_Y_MAX) / 2 - BODY_LENGTH / 2, z=-BODY_DEPTH / 2)
s3d.cut(body, opening)
hole_tool = s3d.at(s3d.cylinder("ThroughHole", HOLE_RADIUS * 2, BODY_LENGTH * 2), x=HOLE_X - BODY_WIDTH / 2, y=0, z=HOLE_Z)
hole_tool = s3d.transform(hole_tool, rx=90)
s3d.cut(body, hole_tool)
notch = s3d.at(s3d.box("SideNotches", BODY_WIDTH * 2, NOTCH_LENGTH, NOTCH_HEIGHT), y=(NOTCH_Y_MIN + NOTCH_Y_MAX) / 2 - BODY_LENGTH / 2, z=NOTCH_Z_MIN)
s3d.cut(body, notch)