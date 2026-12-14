import sand3d as s3d
import math

OUTER_RADIUS = 9.97
EXTRUDE_DEPTH = 6.0
FIRST_HEX_X = 6.38
FIRST_HEX_Y = -1.07
HEX_RADIUS = math.sqrt(FIRST_HEX_X ** 2 + FIRST_HEX_Y ** 2)
HEX_START_ANGLE = math.degrees(math.atan2(FIRST_HEX_Y, FIRST_HEX_X))
HEX_SIDES = 6

ring = s3d.extrude("ParametricHexagonalRing", s3d.circle(2 * OUTER_RADIUS), EXTRUDE_DEPTH)
opening = s3d.extrude("hexagonal opening", s3d.polygon(HEX_SIDES, 2 * HEX_RADIUS), EXTRUDE_DEPTH)
opening = s3d.at(opening, rz=HEX_START_ANGLE)
s3d.cut(ring, opening)