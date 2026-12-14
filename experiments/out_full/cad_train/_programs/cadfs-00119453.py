import sand3d as s3d

LENGTH = 120.0
WIDTH = 15.0
THICKNESS = 40.0
HOLE_SPACING_HALF = 40.0
HOLE_DIAMETER = 10.0

part = s3d.box("Part", LENGTH, WIDTH, THICKNESS)
s3d.hole(part, HOLE_DIAMETER, on=s3d.grid(2, 1, 2 * HOLE_SPACING_HALF).move(z=THICKNESS / 2).turn(rx=90))