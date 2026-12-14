import sand3d as s3d
import math

OUTER_FLAT = 80.0
NUT_THICKNESS = 15.0
WALL_THICKNESS = 3.0
SOCKET_FLAT = 30.0
FILLET_RADIUS = 1.5

outer = s3d.at(s3d.extrude("Nut", s3d.polygon(6, OUTER_FLAT / math.cos(math.radians(30))), NUT_THICKNESS), rz=30)
s3d.fillet(outer, FILLET_RADIUS, edges="side")
inner = s3d.at(s3d.extrude("Inner cavity", s3d.polygon(6, (OUTER_FLAT - 2 * WALL_THICKNESS) / math.cos(math.radians(30))), NUT_THICKNESS - WALL_THICKNESS), z=WALL_THICKNESS, rz=30)
s3d.cut(outer, inner)
socket = s3d.at(s3d.extrude("Central socket", s3d.polygon(6, SOCKET_FLAT / math.cos(math.radians(30))), NUT_THICKNESS + WALL_THICKNESS), z=-WALL_THICKNESS / 2, rz=30)
s3d.cut(outer, socket)