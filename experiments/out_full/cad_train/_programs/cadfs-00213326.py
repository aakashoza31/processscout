import sand3d as s3d

WIDTH = 101.6
LENGTH = 152.4
THICKNESS = 38.1
HOLE_X = -6.35
HOLE_Y = 25.4
HOLE_RADIUS = 8.33

block = s3d.box("RectangularBlock", WIDTH, LENGTH, THICKNESS)
s3d.hole(block, 2 * HOLE_RADIUS, on=(HOLE_X, HOLE_Y))