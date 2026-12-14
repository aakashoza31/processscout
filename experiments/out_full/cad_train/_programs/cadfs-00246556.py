import sand3d as s3d

BASE_WIDTH = 4
BASE_DEPTH = 4
BASE_HEIGHT = 1
UPPER_WIDTH = 2
UPPER_DEPTH = 2
UPPER_HEIGHT = 2

base = s3d.box("base", BASE_WIDTH, BASE_DEPTH, BASE_HEIGHT)
upper = s3d.at(s3d.box("upper", UPPER_WIDTH, UPPER_DEPTH, UPPER_HEIGHT), z=BASE_HEIGHT)
s3d.join(base, upper)