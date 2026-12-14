import sand3d as s3d

PLATE_WIDTH = 80
PLATE_DEPTH = 50
PLATE_THICKNESS = 5
PLATE_CORNER_RADIUS = 2
TAB_WIDTH = 20
TAB_HEIGHT = 8
SOCKET_WIDTH = 20
SOCKET_DEPTH = 30
SOCKET_HEIGHT = 4
SOCKET_CHAMFER = 1
HOLE_COUNT = 5
HOLE_SPACING = 12
HOLE_DIAMETER = 4
HOLE_DEPTH = 3

plate_profile = s3d.poly([
    (-PLATE_WIDTH / 2, -PLATE_DEPTH / 2),
    (PLATE_WIDTH / 2, -PLATE_DEPTH / 2),
    (PLATE_WIDTH / 2, PLATE_DEPTH / 2),
    (TAB_WIDTH / 2, PLATE_DEPTH / 2),
    (TAB_WIDTH / 2, PLATE_DEPTH / 2 + TAB_HEIGHT),
    (-TAB_WIDTH / 2, PLATE_DEPTH / 2 + TAB_HEIGHT),
    (-TAB_WIDTH / 2, PLATE_DEPTH / 2),
    (-PLATE_WIDTH / 2, PLATE_DEPTH / 2),
], fillet=PLATE_CORNER_RADIUS)
plate = s3d.extrude("MountPlate", plate_profile, PLATE_THICKNESS)
socket_profile = s3d.rect(SOCKET_WIDTH, SOCKET_DEPTH, chamfer=SOCKET_CHAMFER)
socket = s3d.extrude("SocketTool", socket_profile, PLATE_THICKNESS + PLATE_THICKNESS)
socket = s3d.at(socket, x=0, y=0, z=PLATE_THICKNESS - SOCKET_HEIGHT)
s3d.cut(plate, socket)
s3d.hole(plate, HOLE_DIAMETER, depth=HOLE_DEPTH, on=s3d.grid(HOLE_COUNT, 1, HOLE_SPACING))
s3d.at(plate, x=0, y=TAB_HEIGHT / 2)
