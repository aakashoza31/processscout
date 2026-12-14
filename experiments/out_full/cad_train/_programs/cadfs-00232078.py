import sand3d as s3d

BODY_HALF_WIDTH = 25
BODY_HALF_LENGTH = 58
BODY_DEPTH = 17.9
SLOT_WIDTH = 4
SLOT_HEIGHT = 3
SLOT_SPACING = 4
SLOT_CUT_DEPTH = 0.5
SLOT_1_Y = -49.79
SLOT_2_Y = -37.79
SLOT_BOTTOM_Z = 4.19
CUTTER_OVERRUN = 0.1

body = s3d.box("Body", 2 * BODY_HALF_WIDTH, 2 * BODY_HALF_LENGTH, BODY_DEPTH)
cutter = s3d.box("Slot cutter", SLOT_CUT_DEPTH + CUTTER_OVERRUN, SLOT_WIDTH, SLOT_HEIGHT)
cutter = s3d.at(cutter, x=BODY_HALF_WIDTH - SLOT_CUT_DEPTH / 2 + CUTTER_OVERRUN / 2, y=SLOT_1_Y + SLOT_WIDTH / 2, z=SLOT_BOTTOM_Z)
cutter_2 = s3d.at(s3d.copy(cutter), y=SLOT_2_Y + SLOT_WIDTH / 2)
body = s3d.cut(body, cutter, cutter_2)
s3d.delete(cutter)