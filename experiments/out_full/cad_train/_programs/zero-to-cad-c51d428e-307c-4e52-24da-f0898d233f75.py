import sand3d as s3d
ENCLOSURE_LENGTH = 80.0
ENCLOSURE_WIDTH = 50.0
ENCLOSURE_HEIGHT = 30.0
WALL_THICKNESS = 2.0
RIB_THICKNESS = 6.0
RIB_HEIGHT = 10.0
RIB_SPACING = 20.0
SOCKET_WIDTH = 20.0
SOCKET_HEIGHT = 10.0
SOCKET_CHAMFER = 1.0
CLEARANCE = 0.2
OVERLAP = 1.0

rib_length = WALL_THICKNESS + RIB_HEIGHT + OVERLAP
enclosure_bottom = rib_length
base = s3d.at(s3d.box("Enclosure", ENCLOSURE_LENGTH, ENCLOSURE_WIDTH, ENCLOSURE_HEIGHT), z=enclosure_bottom)
cavity = s3d.at(s3d.box("Cavity", ENCLOSURE_LENGTH - 2 * WALL_THICKNESS, ENCLOSURE_WIDTH - 2 * WALL_THICKNESS, ENCLOSURE_HEIGHT - 2 * WALL_THICKNESS), z=enclosure_bottom + WALL_THICKNESS)
s3d.cut(base, cavity)
ribs = s3d.at(s3d.box("Rib", ENCLOSURE_LENGTH + 2 * OVERLAP, RIB_THICKNESS, rib_length), y=-RIB_SPACING / 2)
rib_pair = s3d.at(s3d.copy(ribs), y=RIB_SPACING)
s3d.join(base, ribs, rib_pair)
socket_depth = WALL_THICKNESS + CLEARANCE + WALL_THICKNESS + CLEARANCE
socket = s3d.at(s3d.box("Socket cutter", SOCKET_WIDTH, socket_depth, SOCKET_HEIGHT), y=ENCLOSURE_WIDTH / 2 - (WALL_THICKNESS + CLEARANCE) / 2, z=enclosure_bottom + ENCLOSURE_HEIGHT / 2 - SOCKET_HEIGHT / 2)
s3d.cut(base, socket)
s3d.chamfer(base, SOCKET_CHAMFER, edges="side")