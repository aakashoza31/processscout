import sand3d as s3d

SIDE_LENGTH = 101.6
DEPTH = 101.6
HOLE_RADIUS = 25.4

block = s3d.box("SquareBlock", SIDE_LENGTH, SIDE_LENGTH, DEPTH)
s3d.hole(block, 2 * HOLE_RADIUS)
