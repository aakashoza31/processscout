import sand3d as s3d
OUTER_HALF_WIDTH = 20.0
INNER_HALF_WIDTH = 15.0
OUTER_TOP = 17.5
OUTER_BOTTOM = -17.5
INNER_BOTTOM = -11.25
HALF_LENGTH = 125.0
SLOT_END_CENTER = 107.5
SLOT_RADIUS = 5.0
SLOT_CUT_DEPTH = 25.0
RELIEF_HALF_WIDTH = 15.0
RELIEF_INNER_END = 85.0

section = s3d.poly([(-OUTER_HALF_WIDTH, OUTER_BOTTOM), (OUTER_HALF_WIDTH, OUTER_BOTTOM), (OUTER_HALF_WIDTH, OUTER_TOP), (INNER_HALF_WIDTH, OUTER_TOP), (INNER_HALF_WIDTH, INNER_BOTTOM), (-INNER_HALF_WIDTH, INNER_BOTTOM), (-INNER_HALF_WIDTH, OUTER_TOP), (-OUTER_HALF_WIDTH, OUTER_TOP)])
body = s3d.extrude("Channel", section, 2 * HALF_LENGTH)
slot_tool = s3d.extrude("Slot cutter", s3d.slot(2 * SLOT_END_CENTER + 2 * SLOT_RADIUS, 2 * SLOT_RADIUS), SLOT_CUT_DEPTH, both=True)
right_slot = s3d.transform(s3d.copy(slot_tool), x=(OUTER_HALF_WIDTH + INNER_HALF_WIDTH) / 2, z=HALF_LENGTH, ry=90)
left_slot = s3d.transform(slot_tool, x=-(OUTER_HALF_WIDTH + INNER_HALF_WIDTH) / 2, z=HALF_LENGTH, ry=90)
s3d.cut(body, right_slot, left_slot)
relief_length = HALF_LENGTH - RELIEF_INNER_END
relief = s3d.box("End relief cutter", 2 * RELIEF_HALF_WIDTH, OUTER_TOP - OUTER_BOTTOM + 10.0, relief_length)
relief_a = s3d.at(s3d.copy(relief), z=relief_length / 2)
relief_b = s3d.at(relief, z=2 * HALF_LENGTH - relief_length / 2)
s3d.cut(body, relief_a, relief_b)