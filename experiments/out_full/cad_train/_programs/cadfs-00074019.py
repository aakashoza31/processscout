import sand3d as s3d
OUTER_DIAMETER = 60.0
BASE_THICKNESS = 3.175
UPPER_DIAMETER = 54.0
UPPER_THICKNESS = 4.0
HOLE_DIAMETER = 9.0
base = s3d.extrude("base", s3d.circle(OUTER_DIAMETER), BASE_THICKNESS)
upper = s3d.at(s3d.extrude("upper", s3d.circle(UPPER_DIAMETER), UPPER_THICKNESS), z=BASE_THICKNESS)
s3d.join(base, upper)
s3d.hole(base, HOLE_DIAMETER)
