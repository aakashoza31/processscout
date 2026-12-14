import sand3d as s3d

BASE_HALF_WIDTH = 25.4
UPPER_X = 25.37
UPPER_Y = 33.6
EXTRUSION_DEPTH = 50.8

shape = s3d.extrude("ExtrudedSketch", s3d.poly([(0, 0), (BASE_HALF_WIDTH, 0), (UPPER_X, UPPER_Y), (-BASE_HALF_WIDTH, 0)]), EXTRUSION_DEPTH)