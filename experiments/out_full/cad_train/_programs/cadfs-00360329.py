import sand3d as s3d
import math

BASE_RADIUS = 12.5
BASE_DEPTH = 3.0
DRAFT_DEPTH = 0.5
DRAFT_ANGLE = 45.0
UPPER_DEPTH = 18.0

DRAFT_RADIUS = BASE_RADIUS - DRAFT_DEPTH * math.tan(math.radians(DRAFT_ANGLE))
UPPER_RADIUS = DRAFT_RADIUS
TOTAL_HEIGHT = BASE_DEPTH + DRAFT_DEPTH + UPPER_DEPTH

base = s3d.extrude("extruded_circular_solid", s3d.circle(2 * BASE_RADIUS), BASE_DEPTH)
draft = s3d.extrude("draft", s3d.circle(2 * BASE_RADIUS), DRAFT_DEPTH, taper=DRAFT_ANGLE)
draft = s3d.at(draft, z=BASE_DEPTH)
upper = s3d.cylinder("upper", 2 * UPPER_RADIUS, UPPER_DEPTH)
upper = s3d.at(upper, z=BASE_DEPTH + DRAFT_DEPTH)
s3d.join(base, draft, upper)