import sand3d as s3d

OUTER_RADIUS = 11.938
INNER_RADIUS = 9.5758
LOWER_HEIGHT = 17.78
UPPER_HEIGHT = 27.432
OFFSET_DISTANCE = 25.4

lower = s3d.cylinder("lower", 2 * OUTER_RADIUS, LOWER_HEIGHT)
upper = s3d.at(s3d.cylinder("upper", 2 * INNER_RADIUS, UPPER_HEIGHT), z=LOWER_HEIGHT)
s3d.join(lower, upper)