import sand3d as s3d
import math
HALF_WIDTH = 10.0
HALF_HEIGHT = 3.5
WIDTH = 2.0 * HALF_WIDTH
HEIGHT = 2.0 * HALF_HEIGHT
MAIN_DEPTH = 15.0
LOWER_DEPTH = 5.0
UPPER_DRAFT_DEPTH = 16.0
DRAFT_ANGLE = 10.0
EDGE_RADIUS = 2.0
SMALL_DRAFT_ANGLE = 1.0
LOWER_WIDTH = WIDTH + 2.0 * LOWER_DEPTH * math.tan(math.radians(DRAFT_ANGLE))
LOWER_HEIGHT = HEIGHT + 2.0 * LOWER_DEPTH * math.tan(math.radians(DRAFT_ANGLE))
TOP_WIDTH = WIDTH - 2.0 * UPPER_DRAFT_DEPTH * math.tan(math.radians(SMALL_DRAFT_ANGLE))
TOP_HEIGHT = HEIGHT - 2.0 * UPPER_DRAFT_DEPTH * math.tan(math.radians(SMALL_DRAFT_ANGLE))
TOP_HEIGHT_Z = UPPER_DRAFT_DEPTH - MAIN_DEPTH
UPPER_ANGLE = math.degrees(math.atan((WIDTH - TOP_WIDTH) / (2.0 * TOP_HEIGHT_Z)))
body = s3d.extrude("lower", s3d.rect(LOWER_WIDTH, LOWER_HEIGHT), LOWER_DEPTH, taper=DRAFT_ANGLE)
body = s3d.at(body, z=0)
mid = s3d.at(s3d.extrude("middle", s3d.rect(WIDTH, HEIGHT), MAIN_DEPTH), z=LOWER_DEPTH)
top = s3d.at(s3d.extrude("upper", s3d.rect(WIDTH, HEIGHT), TOP_HEIGHT_Z, taper=UPPER_ANGLE), z=LOWER_DEPTH + MAIN_DEPTH)
s3d.join(body, mid, top)
s3d.fillet(body, EDGE_RADIUS, edges="all")