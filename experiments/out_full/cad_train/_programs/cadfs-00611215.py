import sand3d as s3d

BASE_HALF_STRAIGHT = 3.0
BASE_RADIUS = 5.95
BASE_DEPTH = 6.42
UPPER_RADIUS = 4.75
UPPER_DEPTH = 25.0
LOWER_HALF_STRAIGHT = 1.95
LOWER_RADIUS = 4.0
LOWER_DEPTH = 10.0

base = s3d.extrude("Base", s3d.slot(2 * BASE_HALF_STRAIGHT + 2 * BASE_RADIUS, 2 * BASE_RADIUS), BASE_DEPTH)
upper = s3d.at(s3d.cylinder("UpperPost", 2 * UPPER_RADIUS, UPPER_DEPTH), z=BASE_DEPTH)
lower = s3d.at(s3d.extrude("LowerPost", s3d.slot(2 * LOWER_HALF_STRAIGHT + 2 * LOWER_RADIUS, 2 * LOWER_RADIUS), LOWER_DEPTH), z=-LOWER_DEPTH)
s3d.join(base, upper, lower)
