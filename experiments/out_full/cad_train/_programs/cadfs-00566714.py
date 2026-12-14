import sand3d as s3d

OUTER_RADIUS = 34.29
INNER_RADIUS = 28.575
BODY_LENGTH = 101.6
BOTTOM_THICKNESS = 3.175
GROOVE_DEPTH = 6.35
GROOVE_INNER_RADIUS = 28.575
GROOVE_OUTER_RADIUS = 31.75
SLOT_WIDTH = 3.175
SLOT_DEPTH = 6.35

body = s3d.cylinder("Body", 2 * OUTER_RADIUS, BODY_LENGTH)
s3d.hole(body, 2 * INNER_RADIUS, depth=BODY_LENGTH - BOTTOM_THICKNESS)
groove = s3d.tube("Groove", 2 * GROOVE_OUTER_RADIUS, 2 * GROOVE_INNER_RADIUS, GROOVE_DEPTH)
groove = s3d.at(groove, z=BOTTOM_THICKNESS)
s3d.cut(body, groove)

slot_length = OUTER_RADIUS - INNER_RADIUS
slot_center_radius = (INNER_RADIUS + OUTER_RADIUS) / 2
slot = s3d.box("RimSlot", slot_length, SLOT_WIDTH, SLOT_DEPTH)
slot = s3d.at(slot, x=slot_center_radius, z=BODY_LENGTH - SLOT_DEPTH)
slots = [s3d.transform(s3d.copy(slot), rz=angle) for angle in (0, 90, 180, 270)]
s3d.cut(body, slots)
s3d.delete(slot)