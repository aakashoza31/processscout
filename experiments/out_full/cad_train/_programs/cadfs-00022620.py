import sand3d as s3d

WIDTH = 67.33
HEIGHT = 24.67
DEPTH = 6.35
HOLE_1_X = -14.79
HOLE_1_Y = -0.0495
HOLE_1_D = 3.4544
HOLE_2_X = 14.93
HOLE_2_Y = -0.28
HOLE_2_D = 3.9624

plate = s3d.box("ExtrudedSketchRegion", WIDTH, HEIGHT, DEPTH)
s3d.hole(plate, HOLE_1_D, on=(HOLE_1_X, HOLE_1_Y))
s3d.hole(plate, HOLE_2_D, on=(HOLE_2_X, HOLE_2_Y))