import sand3d as s3d

WIDTH = 25.4
LENGTH = 55.88
HEIGHT = 12.7
FILLET_RADIUS = 2.54
HOLE_RADIUS = 4.97
HOLE_Y = -12.99
HOLE_DEPTH = 25.4

block = s3d.box("rounded_block", WIDTH, LENGTH, HEIGHT)
s3d.fillet(block, FILLET_RADIUS, edges="top")
s3d.hole(block, HOLE_RADIUS * 2, depth=HOLE_DEPTH, on=(0, HOLE_Y, HEIGHT))