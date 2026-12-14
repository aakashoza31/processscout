import sand3d as s3d
BASE_RADIUS = 7.6
BASE_DEPTH = 20
UPPER_RADIUS = 5
UPPER_DEPTH = 10
SEGMENT_COUNT = 64
base = s3d.cylinder("SteppedCylinder base", 2 * BASE_RADIUS, BASE_DEPTH)
upper = s3d.at(s3d.cylinder("SteppedCylinder upper", 2 * UPPER_RADIUS, UPPER_DEPTH), z=BASE_DEPTH)
s3d.join(base, upper)