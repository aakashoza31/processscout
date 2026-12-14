import sand3d as s3d

BOX_WIDTH = 10
BOX_DEPTH = 10
BOX_HEIGHT = 10
HOLE_DIAMETER = 4
CBORE_DIAMETER = 2
CBORE_DEPTH = 1
HOLE_DEPTH = 0.5

block = s3d.box("Block", BOX_WIDTH, BOX_DEPTH, BOX_HEIGHT)
s3d.hole(block, HOLE_DIAMETER, depth=HOLE_DEPTH, on=block.face("top"))
s3d.hole(block, CBORE_DIAMETER, depth=CBORE_DEPTH, on=block.face("top").offset(-HOLE_DEPTH))