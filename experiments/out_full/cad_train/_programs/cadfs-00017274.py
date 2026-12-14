import sand3d as s3d

WIDTH = 25
HEIGHT = 25
HOLE_DIAMETER = 15
DEPTH = 10
HOLE_X = -0.309
HOLE_Y = -0.725

plate = s3d.box("ExtrudedPlate", WIDTH, HEIGHT, DEPTH)
s3d.hole(plate, HOLE_DIAMETER, on=(HOLE_X, HOLE_Y))