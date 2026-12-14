import sand3d as s3d

WIDTH = 254.0
HEIGHT = 254.0
DEPTH = 254.0
HOLE_DIAMETER = 125.11
HOLE_X = 0.0
HOLE_Y = 0.0

part = s3d.extrude("Part", s3d.rect(WIDTH, HEIGHT), DEPTH)
s3d.hole(part, HOLE_DIAMETER, on=(HOLE_X, HOLE_Y))