import sand3d as s3d

PLATE_WIDTH = 60.0
PLATE_DEPTH = 60.0
PLATE_THICKNESS = 20.0
SEAT_RADIUS = 15.0
SEAT_DEPTH = 12.0
SLOT_WIDTH = 5.0
SLOT_LENGTH = 40.0
FILLET_RADIUS = 3.0
CHAMFER_SIZE = 0.5

plate = s3d.box("Plate", PLATE_WIDTH, PLATE_DEPTH, PLATE_THICKNESS)
plate = s3d.hole(plate, SEAT_RADIUS * 2, depth=SEAT_DEPTH, on=plate.face("top"))
slot = s3d.at(s3d.extrude("slot cutter", s3d.rect(SLOT_LENGTH, SLOT_WIDTH), PLATE_THICKNESS * 1.1), z=-PLATE_THICKNESS / 10)
plate = s3d.cut(plate, slot)
cross_slot = s3d.at(s3d.extrude("cross slot cutter", s3d.rect(SLOT_WIDTH, SLOT_LENGTH), PLATE_THICKNESS * 1.1), z=-PLATE_THICKNESS / 10)
plate = s3d.cut(plate, cross_slot)