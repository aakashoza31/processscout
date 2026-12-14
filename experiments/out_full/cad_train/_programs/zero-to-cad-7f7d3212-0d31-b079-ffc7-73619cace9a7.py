import sand3d as s3d

BOX_LENGTH = 10
BOX_WIDTH = 10
BOX_HEIGHT = 10
HOLE_RADIUS = 3
HOLE_DEPTH = 2

block = s3d.box("Block", BOX_LENGTH, BOX_WIDTH, BOX_HEIGHT)
s3d.hole(block, HOLE_RADIUS * 2, depth=HOLE_DEPTH)