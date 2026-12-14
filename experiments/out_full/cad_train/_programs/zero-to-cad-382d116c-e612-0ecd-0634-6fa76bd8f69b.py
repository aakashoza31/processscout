import sand3d as s3d

PLATE_WIDTH = 80.0
PLATE_DEPTH = 60.0
PLATE_THICKNESS = 5.0
CORNER_FILLET = 3.0
EDGE_CHAMFER = 0.5
SLOT_LEG_WIDTH = 8.0
SLOT_LEG_LENGTH = 30.0
HOLE_DIAMETER = 6.0
HOLE_DEPTH = 3.0

plate = s3d.extrude("Plate", s3d.rect(PLATE_WIDTH, PLATE_DEPTH, r=CORNER_FILLET), PLATE_THICKNESS)
horizontal_slot = s3d.extrude("Horizontal slot cutter", s3d.rect(SLOT_LEG_LENGTH, SLOT_LEG_WIDTH), PLATE_THICKNESS)
vertical_slot = s3d.extrude("Vertical slot cutter", s3d.rect(SLOT_LEG_WIDTH, SLOT_LEG_LENGTH), PLATE_THICKNESS)
s3d.cut(plate, horizontal_slot, vertical_slot)
s3d.hole(plate, HOLE_DIAMETER, depth=HOLE_DEPTH, on=[(-20, -15), (0, -15), (20, -15), (-10, 10), (10, 10)])
s3d.chamfer(plate, EDGE_CHAMFER, edges="top")