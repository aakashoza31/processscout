import sand3d as s3d
import math

APOTHEM = 23.63
DEPTH = 150
SIDE_COUNT = 12

CIRCUMRADIUS = APOTHEM / math.cos(math.pi / SIDE_COUNT)
part = s3d.extrude("DodecagonalExtrusion", s3d.polygon(SIDE_COUNT, 2 * CIRCUMRADIUS), DEPTH)
part = s3d.at(part, rz=180 / SIDE_COUNT)
