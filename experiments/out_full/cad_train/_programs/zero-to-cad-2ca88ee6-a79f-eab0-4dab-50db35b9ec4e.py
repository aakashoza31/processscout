import sand3d as s3d

SOCKET_DIAMETER = 30.0
SOCKET_HEIGHT = 40.0
RIB_THICKNESS = 2.0
RIB_HEIGHT = 3.0
SOCKET_COUNT = 4
SPACING_XY = 50.0
CHAMFER_SIZE = 1.0
PLATE_MARGIN = 10.0
PLATE_THICKNESS = 5.0
PLATE_WIDTH = (SOCKET_COUNT - 1) * SPACING_XY + SOCKET_DIAMETER + 2 * PLATE_MARGIN
PLATE_DEPTH = SOCKET_DIAMETER + 2 * PLATE_MARGIN

plate = s3d.box("BasePlate", PLATE_WIDTH, PLATE_DEPTH, PLATE_THICKNESS)
sockets = []

def socket(pattern, x):
    body = s3d.cylinder("SocketBody", SOCKET_DIAMETER, SOCKET_HEIGHT)
    s3d.chamfer(body, CHAMFER_SIZE, edges="bottom")
    body = s3d.at(body, x=x, z=PLATE_THICKNESS)
    ribs = []
    for pos in pattern:
        rib = s3d.cylinder("SocketRib", SOCKET_DIAMETER + 2 * RIB_THICKNESS, RIB_HEIGHT)
        ribs.append(s3d.at(rib, x=x, z=PLATE_THICKNESS + pos * SOCKET_HEIGHT - RIB_HEIGHT / 2))
    s3d.join(body, ribs)
    return body

sockets.append(socket([0.2, 0.5, 0.8], -75.0))
sockets.append(socket([0.15, 0.45, 0.75, 0.95], -25.0))
sockets.append(socket([0.3, 0.6], 25.0))
sockets.append(socket([0.1, 0.4, 0.7, 0.9], 75.0))
s3d.join(plate, sockets)