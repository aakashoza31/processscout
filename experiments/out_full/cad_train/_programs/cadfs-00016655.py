import sand3d as s3d
import math

OUTER_RADIUS = 27.49
THICKNESS = 15
HOLE_RADIUS = 5
HOLE_CUTTER_DEPTH = 25
HEX_SIDES = 6

body = s3d.extrude("HexagonalPrism", s3d.polygon(HEX_SIDES, OUTER_RADIUS * 2), THICKNESS)
s3d.at(body, rz=90)
s3d.hole(body, HOLE_RADIUS * 2)