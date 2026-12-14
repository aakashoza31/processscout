import sand3d as s3d

BLOCK_WIDTH = 50.8
BLOCK_HEIGHT = 50.8
BLOCK_DEPTH = 50.8
HOLE_DIAMETER = 12.7

block = s3d.box("Block", BLOCK_WIDTH, BLOCK_DEPTH, BLOCK_HEIGHT)
s3d.hole(block, HOLE_DIAMETER, on=s3d.Frame((0, 0, BLOCK_HEIGHT), normal=(0, 0, 1)))