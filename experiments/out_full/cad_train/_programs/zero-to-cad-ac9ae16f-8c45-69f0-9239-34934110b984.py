import sand3d as s3d
OUTER_RADIUS = 40.0
INNER_RADIUS = 30.0
THICKNESS = 2.0
SLOT_WIDTH = 8.0
SLOT_DEPTH = 6.0
CHAMFER_SIZE = 0.5
plate = s3d.extrude("Plate", s3d.circle(OUTER_RADIUS * 2), THICKNESS)
s3d.hole(plate, INNER_RADIUS * 2)
slot = s3d.at(s3d.extrude("Slot tool", s3d.rect(SLOT_WIDTH, SLOT_DEPTH), THICKNESS), x=OUTER_RADIUS - SLOT_DEPTH / 2)
s3d.cut(plate, slot)