import sand3d as s3d
LENGTH = 80.0
WIDTH = 30.0
THICKNESS = 8.0
SLOT_WIDTH = 8.0
SLOT_LENGTH = 20.0
SLOT_SPACING = 12.0
NUM_SLOTS = 3
EDGE_FILLET = 1.0
PIN_DIAMETER = 6.0
MOUNT_HOLE_DIA = 4.0
MOUNT_OFFSET = 10.0
RIB_HEIGHT = 3.0
RIB_WIDTH = WIDTH * 0.6
TOTAL_SLOT_REGION = NUM_SLOTS * SLOT_LENGTH + (NUM_SLOTS - 1) * SLOT_SPACING
SLOT_START = -TOTAL_SLOT_REGION / 2 + SLOT_LENGTH / 2
plate = s3d.extrude("base plate", s3d.rect(LENGTH, WIDTH, r=EDGE_FILLET), THICKNESS)
slot_tool = s3d.extrude("slot cutter", s3d.rect(SLOT_LENGTH, SLOT_WIDTH, r=EDGE_FILLET), THICKNESS + 2 * EDGE_FILLET)
slots = s3d.at(slot_tool, on=s3d.grid(NUM_SLOTS, 1, SLOT_LENGTH + SLOT_SPACING))
s3d.cut(plate, slots)
rib = s3d.at(s3d.extrude("reinforcement rib", s3d.rect(LENGTH, RIB_WIDTH), RIB_HEIGHT), z=THICKNESS)
s3d.join(plate, rib)