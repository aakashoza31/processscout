import sand3d as s3d

HALF_WIDTH = 304.8
SIDE_LENGTH = 609.6
EXTRUSION_DEPTH = 609.6
HOLE_RADIUS = 38.1
HOLE_DEPTH = 25.4

part = s3d.box("Part", 2 * HALF_WIDTH, SIDE_LENGTH, EXTRUSION_DEPTH)
s3d.hole(part, 2 * HOLE_RADIUS, depth=HOLE_DEPTH, on=part.face("-Y"))