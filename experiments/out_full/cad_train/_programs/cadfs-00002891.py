import sand3d as s3d

OUTER_RADIUS = 60.45
HEIGHT = 55.76
BEVEL_WIDTH = 9.19
SIDE_COUNT = 8

BEVEL_START = HEIGHT - BEVEL_WIDTH
DIAMETER = 2 * OUTER_RADIUS

body = s3d.extrude("OctagonalSolid", s3d.polygon(SIDE_COUNT, DIAMETER), BEVEL_START)
bevel = s3d.extrude("upper bevel", s3d.polygon(SIDE_COUNT, DIAMETER), BEVEL_WIDTH, taper=45)
bevel = s3d.at(bevel, z=BEVEL_START)
s3d.join(body, bevel)