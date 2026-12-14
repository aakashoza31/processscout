import sand3d as s3d

DIAMETER = 79.98
THICKNESS = 10
SLOT_LENGTH = 18
SLOT_WIDTH = 3.5
SLOT_OFFSET = 23
NOTCH_DIAMETER = 20
NOTCH_OFFSET = 47.5

plate = s3d.extrude("round plate", s3d.circle(DIAMETER), THICKNESS)
slot = s3d.at(s3d.extrude("slot tool", s3d.rect(SLOT_LENGTH, SLOT_WIDTH), THICKNESS + 2), x=SLOT_OFFSET, z=-1)
notch = s3d.at(s3d.extrude("edge notch tool", s3d.circle(NOTCH_DIAMETER), THICKNESS + 2), x=NOTCH_OFFSET, z=-1)
s3d.cut(plate, slot, notch)
