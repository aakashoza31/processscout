import sand3d as s3d
import math

OUTER_DIAMETER = 80.0
HEIGHT = 30.0
WALL_THICKNESS = 5.0
BEARING_DIAMETER = 45.0
CAVITY_DIAMETER = 55.0
CAVITY_DEPTH = 10.0
KNURL_PITCH = 5.0
KNURL_DIAMETER = 2.0
KNURL_DEPTH = 1.5
CHAMFER_DISTANCE = 1.0

body = s3d.extrude("Part", s3d.circle(OUTER_DIAMETER), HEIGHT)
s3d.hole(body, BEARING_DIAMETER, depth=HEIGHT)
s3d.pocket(body, s3d.circle(CAVITY_DIAMETER), depth=CAVITY_DEPTH, on=body.face("top"))
# Enclosed central void, leaving five-millimetre top, bottom and side walls.
inner_void = s3d.cylinder("Inner void", OUTER_DIAMETER - 2 * WALL_THICKNESS, HEIGHT - 2 * WALL_THICKNESS)
s3d.at(inner_void, z=WALL_THICKNESS)
s3d.cut(body, inner_void)
s3d.chamfer(body, CHAMFER_DISTANCE, edges="top bottom")