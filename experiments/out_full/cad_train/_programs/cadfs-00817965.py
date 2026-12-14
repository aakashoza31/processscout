import sand3d as s3d

SMALL_RADIUS = 25.0
LARGE_RADIUS = 40.0
BODY_LENGTH = 25.0
SLOT_HALF_WIDTH = 12.5
SLOT_OUTER_Y = 16.5
SLOT_INNER_Y = 10.0
SLOT_DEPTH = 10.0
RECESS_RADIUS = 20.0
RECESS_DEPTH = 15.0

body = s3d.cone("LoftedBody", 2 * SMALL_RADIUS, BODY_LENGTH, d2=2 * LARGE_RADIUS)
slot_width = 2 * SLOT_HALF_WIDTH
slot_height = SLOT_OUTER_Y - SLOT_INNER_Y
slot_center = (SLOT_OUTER_Y + SLOT_INNER_Y) / 2
slots = s3d.at(s3d.box("slot", slot_width, slot_height, SLOT_DEPTH), on=s3d.grid(1, 2, 0, 2 * slot_center))
s3d.cut(body, slots)
recess = s3d.at(s3d.cylinder("recess", 2 * RECESS_RADIUS, RECESS_DEPTH), z=BODY_LENGTH - RECESS_DEPTH)
s3d.cut(body, recess)