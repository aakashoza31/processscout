import sand3d as s3d

OVERALL_WIDTH = 80.0
OVERALL_HEIGHT = 60.0
THICKNESS = 12.0
OUTER_RADIUS = 8.0
TAB_WIDTH = 20.0
TAB_HEIGHT = 15.0
SLOT_WIDTH = 6.0
SLOT_HEIGHT = 30.0
SLOT_SPACING = 20.0
SLOT_OFFSET_Y = 5.0
FILLET_RADIUS = 2.0
CHAMFER = 1.0

plate = s3d.extrude("DoubleSlitBracket", s3d.rect(OVERALL_WIDTH, OVERALL_HEIGHT, r=FILLET_RADIUS), THICKNESS)
plate = s3d.chamfer(plate, CHAMFER, edges="top bottom")
cutter = s3d.extrude("slot cutter", s3d.slot(SLOT_HEIGHT, SLOT_WIDTH), THICKNESS + 2 * CHAMFER)
cutter = s3d.at(cutter, rz=90)
cutters = s3d.at(cutter, on=s3d.grid(2, 1, SLOT_SPACING).move(y=SLOT_OFFSET_Y, z=-CHAMFER))
plate = s3d.cut(plate, cutters)