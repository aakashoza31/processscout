import sand3d as s3d

OUTER_DIAMETER = 80.0
WALL_THICKNESS = 2.0
INNER_DIAMETER = OUTER_DIAMETER - 2 * WALL_THICKNESS
SOCKET_HEIGHT = 40.0
SLOT_WIDTH = 6.0
SLOT_HEIGHT = 12.0
SLOT_OFFSET = 10.0
MOUNT_HOLE_DIAMETER = 4.0
MOUNT_HOLE_SPACING = 30.0
RIB_THICKNESS = 2.0
RIB_HEIGHT = 8.0
EDGE_CHAMFER = 0.8
SLOT_CHAMFER = 0.5

socket = s3d.tube("Socket", OUTER_DIAMETER, INNER_DIAMETER, SOCKET_HEIGHT)
slot = s3d.at(s3d.box("Key slot cutter", SLOT_WIDTH, SLOT_HEIGHT, SOCKET_HEIGHT + WALL_THICKNESS + EDGE_CHAMFER + SLOT_CHAMFER), x=OUTER_DIAMETER / 2 - SLOT_WIDTH / 2, y=SLOT_OFFSET + SLOT_HEIGHT / 2, z=-(WALL_THICKNESS + EDGE_CHAMFER + SLOT_CHAMFER) / 2)
s3d.cut(socket, slot)
rib_length = SOCKET_HEIGHT - RIB_HEIGHT
rib = s3d.extrude("Internal rib", s3d.rect(RIB_THICKNESS, rib_length), RIB_HEIGHT)
rib_a = s3d.at(s3d.copy(rib), x=INNER_DIAMETER / 2 - RIB_THICKNESS / 2, y=-rib_length / 2)
rib_b = s3d.at(rib, x=-(INNER_DIAMETER / 2 - RIB_THICKNESS / 2), y=rib_length / 2, rz=180)
s3d.join(socket, rib_a, rib_b)
s3d.chamfer(socket, EDGE_CHAMFER, edges="all", angle=30)