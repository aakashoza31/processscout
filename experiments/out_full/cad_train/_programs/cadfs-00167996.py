import sand3d as s3d
OUTER_WIDTH = 609.6
OUTER_HEIGHT = 508.0
PLATE_DEPTH = 12.7
SLOT_WIDTH = 19.05
SLOT_HEIGHT = 429.63
SLOT_RADIUS = 6.35
plate = s3d.box("Plate", OUTER_WIDTH, OUTER_HEIGHT, PLATE_DEPTH)
slot = s3d.at(s3d.extrude("Slot cutter", s3d.rect(SLOT_WIDTH, SLOT_HEIGHT, r=SLOT_RADIUS), 3 * PLATE_DEPTH), x=0, y=0, z=-PLATE_DEPTH)
s3d.cut(plate, slot)