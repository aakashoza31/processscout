import sand3d as s3d

UPPER_HALF_X = 4.15
UPPER_HALF_Y = 4.475
LOWER_HALF_X = 3.75
LOWER_HALF_Y = 3.85
FILLET_RADIUS = 1.6
LOWER_DEPTH = 2.0
UPPER_DEPTH = 1.0

lower = s3d.extrude("lower", s3d.rect(2 * LOWER_HALF_X, 2 * LOWER_HALF_Y, r=FILLET_RADIUS), LOWER_DEPTH)
upper = s3d.at(s3d.extrude("upper", s3d.rect(2 * UPPER_HALF_X, 2 * UPPER_HALF_Y, r=FILLET_RADIUS), UPPER_DEPTH), z=LOWER_DEPTH)
s3d.join(lower, upper)
s3d.transform(lower, z=0)