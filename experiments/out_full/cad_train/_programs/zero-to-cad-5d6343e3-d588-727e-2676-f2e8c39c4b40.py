import sand3d as s3d

BOX_WIDTH = 10
BOX_DEPTH = 10
BOX_HEIGHT = 2
SLOT_LENGTH = 5
SLOT_WIDTH = 2

part = s3d.box("Part", BOX_WIDTH, BOX_DEPTH, BOX_HEIGHT)
cutter = s3d.extrude("Slot cutter", s3d.slot(SLOT_LENGTH, SLOT_WIDTH), 3 * BOX_HEIGHT)
cutter = s3d.at(cutter, z=-BOX_HEIGHT)
s3d.cut(part, cutter)
