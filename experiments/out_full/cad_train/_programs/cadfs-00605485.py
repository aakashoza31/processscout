import sand3d as s3d

SIDE = 60
BLOCK_WIDTH = 2 * SIDE
BLOCK_DEPTH = 100
HOLE_RADIUS = 25
HOLE_DEPTH = 25

block = s3d.box("Block", BLOCK_WIDTH, BLOCK_WIDTH, BLOCK_DEPTH)
s3d.hole(block, 2 * HOLE_RADIUS, depth=HOLE_DEPTH, on=block.face("top"))