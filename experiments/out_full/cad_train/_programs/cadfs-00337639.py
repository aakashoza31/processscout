import sand3d as s3d

OUTER_RADIUS = 20
UPPER_RADIUS = 18.5
BASE_DEPTH = 2
UPPER_DEPTH = 2

base = s3d.cylinder("SteppedDisk", OUTER_RADIUS * 2, BASE_DEPTH)
upper = s3d.at(s3d.cylinder("upper", UPPER_RADIUS * 2, UPPER_DEPTH), z=BASE_DEPTH)
s3d.join(base, upper)