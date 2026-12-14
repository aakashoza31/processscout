import sand3d as s3d

BLOCK_LENGTH = 80.0
BLOCK_WIDTH = 60.0
BLOCK_HEIGHT = 30.0
OUTER_FILLET = 2.0

block = s3d.box("Block", BLOCK_LENGTH, BLOCK_WIDTH, BLOCK_HEIGHT)
s3d.fillet(block, OUTER_FILLET, edges="top bottom")