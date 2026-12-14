import sand3d as s3d

LARGE_RADIUS = 37.5
SMALL_RADIUS = 15.0
MIDDLE_RADIUS = 27.5
SECTION_DEPTH = 25.0
SEGMENT_COUNT = 96

lower = s3d.cylinder("lower", 2 * LARGE_RADIUS, SECTION_DEPTH)
waist = s3d.at(s3d.cylinder("waist", 2 * SMALL_RADIUS, SECTION_DEPTH), z=SECTION_DEPTH)
upper = s3d.at(s3d.cylinder("upper", 2 * MIDDLE_RADIUS, SECTION_DEPTH), z=2 * SECTION_DEPTH)
body = s3d.join(lower, waist, upper)