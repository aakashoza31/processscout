import sand3d as s3d

LINK_LENGTH = 80.0
LINK_WIDTH = 20.0
LINK_THICKNESS = 10.0
RIB_HEIGHT = 3.0
RIB_WIDTH = 4.0
RIB_SPACING = 8.0
SOCKET_WIDTH = 12.0
SOCKET_DEPTH = 15.0
SOCKET_CHAMFER = 0.5
EDGE_CHAMFER = 0.8

base = s3d.box("ColdForgedLink", LINK_LENGTH, LINK_WIDTH, LINK_THICKNESS)
ribs = s3d.at(s3d.box("Rib", RIB_WIDTH, LINK_WIDTH, RIB_HEIGHT), on=s3d.grid(6, 1, RIB_WIDTH + RIB_SPACING), z=LINK_THICKNESS)
s3d.join(base, ribs)
# The cutter starts at the link midpoint and extends along positive X.
socket = s3d.at(s3d.box("SocketCutter", LINK_LENGTH, SOCKET_DEPTH, SOCKET_WIDTH), x=LINK_LENGTH / 2, y=-LINK_WIDTH / 2, z=(LINK_THICKNESS - SOCKET_WIDTH) / 2)
s3d.cut(base, socket)