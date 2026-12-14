import sand3d as s3d

WIDTH = 80.0
DEPTH = 60.0
THICKNESS = 8.0
POCKET_WIDTH = 50.0
POCKET_DEPTH = 30.0
TAB_WIDTH = 10.0
TAB_HEIGHT = 20.0
HOLE_DIAMETER = 4.0
HOLE_OFFSET_X = 25.0
HOLE_OFFSET_Y = 15.0
OUTER_CHAMFER = 1.0
POCKET_DEPTH_OFFSET = 5.0

plate = s3d.box("plate", WIDTH, DEPTH, THICKNESS)
tab = s3d.at(s3d.box("tab", TAB_WIDTH, TAB_HEIGHT, THICKNESS), x=WIDTH / 2 + TAB_WIDTH / 2)
plate = s3d.join(plate, tab)
s3d.chamfer(plate, OUTER_CHAMFER)
s3d.pocket(plate, s3d.rect(POCKET_WIDTH, POCKET_DEPTH), depth=THICKNESS - POCKET_DEPTH_OFFSET, on=plate.face("top"))
s3d.hole(plate, HOLE_DIAMETER, on=s3d.grid(2, 2, 2 * HOLE_OFFSET_X, 2 * HOLE_OFFSET_Y))