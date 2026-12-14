import sand3d as s3d
import math

LENGTH = 1219.2
WIDTH = 609.6
HEIGHT = 304.8
LEDGE_HEIGHT = 9.525
LEDGE_WIDTH = 9.525
DRAFT_ANGLE = 3.5

upper_height = HEIGHT - LEDGE_HEIGHT
draft_offset = upper_height * math.tan(math.radians(DRAFT_ANGLE))
bottom = s3d.rect(LENGTH, WIDTH)
ledge = s3d.rect(LENGTH - 2 * LEDGE_WIDTH, WIDTH - 2 * LEDGE_WIDTH)
base = s3d.extrude("parametric_solid", bottom, LEDGE_HEIGHT)
upper = s3d.at(s3d.extrude("drafted upper", ledge, upper_height, taper=DRAFT_ANGLE), z=LEDGE_HEIGHT)
s3d.join(base, upper)