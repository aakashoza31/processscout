import sand3d as s3d

SIDE = 50.8
SLOT_LEFT = -30.74
SLOT_RIGHT = -19.67
SLOT_BOTTOM = 24.44
SLOT_TOP = 50.79
SLOT_DEPTH = 53.848

solid = s3d.box("Solid", SIDE, SIDE, SIDE)
slot_width = SLOT_RIGHT - SLOT_LEFT
slot_height = SLOT_TOP - SLOT_BOTTOM
slot_x = (SLOT_LEFT + SLOT_RIGHT) / 2 + SIDE / 2
slot_y = (SLOT_BOTTOM + SLOT_TOP) / 2 - SIDE / 2
cutter = s3d.at(s3d.extrude("SlotCutter", s3d.rect(slot_width, slot_height), SLOT_DEPTH), x=slot_x, y=slot_y)
s3d.cut(solid, cutter)