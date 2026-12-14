import sand3d as s3d

PLATE_WIDTH = 80.0
PLATE_DEPTH = 60.0
PLATE_THICKNESS = 5.0
PLATE_CHAMFER = 0.8
SOCKET_WIDTH = 30.0
SOCKET_DEPTH = 20.0
SOCKET_HEIGHT = 4.0
SOCKET_CHAMFER = 0.5
RELIEF_RADIUS = 8.0
RELIEF_DEPTH = 1.5
HOLE_DIAMETER = 3.0
HOLE_OFFSET_X = 20.0
HOLE_OFFSET_Y = 15.0

plate = s3d.box("MountPlate", PLATE_WIDTH, PLATE_DEPTH, PLATE_THICKNESS)
s3d.chamfer(plate, PLATE_CHAMFER, edges="top")
socket_profile = s3d.poly([
    (0, 0),
    (SOCKET_WIDTH * 0.2, 0),
    (SOCKET_WIDTH * 0.2, SOCKET_DEPTH * 0.3),
    (SOCKET_WIDTH * 0.5, SOCKET_DEPTH * 0.3),
    (SOCKET_WIDTH * 0.5, 0),
    (SOCKET_WIDTH, 0),
    (SOCKET_WIDTH, SOCKET_DEPTH),
    (0, SOCKET_DEPTH),
])
socket_tool = s3d.extrude("SocketCutter", socket_profile, PLATE_THICKNESS + SOCKET_HEIGHT)
socket_tool = s3d.at(socket_tool, x=PLATE_WIDTH / 2 - SOCKET_WIDTH / 2, y=PLATE_DEPTH / 2 - SOCKET_DEPTH / 2, z=0)
s3d.cut(plate, socket_tool)