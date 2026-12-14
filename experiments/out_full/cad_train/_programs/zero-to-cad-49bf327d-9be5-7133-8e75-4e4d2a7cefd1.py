import sand3d as s3d

PLATE_WIDTH = 80.0
PLATE_DEPTH = 60.0
PLATE_THICKNESS = 5.0
CORNER_RADIUS = 4.0
PLATE_CHAMFER = 1.0
RIB_WIDTH = 5.0
RIB_LENGTH = 40.0
RIB_OFFSET = 5.0
SOCKET_WIDTH = 30.0
SOCKET_DEPTH = 20.0
SOCKET_CHAMFER = 0.5

plate = s3d.extrude("CopperPlateXMount", s3d.rect(PLATE_WIDTH, PLATE_DEPTH, r=CORNER_RADIUS), PLATE_THICKNESS)
plate = s3d.at(plate, x=-1.25)
plate = s3d.chamfer(plate, PLATE_CHAMFER, edges="top")
rib = s3d.box("Rib", RIB_WIDTH, RIB_LENGTH, PLATE_THICKNESS)
rib = s3d.at(rib, x=38.75, y=5)
plate = s3d.join(plate, rib)
socket_tool = s3d.extrude("SocketCutter", s3d.rect(SOCKET_WIDTH, SOCKET_DEPTH, chamfer=SOCKET_CHAMFER), PLATE_THICKNESS + 0.1)
socket_tool = s3d.at(socket_tool, x=38.75, y=30, z=-0.05)
plate = s3d.cut(plate, socket_tool)