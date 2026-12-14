import sand3d as s3d

DIAMETER = 2.0 * 4.7625
RADIUS = DIAMETER / 2.0
LENGTH = 165.1
HOLE_RADIUS = 1.5875
HOLE_DEPTH = 25.4

part = s3d.at(s3d.cylinder("Part", DIAMETER, LENGTH), rx=90, y=LENGTH / 2, z=RADIUS)
s3d.hole(part, 2 * HOLE_RADIUS, depth=HOLE_DEPTH, on=[(0, -6.35), (0, -62.23)])