import sand3d as s3d

PLATE_WIDTH = 70.0
PLATE_DEPTH = 30.0
PLATE_THICKNESS = 5.0
SLOT_LENGTH = 40.0
SLOT_HEIGHT = 10.0
SLOT_COUNT = 3
SLOT_SPACING = 12.0
STAMP_DIAMETER = 12.0
STAMP_DEPTH = 1.0

plate = s3d.box("Plate", PLATE_WIDTH, PLATE_DEPTH, PLATE_THICKNESS)
slots = s3d.extrude("slot cutter", s3d.slot(SLOT_LENGTH, SLOT_HEIGHT), PLATE_THICKNESS)
s3d.cut(plate, s3d.at(slots, on=s3d.grid(SLOT_COUNT, 1, SLOT_SPACING)))
s3d.pocket(plate, s3d.circle(STAMP_DIAMETER), depth=STAMP_DEPTH, on=plate.face("top"))