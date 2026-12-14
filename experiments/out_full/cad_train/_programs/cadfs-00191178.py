import sand3d as s3d

BASE_HALF_X = 285.75
BASE_HALF_Y = 298.45
BASE_DEPTH = 36.576
UPPER_HALF_X = 288.925
UPPER_HALF_Y = BASE_HALF_Y
UPPER_DEPTH = 3.175
TOTAL_DEPTH = BASE_DEPTH + UPPER_DEPTH

plate = s3d.extrude("lower", s3d.rect(BASE_HALF_X * 2, BASE_HALF_Y * 2), BASE_DEPTH)
upper = s3d.at(s3d.extrude("upper", s3d.rect(UPPER_HALF_X * 2, UPPER_HALF_Y * 2), UPPER_DEPTH), z=BASE_DEPTH)
s3d.join(plate, upper)