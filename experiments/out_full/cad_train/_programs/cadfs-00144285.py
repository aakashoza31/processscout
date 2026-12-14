import sand3d as s3d
import math

OUTER_APOTHEM = 12.0
HOLE_RADIUS = 8.0
DEPTH = 9.0
CHAMFER_WIDTH = 2.0
CHAMFER_ANGLE = 30.0

OUTER_DIAMETER = 2 * OUTER_APOTHEM / math.cos(math.pi / 6)
HOLE_DIAMETER = 2 * HOLE_RADIUS

body = s3d.extrude("HexNut", s3d.polygon(6, OUTER_DIAMETER), DEPTH)
body = s3d.at(body, rz=30)
s3d.hole(body, HOLE_DIAMETER)
s3d.chamfer(body, CHAMFER_WIDTH, edges="bottom", angle=CHAMFER_ANGLE)