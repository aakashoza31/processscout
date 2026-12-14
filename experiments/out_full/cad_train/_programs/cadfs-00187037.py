import sand3d as s3d

OUTER_RADIUS = 71
UPPER_RADIUS = 69
BASE_THICKNESS = 1.7
UPPER_THICKNESS = 1.6
HOLE_RADIUS = 31.25
HOLE_OFFSET = 29.75

base = s3d.cylinder("Part", 2 * OUTER_RADIUS, BASE_THICKNESS)
upper = s3d.at(s3d.cylinder("upper", 2 * UPPER_RADIUS, UPPER_THICKNESS), z=BASE_THICKNESS)
part = s3d.join(base, upper)
s3d.hole(part, 2 * HOLE_RADIUS, on=(HOLE_OFFSET, 0))