import sand3d as s3d

HALF_LENGTH = 53.04
HALF_WIDTH = 10.78
CUT_START_X = 21.46
CUT_START_Y = 3.04
DEPTH = 50.0
OFFSET = 25.4
CUT_HEIGHT = DEPTH - OFFSET

body = s3d.box("Stepped solid", 2 * HALF_LENGTH, 2 * HALF_WIDTH, DEPTH)
cutter = s3d.at(s3d.box("Corner recess tool", HALF_LENGTH - CUT_START_X, HALF_WIDTH - CUT_START_Y, CUT_HEIGHT), x=(HALF_LENGTH + CUT_START_X) / 2, y=(HALF_WIDTH + CUT_START_Y) / 2, z=OFFSET)
s3d.cut(body, cutter)