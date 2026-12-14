import sand3d as s3d
import math

SIDE = 33.02
CORNER_RADIUS = 5.0
BASE_DEPTH = 3.0
CAP_DEPTH = 2.0
TOTAL_DEPTH = BASE_DEPTH + CAP_DEPTH
LOWER_SIDE = SIDE - 2 * BASE_DEPTH
DRAFT_ANGLE = math.degrees(math.atan(BASE_DEPTH / BASE_DEPTH))

lower = s3d.extrude("lower", s3d.rect(LOWER_SIDE, LOWER_SIDE, r=CORNER_RADIUS), BASE_DEPTH, taper=-DRAFT_ANGLE)
cap = s3d.at(s3d.extrude("cap", s3d.rect(SIDE, SIDE, r=CORNER_RADIUS), CAP_DEPTH), z=BASE_DEPTH)
plate = s3d.join(lower, cap)
