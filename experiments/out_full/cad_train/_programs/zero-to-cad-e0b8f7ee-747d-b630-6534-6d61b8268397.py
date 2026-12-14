import sand3d as s3d

BOX_LENGTH = 20
BOX_WIDTH = 20
BOX_HEIGHT = 5
SLOT_LENGTH = 10
SLOT_WIDTH = 3
SLOT_ANGLE = 90

part = s3d.box("Part", BOX_LENGTH, BOX_WIDTH, BOX_HEIGHT)
slot = s3d.extrude("SlotCutter", s3d.slot(SLOT_LENGTH, SLOT_WIDTH), BOX_HEIGHT + 2 * (BOX_HEIGHT / 5))
slot = s3d.at(slot, rz=SLOT_ANGLE)
s3d.cut(part, slot)