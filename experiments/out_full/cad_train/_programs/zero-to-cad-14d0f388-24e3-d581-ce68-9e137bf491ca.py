import sand3d as s3d

STRAP_LENGTH = 80.0
STRAP_WIDTH = 20.0
STRAP_THICKNESS = 4.0
SOCKET_WIDTH = 12.0
SOCKET_DEPTH = 6.0
BEVEL_CHAMFER = 1.5
RIB_WIDTH = 2.0
RIB_THICKNESS = 1.0
RIB_HEIGHT = 3.0
RIB_PITCH = 8.0
RIB_COUNT = 6
OVERLAP = 0.2

strap = s3d.box("Strap", STRAP_LENGTH, STRAP_WIDTH, STRAP_THICKNESS)
socket_tool = s3d.box("Socket cutter", SOCKET_DEPTH, SOCKET_WIDTH, STRAP_THICKNESS)
socket_tool = s3d.at(socket_tool, x=-STRAP_LENGTH / 2 + SOCKET_DEPTH / 2, z=STRAP_THICKNESS / 2)
strap = s3d.cut(strap, socket_tool)
web = s3d.box("Web", STRAP_LENGTH, RIB_THICKNESS, RIB_HEIGHT)
web = s3d.at(web, z=STRAP_THICKNESS - OVERLAP + RIB_HEIGHT / 2)
s3d.join(strap, web)