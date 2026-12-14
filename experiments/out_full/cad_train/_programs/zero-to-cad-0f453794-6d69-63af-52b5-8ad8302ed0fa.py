import sand3d as s3d

DIAMETER = 90
THICKNESS = 13
GROOVE_RADIUS = 42.5
GROOVE_WIDTH = 1.2
GROOVE_DEPTH = 0.6
SLOT_COUNT = 12
SLOT_RADIUS = 23
SLOT_LENGTH = 10
SLOT_WIDTH = 1.6
SLOT_DEPTH = 1.2

base = s3d.cylinder("disk", DIAMETER, THICKNESS)
groove_tool = s3d.cylinder("groove outer", 2 * GROOVE_RADIUS + GROOVE_WIDTH, GROOVE_DEPTH)
groove_core = s3d.cylinder("groove core", 2 * GROOVE_RADIUS - GROOVE_WIDTH, GROOVE_DEPTH)
groove = s3d.cut(groove_tool, groove_core)
groove = s3d.at(groove, z=THICKNESS - GROOVE_DEPTH)
s3d.cut(base, groove)
slots = s3d.extrude("slot", s3d.slot(SLOT_LENGTH, SLOT_WIDTH), SLOT_DEPTH)
slots = s3d.at(slots, rz=90, z=THICKNESS - SLOT_DEPTH, on=s3d.ring(SLOT_COUNT, SLOT_RADIUS, start=15))
s3d.cut(base, slots)
