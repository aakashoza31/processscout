import sand3d as s3d

HALF_LENGTH = 21.59
HALF_WIDTH = 10.541
THICKNESS = 20.0
HOLE_DIAMETER = 3.3
HOLE_X = 14.986
HOLE_Y = 8.001

part = s3d.extrude("Part", s3d.rect(2 * HALF_LENGTH, 2 * HALF_WIDTH), THICKNESS)
s3d.hole(part, HOLE_DIAMETER, on=[(-HOLE_X, HOLE_Y), (HOLE_X, -HOLE_Y)])