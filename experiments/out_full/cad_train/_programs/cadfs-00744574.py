import sand3d as s3d
import math

WIDTH = 55.54
UPPER_HEIGHT = 30
LOWER_HEIGHT = 30
DEPTH = 35
DRAFT_ANGLE = 5
BOTTOM_WIDTH = WIDTH - 2 * LOWER_HEIGHT * math.tan(math.radians(DRAFT_ANGLE))
BOTTOM_DEPTH = DEPTH - 2 * LOWER_HEIGHT * math.tan(math.radians(DRAFT_ANGLE))

lower = s3d.extrude("lower", s3d.rect(BOTTOM_WIDTH, BOTTOM_DEPTH), LOWER_HEIGHT, taper=-DRAFT_ANGLE)
upper = s3d.at(s3d.extrude("upper", s3d.rect(WIDTH, DEPTH), UPPER_HEIGHT), z=LOWER_HEIGHT)
s3d.join(lower, upper)