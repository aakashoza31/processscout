import sand3d as s3d

OUTER_RADIUS = 50.8
BODY_OFFSET = 25.4
BODY_DEPTH = 88.63
SLOT_HALF_WIDTH = 9.46
SLOT_HALF_LENGTH = 35.5
SLOT_DEPTH = 50.8

body = s3d.cylinder("Body", 2 * OUTER_RADIUS, BODY_DEPTH)
pocket_tool = s3d.at(s3d.box("Slot cutter", 2 * SLOT_HALF_WIDTH, 2 * SLOT_HALF_LENGTH, SLOT_DEPTH), z=BODY_DEPTH - SLOT_DEPTH)
s3d.cut(body, pocket_tool)
s3d.delete(pocket_tool)