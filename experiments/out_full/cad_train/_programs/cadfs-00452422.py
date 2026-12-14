import sand3d as s3d

HALF_SIDE = 5.56
SIDE = 2 * HALF_SIDE
DEPTH = HALF_SIDE
HOLE_RADIUS = 3.175

block = s3d.box("SquareBlock", SIDE, SIDE, DEPTH)
s3d.hole(block, 2 * HOLE_RADIUS)
