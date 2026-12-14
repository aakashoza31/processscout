import sand3d as s3d

HALF_WIDTH = 20.0
FLANGE_DEPTH = 7.0
LOFT_LENGTH = 40.0
OUTER_RADIUS = 18.75
INNER_RADIUS = 17.95
CORNER_RADIUS = 5.0
BOLT_OFFSET = 16.45
BOLT_RADIUS = 1.4

flange = s3d.extrude("flange", s3d.rect(2 * HALF_WIDTH, 2 * HALF_WIDTH, r=CORNER_RADIUS), FLANGE_DEPTH)
housing = s3d.loft("housing", s3d.at(s3d.rect(2 * HALF_WIDTH, 2 * HALF_WIDTH, r=CORNER_RADIUS), z=FLANGE_DEPTH), s3d.at(s3d.circle(2 * OUTER_RADIUS), z=FLANGE_DEPTH + LOFT_LENGTH))
s3d.join(flange, housing)
s3d.hole(flange, 2 * INNER_RADIUS, on=flange.face("top"), depth=FLANGE_DEPTH + LOFT_LENGTH)
s3d.hole(flange, 2 * BOLT_RADIUS, on=s3d.grid(2, 2, 2 * BOLT_OFFSET, 2 * BOLT_OFFSET), depth=FLANGE_DEPTH)
