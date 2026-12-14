import sand3d as s3d
import math
OUTER_RADIUS = 40
CAP_HEIGHT = 20
LIP_HEIGHT = 3
WALL_THICKNESS = 5
CHAMFER_DISTANCE = 0.5
HEX_SOCKET_SIZE = 8
HEX_SOCKET_DEPTH = 4
VENT_SLOT_WIDTH = 6
VENT_SLOT_LENGTH = 30
MOUNTING_HOLE_DIAMETER = 4
RIB_HEIGHT = 5
RIB_THICKNESS = 2
RIB_COUNT = 4
TOTAL_HEIGHT = CAP_HEIGHT + LIP_HEIGHT
INNER_RADIUS = OUTER_RADIUS - WALL_THICKNESS
RADIAL_POSITION = OUTER_RADIUS - WALL_THICKNESS / 2
body = s3d.extrude("Cap", s3d.circle(OUTER_RADIUS * 2), TOTAL_HEIGHT)
s3d.pocket(body, s3d.circle(INNER_RADIUS * 2), depth=CAP_HEIGHT, on=body.face("bottom"))
s3d.pocket(body, s3d.polygon(6, HEX_SOCKET_SIZE), depth=HEX_SOCKET_DEPTH, on=body.face("top"))
vent = s3d.box("vent tool", VENT_SLOT_LENGTH, VENT_SLOT_WIDTH, TOTAL_HEIGHT + WALL_THICKNESS * 2)
vent = s3d.at(vent, y=RADIAL_POSITION, z=-WALL_THICKNESS * 2)
s3d.cut(body, vent)
s3d.hole(body, MOUNTING_HOLE_DIAMETER, depth=WALL_THICKNESS * 2, on=s3d.ring(2, RADIAL_POSITION).turn(ry=90).move(z=CAP_HEIGHT / 2))
rib = s3d.box("rib", WALL_THICKNESS + 1, RIB_HEIGHT, RIB_THICKNESS)
ribs = s3d.at(rib, on=s3d.ring(RIB_COUNT, RADIAL_POSITION))
s3d.join(body, ribs)
s3d.chamfer(body, CHAMFER_DISTANCE, edges="top", angle=28.65)
