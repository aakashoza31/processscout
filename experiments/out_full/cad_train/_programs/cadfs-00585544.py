import sand3d as s3d
import math

OUTER_RADIUS = 2.89
INNER_RADIUS = 1.0
MAIN_DEPTH = 180.0
PROFILE_OFFSET = 25.4
EXTENSION_DEPTH = 203.3524
TIP_RADIUS = 0.25
TIP_PLANE_OFFSET = 200.0
HEX_SIDES = 6

shaft = s3d.extrude("hexagonal_shaft", s3d.polygon(HEX_SIDES, OUTER_RADIUS * 2), MAIN_DEPTH)
extension = s3d.at(s3d.cylinder("circular_extension", INNER_RADIUS * 2, EXTENSION_DEPTH), z=MAIN_DEPTH - EXTENSION_DEPTH)
s3d.join(shaft, extension)
