import sand3d as s3d
import math

OUTER_RADIUS = 5.0
HEX_APOTHEM = 3.3
DEPTH = 6.0
HEX_SIDES = 6
OUTER_SEGMENTS = 64
HALF = 2.0

HEX_RADIUS = HEX_APOTHEM / math.cos(math.pi / HEX_SIDES)
body = s3d.cylinder("Hexagonal_bored_cylinder", OUTER_RADIUS * 2, DEPTH)
cutter = s3d.at(s3d.extrude("Hexagonal_cutter", s3d.polygon(HEX_SIDES, HEX_RADIUS * 2), DEPTH), rz=30)
body = s3d.cut(body, cutter)