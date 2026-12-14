import sand3d as s3d

BASE_RADIUS = 17.272
BASE_DEPTH = 9.525
UPPER_RADIUS = 21.082
UPPER_DEPTH = 6.35
SQUARE_SIDE = 6.35
CUT_DEPTH = 25.4

base = s3d.cylinder("base", BASE_RADIUS * 2, BASE_DEPTH)
upper = s3d.at(s3d.cylinder("upper", UPPER_RADIUS * 2, UPPER_DEPTH), z=BASE_DEPTH)
body = s3d.join(base, upper)
cutter = s3d.at(s3d.box("square cut", SQUARE_SIDE, SQUARE_SIDE, CUT_DEPTH), z=BASE_DEPTH + UPPER_DEPTH - CUT_DEPTH)
s3d.cut(body, cutter)