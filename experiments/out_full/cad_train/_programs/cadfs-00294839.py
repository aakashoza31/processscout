import sand3d as s3d

OUTER_DIAMETER = 80.0
BASE_DEPTH = 3.5
UPPER_DIAMETER = 53.0
UPPER_DEPTH = 2.0

base = s3d.cylinder("base", OUTER_DIAMETER, BASE_DEPTH)
upper = s3d.at(s3d.cylinder("upper", UPPER_DIAMETER, UPPER_DEPTH), z=BASE_DEPTH)
s3d.join(base, upper)