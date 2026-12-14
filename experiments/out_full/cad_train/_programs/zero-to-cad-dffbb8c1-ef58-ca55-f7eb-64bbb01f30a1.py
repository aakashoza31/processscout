import sand3d as s3d

WIDTH = 40
DEPTH = 30
THICKNESS = 10
NOTCH_D = 8
NOTCH_X = 14

plate = s3d.box("plate", WIDTH, DEPTH, THICKNESS)
s3d.hole(plate, NOTCH_D, on=(NOTCH_X, DEPTH / 2))