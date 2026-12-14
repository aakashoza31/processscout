import sand3d as s3d

BLOCK_LENGTH = 10
BLOCK_WIDTH = 10
BLOCK_HEIGHT = 10
HOLE_RADIUS = 2
BLIND_DEPTH = 5

block = s3d.box("Block", BLOCK_LENGTH, BLOCK_WIDTH, BLOCK_HEIGHT)
s3d.hole(block, HOLE_RADIUS * 2, depth=BLIND_DEPTH, on=block.face("top"))