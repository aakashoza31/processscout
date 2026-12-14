import sand3d as s3d

PLATE_LENGTH = 140
PLATE_HEIGHT = 40
PLATE_THICKNESS = 3
SLOT_CENTER_SPACING = 120
SLOT_RADIUS = 2.5

plate = s3d.box("Plate", PLATE_LENGTH, PLATE_THICKNESS, PLATE_HEIGHT)
slot = s3d.extrude("Slot cutter", s3d.slot(SLOT_CENTER_SPACING + SLOT_RADIUS * 2, SLOT_RADIUS * 2), PLATE_THICKNESS * 3, both=True)
slot = s3d.at(slot, rx=90, x=0, y=0, z=8)
slot2 = s3d.at(s3d.copy(slot), z=32)
s3d.cut(plate, slot, slot2)