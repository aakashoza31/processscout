import sand3d as s3d
OUTER_RADIUS = 50
PLATE_THICKNESS = 4
RECESS_RADIUS = 25.75
RECESS_DEPTH = 1
SLOT_HALF_WIDTH = 14
SLOT_START = 15
SLOT_END = 55
SLOT_DEPTH = 2
BEVEL_WIDTH = 1
BEVEL_ANGLE = 75
plate = s3d.cylinder("Plate", 2 * OUTER_RADIUS, PLATE_THICKNESS)
s3d.hole(plate, 2 * RECESS_RADIUS, depth=RECESS_DEPTH, on=plate.face("top"))
s3d.pocket(plate, s3d.rect(2 * SLOT_HALF_WIDTH, SLOT_END - SLOT_START), depth=SLOT_DEPTH, on=plate.face("top").move(y=(SLOT_START + SLOT_END) / 2))
