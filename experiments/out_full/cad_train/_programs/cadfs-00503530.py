import sand3d as s3d

UPPER_OUTER_RADIUS = 3.97
UPPER_INNER_RADIUS = 3.108
LOWER_RADIUS = 3.395
UPPER_HEIGHT = 6.0
LOWER_HEIGHT = 17.4
TOTAL_HEIGHT = LOWER_HEIGHT + UPPER_HEIGHT

lower = s3d.cylinder("lower", LOWER_RADIUS * 2, LOWER_HEIGHT)
upper = s3d.at(s3d.cylinder("upper", UPPER_OUTER_RADIUS * 2, UPPER_HEIGHT), z=LOWER_HEIGHT)
stepped = s3d.join(lower, upper)