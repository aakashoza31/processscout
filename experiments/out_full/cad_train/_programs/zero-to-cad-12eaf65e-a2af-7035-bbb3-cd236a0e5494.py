import sand3d as s3d

OVERALL_WIDTH = 70.0
OVERALL_HEIGHT = 90.0
THICKNESS = 4.0
HUB_DIAMETER = 20.0
SLOT_LENGTH = 30.0
SLOT_WIDTH = 4.0
SLOT_SPACING = 10.0
NUM_SLOTS = 5
BEVEL_DISTANCE = 2.0
CHAMFER_DISTANCE = 0.5
RIB_WIDTH = 6.0
RIB_OFFSET_FROM_CENTER = 4.0

leaf = s3d.extrude("Leaf", s3d.rect(OVERALL_WIDTH, OVERALL_HEIGHT, chamfer=BEVEL_DISTANCE), THICKNESS)
slot_x_offset = HUB_DIAMETER / 2 + SLOT_LENGTH / 2 + 2
slot_tools = s3d.at(s3d.extrude("Slot cutter", s3d.rect(SLOT_LENGTH, SLOT_WIDTH), THICKNESS * 3), on=s3d.grid(2, NUM_SLOTS, 2 * slot_x_offset, SLOT_WIDTH + SLOT_SPACING), z=-THICKNESS)
s3d.cut(leaf, slot_tools)
s3d.chamfer(leaf, CHAMFER_DISTANCE, edges="top")