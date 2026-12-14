import sand3d as s3d
import math

WIDTH = 203.2
HEIGHT = 101.6
WALL = 7.62
RIM_RADIUS = 10.16
FIRST_DEPTH = 20.574
SECOND_DEPTH = 19.812
DRAFT_ONE = 10
DRAFT_TWO = 15

TOTAL_DEPTH = FIRST_DEPTH + SECOND_DEPTH
BOTTOM_INSET = math.tan(math.radians(DRAFT_TWO)) * SECOND_DEPTH
TOP_INSET = math.tan(math.radians(DRAFT_ONE)) * FIRST_DEPTH
TAPER = -math.degrees(math.atan((BOTTOM_INSET - TOP_INSET) / TOTAL_DEPTH))

outer = s3d.extrude("Outer", s3d.rect(WIDTH - 2 * BOTTOM_INSET, HEIGHT - 2 * BOTTOM_INSET), TOTAL_DEPTH, taper=TAPER)
inner = s3d.extrude("Inner", s3d.rect(WIDTH - 2 * BOTTOM_INSET - 2 * WALL, HEIGHT - 2 * BOTTOM_INSET - 2 * WALL), TOTAL_DEPTH + 2, taper=TAPER)
s3d.at(inner, z=-1)
s3d.cut(outer, inner)
s3d.fillet(outer, RIM_RADIUS, edges="top")
