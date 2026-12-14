import sand3d as s3d

LOWER_RADIUS = 25.4
UPPER_RADIUS = 19.05
LOWER_DEPTH = 6.35
UPPER_DEPTH = 6.35
TOTAL_DEPTH = LOWER_DEPTH + UPPER_DEPTH

lower = s3d.cylinder("lower", 2 * LOWER_RADIUS, LOWER_DEPTH)
upper = s3d.at(s3d.cylinder("upper", 2 * UPPER_RADIUS, UPPER_DEPTH), z=LOWER_DEPTH)
s3d.join(lower, upper)