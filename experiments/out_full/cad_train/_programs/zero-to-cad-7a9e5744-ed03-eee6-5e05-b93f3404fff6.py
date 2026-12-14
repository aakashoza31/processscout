import sand3d as s3d
BODY_DIAMETER = 80.0
BODY_LENGTH = 100.0
WALL_THICKNESS = 5.0
CAVITY_DIAMETER = 40.0
PORT_DIAMETER = 20.0
PORT_OFFSET = 30.0
MOUNT_HOLE_DIA = 8.0
MOUNT_SPACING = 60.0
RIB_WIDTH = 8.0
RIB_HEIGHT = 12.0
RIB_THICKNESS = 5.0
RIB_COUNT = 6
SLOT_WIDTH = 12.0
SLOT_LENGTH = 30.0
body = s3d.cylinder("Body", BODY_DIAMETER, BODY_LENGTH)
inner = s3d.at(s3d.cylinder("Inner cavity", BODY_DIAMETER - 2 * WALL_THICKNESS, BODY_LENGTH - 2 * WALL_THICKNESS), z=WALL_THICKNESS)
s3d.cut(body, inner)
ports = s3d.at(s3d.cylinder("Side port", PORT_DIAMETER, BODY_DIAMETER + 2 * WALL_THICKNESS), ry=90, on=s3d.ring(2, PORT_OFFSET, start=90, angle=180))
s3d.cut(body, ports)
s3d.hole(body, MOUNT_HOLE_DIA, on=s3d.grid(2, 1, MOUNT_SPACING))
slot = s3d.at(s3d.box("Slot cutter", SLOT_WIDTH, SLOT_LENGTH, BODY_LENGTH), y=BODY_DIAMETER / 2 + WALL_THICKNESS / 2 - SLOT_LENGTH / 2, z=-BODY_LENGTH / 2)
s3d.cut(body, slot)
ribs = s3d.at(s3d.box("External ribs", RIB_WIDTH, RIB_HEIGHT, RIB_THICKNESS), z=(BODY_LENGTH - RIB_THICKNESS) / 2, on=s3d.ring(RIB_COUNT, BODY_DIAMETER / 2 - WALL_THICKNESS - RIB_THICKNESS / 2))
s3d.join(body, ribs)