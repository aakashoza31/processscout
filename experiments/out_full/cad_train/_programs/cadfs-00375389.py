import sand3d as s3d

HALF_WIDTH = 12.7
HALF_HEIGHT = 12.7
DEPTH = 12.7
ENGRAVE_DEPTH = 0.8
MAGGIE_X = -6.77
MAGGIE_Y = 8.4
MAGGIE_SIZE = 2.41
AWESOME_X = -8.22
AWESOME_Y = -11.3
AWESOME_SIZE = 2.34
INITIAL_X = -5.95
INITIAL_Y = -5.24
INITIAL_SIZE = 9.23

block = s3d.box("Engraved text block", 2 * HALF_WIDTH, 2 * HALF_HEIGHT, DEPTH)
s3d.pocket(block, s3d.text("MAGGIE", MAGGIE_SIZE), depth=ENGRAVE_DEPTH, on=block.face("top").move(x=MAGGIE_X, y=MAGGIE_Y))
s3d.pocket(block, s3d.text("AWESOME", AWESOME_SIZE), depth=ENGRAVE_DEPTH, on=block.face("top").move(x=AWESOME_X, y=AWESOME_Y))
s3d.pocket(block, s3d.text("M", INITIAL_SIZE), depth=ENGRAVE_DEPTH, on=block.face("top").move(x=INITIAL_X, y=INITIAL_Y))