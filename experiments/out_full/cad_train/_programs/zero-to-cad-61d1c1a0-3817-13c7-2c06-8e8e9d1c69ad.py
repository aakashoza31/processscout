import sand3d as s3d
BASE_RADIUS = 20
SHOULDER_RADIUS = 25
SOCKET_RADIUS = 30
SOCKET_LENGTH = 70
SOCKET_WALL_THICKNESS = 5
SHOULDER_LENGTH = 20
CHAMFER = 2
CLEARANCE_HOLE_DIAMETER = 8
CLEARANCE_HOLE_OFFSET = 5
shoulder_bottom_z = SOCKET_LENGTH - SOCKET_WALL_THICKNESS - SHOULDER_LENGTH
shoulder_top_z = SOCKET_LENGTH - SOCKET_WALL_THICKNESS
hole_z = shoulder_bottom_z + SHOULDER_LENGTH / 2
hole_center_x = SHOULDER_RADIUS + CLEARANCE_HOLE_OFFSET
socket = s3d.revolve("XMountSocket", [(0, 0), (BASE_RADIUS, 0), (BASE_RADIUS, shoulder_bottom_z), (SHOULDER_RADIUS, shoulder_bottom_z), (SHOULDER_RADIUS, shoulder_top_z), (SOCKET_RADIUS, shoulder_top_z), (SOCKET_RADIUS, SOCKET_LENGTH), (0, SOCKET_LENGTH)])
s3d.chamfer(socket, CHAMFER, angle=1)
s3d.hole(socket, CLEARANCE_HOLE_DIAMETER, depth=SOCKET_RADIUS * 2, on=s3d.Frame((hole_center_x, 0, hole_z), normal=(1, 0, 0)))