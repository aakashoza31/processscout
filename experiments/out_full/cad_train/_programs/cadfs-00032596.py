import sand3d as s3d

LENGTH = 101.6
WIDTH = 76.2
THICKNESS = 25.4
HOLE_DIAMETER = 32.78
HOLE_X = -21.6
HOLE_Y = 9.58

block = s3d.box("Block", LENGTH, WIDTH, THICKNESS)
s3d.hole(block, HOLE_DIAMETER, on=(HOLE_X, HOLE_Y))