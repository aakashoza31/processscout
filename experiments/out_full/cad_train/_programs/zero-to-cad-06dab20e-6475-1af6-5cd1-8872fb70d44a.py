import sand3d as s3d

BRACKET_WIDTH = 80.0
BRACKET_DEPTH = 60.0
BRACKET_HEIGHT = 12.0
WALL_THICKNESS = 4.0
RIB_WIDTH = 20.0
RIB_HEIGHT = 8.0
Xmount_SOCKET_WIDTH = 30.0
Xmount_SOCKET_DEPTH = 20.0
Xmount_SOCKET_HEIGHT = 6.0
HOLE_DIAMETER = 5.0
HOLE_SPACING = 25.0
HOLE_OFFSET_X = -BRACKET_WIDTH / 2 + WALL_THICKNESS + 10.0
HOLE_OFFSET_Y = 0.0
FILLET_RADIUS = 2.0
CHAMFER_DIST = 1.0

outer = s3d.box("Bracket", BRACKET_WIDTH, BRACKET_DEPTH, BRACKET_HEIGHT)
opening = s3d.box("Opening cutter", BRACKET_WIDTH - 2 * WALL_THICKNESS, BRACKET_DEPTH - 2 * WALL_THICKNESS, BRACKET_HEIGHT + 2 * WALL_THICKNESS)
s3d.at(opening, z=-WALL_THICKNESS)
s3d.cut(outer, opening)
rib = s3d.at(s3d.box("Rib", RIB_WIDTH, BRACKET_DEPTH - 2 * WALL_THICKNESS, RIB_HEIGHT), z=WALL_THICKNESS)
s3d.join(outer, rib)
socket = s3d.at(s3d.box("Socket cutter", Xmount_SOCKET_WIDTH, Xmount_SOCKET_DEPTH, Xmount_SOCKET_HEIGHT), z=WALL_THICKNESS)
s3d.cut(outer, socket)
s3d.fillet(outer, FILLET_RADIUS, edges="side")
s3d.chamfer(outer, CHAMFER_DIST, edges="bottom")