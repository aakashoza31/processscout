import sand3d as s3d

BLOCK_WIDTH = 20
BLOCK_DEPTH = 20
BLOCK_HEIGHT = 10
HOLE_DIAMETER = 6
PIN_DIAMETER = 3.2 * 2

block = s3d.box("block", BLOCK_WIDTH, BLOCK_DEPTH, BLOCK_HEIGHT)
s3d.hole(block, HOLE_DIAMETER)
pin = s3d.at(s3d.cylinder("pin", PIN_DIAMETER, BLOCK_HEIGHT), z=-BLOCK_HEIGHT)
s3d.join(block, pin)