import sand3d as s3d
import math

BASE_WIDTH = 50
BASE_DEPTH = 40
BASE_HEIGHT = 10
LOWER_TOP_WIDTH = 40
LOWER_TOP_DEPTH = 30
UPPER_HEIGHT = 10
UPPER_TOP_WIDTH = 30
UPPER_TOP_DEPTH = 20

base = s3d.box("base", BASE_WIDTH, BASE_DEPTH, BASE_HEIGHT)
upper = s3d.extrude("upper", s3d.rect(LOWER_TOP_WIDTH, LOWER_TOP_DEPTH), UPPER_HEIGHT, taper=math.degrees(math.atan((LOWER_TOP_WIDTH - UPPER_TOP_WIDTH) / (2 * UPPER_HEIGHT))), on=base.face("top"))
s3d.join(base, upper)
