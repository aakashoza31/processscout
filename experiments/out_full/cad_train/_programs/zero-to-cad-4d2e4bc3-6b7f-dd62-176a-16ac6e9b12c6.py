import sand3d as s3d

OVERALL_DIAMETER = 40.0
KNOB_LENGTH = 30.0
WALL_THICKNESS = 3.0
LED_DIAMETER = 12.0
LED_DEPTH = 4.0
CHAMFER_SIZE = 0.8
BORE_DIAMETER = 10.0
BORE_LENGTH = 25.0
SLOT_WIDTH = 6.0
SLOT_LENGTH = 15.0
SLOT_OFFSET = 8.0

body = s3d.tube("Knob", OVERALL_DIAMETER, OVERALL_DIAMETER - 2 * WALL_THICKNESS, KNOB_LENGTH)
body = s3d.at(body, rx=90, y=KNOB_LENGTH / 2, z=OVERALL_DIAMETER / 2)
slot_depth = WALL_THICKNESS + 2.0
slot = s3d.box("Slot cutter", slot_depth, SLOT_LENGTH, SLOT_WIDTH)
slot = s3d.at(slot, x=OVERALL_DIAMETER / 2 - slot_depth / 2, y=SLOT_OFFSET, z=OVERALL_DIAMETER / 2)
other_slot = s3d.copy(slot)
other_slot = s3d.at(other_slot, x=-(OVERALL_DIAMETER / 2 - slot_depth / 2), y=-SLOT_OFFSET, z=OVERALL_DIAMETER / 2)
s3d.cut(body, slot, other_slot)
s3d.chamfer(body, CHAMFER_SIZE / 2, angle=45)
