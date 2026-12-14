import sand3d as s3d

BOX_WIDTH = 10
BOX_LENGTH = 10
BOX_HEIGHT = 5
HOLE_DIAMETER = 2
HOLE_DEPTH = 1

block = s3d.extrude("Block", s3d.rect(BOX_WIDTH, BOX_LENGTH), BOX_HEIGHT)
s3d.hole(block, HOLE_DIAMETER, depth=HOLE_DEPTH, on=block.face("top"))