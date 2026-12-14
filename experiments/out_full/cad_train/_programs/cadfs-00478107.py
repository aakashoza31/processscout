import sand3d as s3d

OUTER_RADIUS = 3.5052
OUTER_DEPTH = 30.099
UPPER_RADIUS = 2.0
UPPER_DEPTH = 15.0

body = s3d.cylinder("lower", 2 * OUTER_RADIUS, OUTER_DEPTH)
upper = s3d.at(s3d.cylinder("upper", 2 * UPPER_RADIUS, UPPER_DEPTH), z=OUTER_DEPTH)
s3d.join(body, upper)