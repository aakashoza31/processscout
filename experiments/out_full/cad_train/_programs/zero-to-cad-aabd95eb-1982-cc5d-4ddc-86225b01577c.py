import sand3d as s3d

BLOCK_LENGTH = 80.0
BLOCK_WIDTH = 50.0
BLOCK_HEIGHT = 20.0
HOLE_LENGTH = 12
HOLE_WIDTH = 6

block = s3d.box("Block", BLOCK_LENGTH, BLOCK_WIDTH, BLOCK_HEIGHT)
s3d.cut(block, s3d.extrude("Hole cutter", s3d.rect(HOLE_LENGTH, HOLE_WIDTH), BLOCK_HEIGHT + 2, on=s3d.Frame((0, 0, -1))))