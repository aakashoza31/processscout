import sand3d as s3d

OUTER_WIDTH = 80.0
OUTER_HEIGHT = 60.0
DEPTH = 30.0
WALL = 5.0
HOLE_DIAMETER = 8.0
INTERIOR_FILLET = 2.0
OUTER_CHAMFER = 1.0

result = s3d.box("result", OUTER_WIDTH, OUTER_HEIGHT, DEPTH)
cutter = s3d.at(s3d.cylinder("hole_cutter", HOLE_DIAMETER, OUTER_WIDTH + 2 * WALL), x=-(OUTER_WIDTH + 2 * WALL) / 2, ry=90)
s3d.cut(result, cutter)