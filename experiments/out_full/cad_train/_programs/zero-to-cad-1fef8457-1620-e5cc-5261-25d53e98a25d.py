import sand3d as s3d
import math
OUTER_RADIUS = 35.0
THICKNESS = 5.0
EDGE_CHAMFER = 0.5
TAB_WIDTH = 15.0
TAB_HEIGHT = 8.0
OVERLAP = 2.0
SOCKET_WIDTH = 28.0
SOCKET_DEPTH = 20.0
SOCKET_HEIGHT = 6.0
SOCKET_CLEARANCE = 2.0
SOCKET_FILLET = 0.8
GROOVE_OUTER_RADIUS = 34.0
GROOVE_INNER_RADIUS = 32.5
GROOVE_DEPTH = 1.0
MOUNT_DIAMETER = 4.0
HOLE_EDGE_CLEARANCE = 5.0
body = s3d.cylinder("FuelPumpCover", 2 * OUTER_RADIUS, THICKNESS)
tab = s3d.at(s3d.box("LatchTab", TAB_WIDTH, TAB_HEIGHT, THICKNESS), x=OUTER_RADIUS - OVERLAP / 2, z=0)
s3d.join(body, tab)
socket_bottom = THICKNESS - SOCKET_HEIGHT - SOCKET_CLEARANCE
socket = s3d.at(s3d.box("SocketCavity", SOCKET_WIDTH, SOCKET_DEPTH, SOCKET_HEIGHT), z=socket_bottom)
s3d.cut(body, socket)
groove_outer = s3d.at(s3d.cylinder("GrooveOuter", 2 * GROOVE_OUTER_RADIUS, THICKNESS + GROOVE_DEPTH), z=THICKNESS - GROOVE_DEPTH / 2)
groove_inner = s3d.at(s3d.cylinder("GrooveInner", 2 * GROOVE_INNER_RADIUS, THICKNESS + GROOVE_DEPTH), z=THICKNESS - GROOVE_DEPTH / 2)
s3d.cut(groove_outer, groove_inner)
s3d.cut(body, groove_outer)
s3d.hole(body, MOUNT_DIAMETER, on=s3d.ring(3, OUTER_RADIUS - HOLE_EDGE_CLEARANCE, start=0))