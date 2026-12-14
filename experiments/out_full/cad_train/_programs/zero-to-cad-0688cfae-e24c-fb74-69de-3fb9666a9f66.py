import sand3d as s3d

OUTER_WIDTH = 80.0
OUTER_HEIGHT = 100.0
DEPTH = 12.0
THICKNESS = 2.0
SLOT_WIDTH = 6.0
SLOT_HEIGHT = 80.0
SLOT_SPACING = 8.0
NUM_SLOTS = 5
CHAMFER = 1.0
MOUNT_HOLE_DIAMETER = 4.5
MOUNT_HOLE_HEAD_DIAMETER = 8.0
MOUNT_HOLE_HEAD_ANGLE = 90
MOUNT_HOLE_OFFSET_Y = 30.0

body = s3d.box("RelayRack", OUTER_WIDTH, OUTER_HEIGHT, DEPTH)
inner_width = OUTER_WIDTH - 2 * THICKNESS
inner_height = OUTER_HEIGHT - 2 * THICKNESS
inner_depth = DEPTH - 2 * THICKNESS
cavity = s3d.at(s3d.box("cavity", inner_width, inner_height, inner_depth), z=THICKNESS)
s3d.cut(body, cavity)
slot_pitch = SLOT_WIDTH + SLOT_SPACING
slot_total_width = NUM_SLOTS * SLOT_WIDTH + (NUM_SLOTS - 1) * SLOT_SPACING
slots = s3d.at(s3d.box("slot", SLOT_WIDTH, SLOT_HEIGHT, DEPTH), on=s3d.grid(NUM_SLOTS, 1, slot_pitch).move(x=-slot_total_width / 2 + SLOT_WIDTH / 2))
s3d.cut(body, slots)