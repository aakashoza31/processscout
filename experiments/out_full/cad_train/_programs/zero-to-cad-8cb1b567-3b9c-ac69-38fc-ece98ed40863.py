import sand3d as s3d

BOX_WIDTH = 40
BOX_DEPTH = 30
BOX_HEIGHT = 5
SLOT_LENGTH = 20
SLOT_WIDTH = 5
SLOT_ANGLE = 0
SLOT_EXTRUSION = 2

base = s3d.box("Part", BOX_WIDTH, BOX_DEPTH, BOX_HEIGHT)
slot = s3d.extrude("Slot", s3d.slot(SLOT_LENGTH, SLOT_WIDTH), SLOT_EXTRUSION, on=base.face("top"))
s3d.join(base, slot)