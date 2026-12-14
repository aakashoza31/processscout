import sand3d as s3d
OUTER_DIAMETER = 80.0
INNER_DIAMETER = 30.0
BASE_THICKNESS = 5.0
EDGE_CHAMFER = 0.8
ANNULUS_HEIGHT = 4.0
ANNULUS_WIDTH = 5.0
ANNULUS_THICKNESS = 8.0
ANNULUS_FILLET = 0.5
SOCKET_WIDTH = 12.0
SOCKET_DEPTH = 20.0
SOCKET_HEIGHT = 4.0
base = s3d.cylinder("washer base", OUTER_DIAMETER, BASE_THICKNESS)
s3d.hole(base, INNER_DIAMETER)
sockets = s3d.extrude("socket cutters", s3d.rect(SOCKET_WIDTH, SOCKET_DEPTH), SOCKET_HEIGHT)
sockets = s3d.at(sockets, x=OUTER_DIAMETER / 2 - SOCKET_WIDTH / 2, z=BASE_THICKNESS / 2)
s3d.cut(base, sockets)
disk = s3d.extrude("raised disk", s3d.circle(OUTER_DIAMETER - 2 * ANNULUS_WIDTH), ANNULUS_HEIGHT, taper=45)
disk = s3d.at(disk, z=BASE_THICKNESS)
s3d.join(base, disk)