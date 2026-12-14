import sand3d as s3d

WIDTH = 65.77
HEIGHT = 70.27
DEPTH = 25
HOLE_DIAMETER = 6.7564
HOLE_X = -12.49
HOLE_Y = -9.91

part = s3d.box("Part", WIDTH, HEIGHT, DEPTH)
s3d.hole(part, HOLE_DIAMETER, on=(HOLE_X, HOLE_Y))