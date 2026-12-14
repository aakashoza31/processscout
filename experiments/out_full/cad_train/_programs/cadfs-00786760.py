import sand3d as s3d

OUTER_LENGTH = 220.0
OUTER_WIDTH = 2.0 * 16.86
EXTRUSION_DEPTH = 87.8
EXTRUSION_OFFSET = 25.0
SLOT_LENGTH = 60.0
SLOT_WIDTH = 2.0 * 11.32
SLOT_CORNER_RADIUS = 5.0
SLOT_CENTER_OFFSET = 73.75

body = s3d.box("ExtrudedBody", OUTER_LENGTH, OUTER_WIDTH, EXTRUSION_DEPTH)
s3d.at(body, z=0)
slots = s3d.extrude("slots", s3d.rect(SLOT_LENGTH, SLOT_WIDTH, r=SLOT_CORNER_RADIUS), EXTRUSION_DEPTH + 20.0)
s3d.at(slots, x=-SLOT_CENTER_OFFSET, z=-10.0)
s3d.cut(body, s3d.copy(slots))
s3d.at(slots, x=SLOT_CENTER_OFFSET)
s3d.cut(body, slots)