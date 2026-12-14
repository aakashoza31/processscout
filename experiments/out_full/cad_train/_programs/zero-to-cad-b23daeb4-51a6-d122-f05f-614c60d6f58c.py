import sand3d as s3d

OUTER_DIAMETER = 80.0
INNER_DIAMETER = 30.0
THICKNESS = 15.0
CHAMFER_DISTANCE = 1.0
CENTRAL_HOLE_DIAMETER = 8.0
HEX_SOCKET_FLAT_TO_FLAT = 10.0
HEX_SOCKET_DEPTH = 5.0
HOLE_PATTERN_RADIUS = 35.0
HOLE_COUNT = 12
TOP_RIB_WIDTH = 20.0
TOP_RIB_LENGTH = 10.0
TOP_RIB_HEIGHT = 5.0

base = s3d.cylinder("Base", OUTER_DIAMETER, THICKNESS)
s3d.hole(base, INNER_DIAMETER, depth=THICKNESS)
socket_profile = s3d.polygon(6, HEX_SOCKET_FLAT_TO_FLAT / (3 ** 0.5 / 2))
socket = s3d.extrude("HexSocket", socket_profile, HEX_SOCKET_DEPTH)
socket = s3d.at(socket, z=THICKNESS - HEX_SOCKET_DEPTH, rz=30)
sockets = s3d.at(socket, on=s3d.ring(HOLE_COUNT, HOLE_PATTERN_RADIUS))
s3d.cut(base, sockets)
rib = s3d.extrude("TopRib", s3d.rect(TOP_RIB_WIDTH, TOP_RIB_LENGTH, chamfer=CHAMFER_DISTANCE), TOP_RIB_HEIGHT)
rib = s3d.at(rib, y=OUTER_DIAMETER / 4, z=THICKNESS)
s3d.join(base, rib)