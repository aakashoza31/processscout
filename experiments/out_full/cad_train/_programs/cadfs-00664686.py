import sand3d as s3d

LOWER_RADIUS = 3.95
UPPER_RADIUS = 4.05
SECTION_HEIGHT = 12.75
SEGMENT_COUNT = 96

lower = s3d.cylinder("lower", 2 * LOWER_RADIUS, SECTION_HEIGHT)
upper = s3d.at(s3d.cylinder("upper", 2 * UPPER_RADIUS, SECTION_HEIGHT), z=SECTION_HEIGHT)
solid = s3d.join(lower, upper)