import sand3d as s3d

OVERALL_WIDTH = 80.0
OVERALL_HEIGHT = 80.0
PLATE_THICKNESS = 4.0
FIN_THICKNESS = 2.0
FIN_SPACING = 6.0
BORDER = 10.0
TAB_WIDTH = 30.0
TAB_HEIGHT = 30.0
TAB_THICKNESS = 6.0
CHAMFER_DIST = 1.0
HOLE_DIAMETER = 3.0
HOLE_OFFSET = 10.0

plate = s3d.box("Plate", OVERALL_WIDTH, OVERALL_HEIGHT, PLATE_THICKNESS)
# The source's centred array is subsequently offset by its start coordinates.
# Its 10 by 10 bars overlap along Y, so only the distinct X strips remain.
slots = s3d.extrude("Slot tool", s3d.rect(FIN_THICKNESS, OVERALL_HEIGHT - 2 * BORDER), PLATE_THICKNESS + 2.0)
slots = s3d.at(slots, on=s3d.grid(10, 1, FIN_SPACING).move(x=-OVERALL_WIDTH / 2 + BORDER - (9 * FIN_SPACING) / 2))
s3d.cut(plate, slots)

tab = s3d.box("Mounting tab", TAB_WIDTH, TAB_HEIGHT, TAB_THICKNESS)
s3d.hole(tab, HOLE_DIAMETER, on=s3d.grid(2, 2, 2 * HOLE_OFFSET, 2 * HOLE_OFFSET))
s3d.join(plate, tab)
s3d.chamfer(plate, CHAMFER_DIST, edges="top")