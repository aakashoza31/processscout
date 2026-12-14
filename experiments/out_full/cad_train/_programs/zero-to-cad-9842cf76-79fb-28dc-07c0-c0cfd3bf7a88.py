import sand3d as s3d
HEX_ACROSS_FLATS = 70
THICKNESS = 10
CENTRAL_HOLE_DIA = 20
SOCKET_WIDTH = 30
SOCKET_DEPTH = 15
SOCKET_HEIGHT = 12
EDGE_CHAMFER = 2
RIB_WIDTH = 5
RIB_LENGTH = 15
RIB_HEIGHT = 3
RIB_OFFSET = 20
base = s3d.extrude("hex_spacer", s3d.polygon(6, HEX_ACROSS_FLATS), THICKNESS)
s3d.chamfer(base, EDGE_CHAMFER, edges="side")
s3d.hole(base, CENTRAL_HOLE_DIA)
socket_cutter_depth = SOCKET_HEIGHT * 2
socket = s3d.at(s3d.box("socket_cutter", SOCKET_WIDTH, socket_cutter_depth, SOCKET_DEPTH), y=HEX_ACROSS_FLATS / 2 - socket_cutter_depth / 2, z=(THICKNESS - SOCKET_DEPTH) / 2)
s3d.cut(base, socket)
ribs = s3d.at(s3d.box("rib", RIB_WIDTH, RIB_LENGTH, RIB_HEIGHT), on=[s3d.Frame((-RIB_OFFSET, 0, 0)), s3d.Frame((RIB_OFFSET, 0, 0))])
s3d.join(base, ribs)