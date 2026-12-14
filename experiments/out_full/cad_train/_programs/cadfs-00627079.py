import sand3d as s3d
OUTER_WIDTH = 80.0
OUTER_HEIGHT = 72.0
OUTER_Y_MIN = -1.18
BASE_THICKNESS = 2.0
UPPER_THICKNESS = 2.0
INSET = 2.2

base = s3d.extrude("base", s3d.rect(OUTER_WIDTH, OUTER_HEIGHT), BASE_THICKNESS)
upper = s3d.at(s3d.extrude("upper", s3d.rect(OUTER_WIDTH - 2 * INSET, OUTER_HEIGHT - 2 * INSET), UPPER_THICKNESS), z=BASE_THICKNESS)
s3d.join(base, upper)
