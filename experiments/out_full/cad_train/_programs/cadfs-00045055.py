import sand3d as s3d

OUTER_RADIUS = 30
INNER_RADIUS = 25
LOWER_DEPTH = 100
UPPER_DEPTH = 70
SEGMENT_COUNT = 128

lower = s3d.cylinder("lower", 2 * OUTER_RADIUS, LOWER_DEPTH)
upper = s3d.at(s3d.cylinder("upper", 2 * INNER_RADIUS, UPPER_DEPTH), z=LOWER_DEPTH)
s3d.join(lower, upper)