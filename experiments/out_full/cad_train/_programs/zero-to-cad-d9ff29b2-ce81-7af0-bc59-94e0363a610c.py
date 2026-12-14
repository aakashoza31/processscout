import sand3d as s3d
import math
OUTER_DIAMETER = 80.0
INNER_DIAMETER = 50.0
SOCKET_LENGTH = 70.0
SHOULDER_DIAMETER = 60.0
SHOULDER_LENGTH = 15.0
LIP_CHAMFER = 2.0
TURNED_BORE_DIAMETER = 30.0
TURNED_BORE_LENGTH = 20.0
KEYWAY_WIDTH = 8.0
KEYWAY_DEPTH = 5.0
KEYWAY_LENGTH = SOCKET_LENGTH - 10.0
outer_radius = OUTER_DIAMETER / 2
inner_radius = INNER_DIAMETER / 2
shoulder_radius = SHOULDER_DIAMETER / 2
slope_length = math.sqrt((outer_radius - shoulder_radius) ** 2 + SHOULDER_LENGTH ** 2)
r_offset = LIP_CHAMFER * (outer_radius - shoulder_radius) / slope_length
z_offset = LIP_CHAMFER * SHOULDER_LENGTH / slope_length
socket = s3d.revolve("Socket", [(inner_radius, 0), (outer_radius, 0), (outer_radius, SOCKET_LENGTH - SHOULDER_LENGTH), (shoulder_radius - r_offset, SOCKET_LENGTH - z_offset), (shoulder_radius - LIP_CHAMFER, SOCKET_LENGTH), (inner_radius, SOCKET_LENGTH)])
clearance = KEYWAY_DEPTH / 100
cutter = s3d.at(s3d.box("Keyway cutter", KEYWAY_WIDTH + 2 * clearance, KEYWAY_DEPTH, KEYWAY_LENGTH + 2 * clearance), x=outer_radius - KEYWAY_WIDTH / 2, z=-clearance)
s3d.cut(socket, cutter)