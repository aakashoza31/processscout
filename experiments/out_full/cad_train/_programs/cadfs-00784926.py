import sand3d as s3d

BODY_WIDTH = 130.0
BODY_DEPTH = 60.0
POCKET_WIDTH = 110.0
POCKET_DEPTH = 50.0
POCKET_CORNER_RADIUS = 7.0
SLOT_LEFT = -24.0
SLOT_RIGHT = 65.0
SLOT_WIDTH = 40.0
SLOT_DEPTH = 4.0

part = s3d.box("Part", BODY_WIDTH, BODY_WIDTH, BODY_DEPTH)
pocket = s3d.extrude("PocketCutter", s3d.rect(POCKET_WIDTH, POCKET_WIDTH, r=POCKET_CORNER_RADIUS), POCKET_DEPTH + 1)
pocket = s3d.at(pocket, z=BODY_DEPTH - POCKET_DEPTH)
s3d.cut(part, pocket)
slot_width_x = SLOT_RIGHT - SLOT_LEFT
slot_center_x = (SLOT_LEFT + SLOT_RIGHT) / 2
slot = s3d.extrude("SlotCutter", s3d.rect(slot_width_x, SLOT_WIDTH), SLOT_DEPTH + 1)
slot = s3d.at(slot, x=slot_center_x, z=BODY_DEPTH - SLOT_DEPTH)
s3d.cut(part, slot)