import sand3d as s3d

BODY_RADIUS = 10.9855
BODY_LENGTH = 75.184
END_FILLET_RADIUS = 0.552
SLOT_WIDTH = 12.7
SLOT_BOTTOM_OFFSET = 0.1905
SLOT_HEIGHT = 3.175
SLOT_DEPTH = 10.922

body = s3d.cylinder("Part", BODY_RADIUS * 2, BODY_LENGTH)
s3d.fillet(body, END_FILLET_RADIUS, edges="top bottom")
slot = s3d.box("Slot cutter", SLOT_WIDTH, SLOT_HEIGHT, SLOT_DEPTH)
slot = s3d.at(slot, y=SLOT_BOTTOM_OFFSET + SLOT_HEIGHT / 2, z=BODY_LENGTH - SLOT_DEPTH)
s3d.cut(body, slot)