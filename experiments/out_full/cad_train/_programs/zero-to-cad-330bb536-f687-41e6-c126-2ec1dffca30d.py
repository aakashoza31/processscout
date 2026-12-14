import sand3d as s3d

BASE_WIDTH = 8
BASE_DEPTH = 8
BASE_HEIGHT = 8
BLOCK_WIDTH = 10
BLOCK_DEPTH = 10
BLOCK_HEIGHT = 8
BLOCK_X = 4
BLOCK_Y = 4
BLOCK_Z = 0

base = s3d.at(s3d.box("base", BASE_WIDTH, BASE_DEPTH, BASE_HEIGHT), x=-2.5, y=-2.5, z=BASE_HEIGHT / 2)
block = s3d.at(s3d.box("block", BLOCK_WIDTH, BLOCK_DEPTH, BLOCK_HEIGHT), x=BLOCK_X - 2.5, y=BLOCK_Y - 2.5, z=BLOCK_Z + BLOCK_HEIGHT / 2)
s3d.join(base, block)