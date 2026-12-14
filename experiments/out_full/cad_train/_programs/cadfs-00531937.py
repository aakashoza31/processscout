import sand3d as s3d

BLOCK_WIDTH = 10.0
BLOCK_LENGTH = 10.0
BLOCK_HEIGHT = 7.2
CORNER_RADIUS = 1.0
HOLE_RADIUS = 1.75
HOLE_DEPTH = 6.0

block = s3d.extrude("RoundedBlock", s3d.rect(BLOCK_WIDTH, BLOCK_LENGTH, r=CORNER_RADIUS), BLOCK_HEIGHT)
s3d.hole(block, 2 * HOLE_RADIUS, depth=HOLE_DEPTH, on=block.face("top"))