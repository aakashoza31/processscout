import sand3d as s3d
import math

VERTEX_COUNT = 6
CIRCUMRADIUS = 25.0
EXTRUSION_OFFSET = 25.0
THICKNESS = 0.1
ROTATION = math.atan2(-5.13, 24.47)
HEX_DIAMETER = 2 * CIRCUMRADIUS

hexagon = s3d.polygon(VERTEX_COUNT, HEX_DIAMETER)
prism = s3d.extrude("HexagonalPrism", hexagon, THICKNESS)
s3d.at(prism, rz=ROTATION * 180 / math.pi)
