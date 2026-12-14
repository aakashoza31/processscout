import sand3d as s3d

OUTER_DIAMETER = 7.9375
OVERALL_LENGTH = 159.45
SLOT_HALF_WIDTH = 2.38
SLOT_LOWER_Y = 3.175
SLOT_UPPER_Y = 3.97
SLOT_DEPTH = 25.4
HOLE_RADIUS = 1.7272
HOLE_DEPTH = 6.35

body = s3d.cylinder("Body", OUTER_DIAMETER, OVERALL_LENGTH)
slot_width = 2 * SLOT_HALF_WIDTH
slot_height = SLOT_UPPER_Y - SLOT_LOWER_Y
slot = s3d.at(s3d.box("slot", slot_width, slot_height, SLOT_DEPTH), y=SLOT_LOWER_Y + slot_height / 2, z=OVERALL_LENGTH - SLOT_DEPTH)
s3d.cut(body, slot)
s3d.hole(body, 2 * HOLE_RADIUS, depth=HOLE_DEPTH, on=s3d.Frame((0, 0, OVERALL_LENGTH)))
s3d.hole(body, 2 * HOLE_RADIUS, depth=HOLE_DEPTH, on=s3d.Frame((0, 0, 0), normal=(0, 0, -1)))