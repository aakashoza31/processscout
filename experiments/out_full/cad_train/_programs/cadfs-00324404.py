import sand3d as s3d

OUTER_WIDTH = 25.4
CORNER_RADIUS = 3.1496
SLOT_WIDTH = 5.32 - (-4.3434)
SLOT_CENTER_OFFSET = (5.32 + (-4.3434)) / 2.0
SLOT_INNER_WALL = 10.4902
SLOT_DEPTH = OUTER_WIDTH / 2 - SLOT_INNER_WALL
SLOT_END_RADIUS = 1.1051
BORE_RADIUS = 2.6035
EXTRUSION_LENGTH = 425.0

body = s3d.extrude("Extruded_Profile", s3d.rect(OUTER_WIDTH, OUTER_WIDTH, r=CORNER_RADIUS), EXTRUSION_LENGTH)
frames = s3d.ring(4, 0)
mouth = s3d.extrude("Slot_mouth", s3d.rect(SLOT_WIDTH, SLOT_END_RADIUS), EXTRUSION_LENGTH + 2)
mouths = s3d.at(mouth, x=SLOT_CENTER_OFFSET, y=OUTER_WIDTH / 2 - SLOT_END_RADIUS / 2, z=-1, on=frames)
s3d.cut(body, mouths)
rounded_end = s3d.cylinder("Slot_end", SLOT_END_RADIUS * 2, EXTRUSION_LENGTH + 2)
ends = s3d.at(rounded_end, x=SLOT_CENTER_OFFSET, y=SLOT_INNER_WALL, z=-1, on=frames)
s3d.cut(body, ends)
s3d.hole(body, BORE_RADIUS * 2)
