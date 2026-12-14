import sand3d as s3d

PLATE_WIDTH = 80.0
PLATE_DEPTH = 60.0
PLATE_THICK = 6.0
TAB_WIDTH = 20.0
TAB_HEIGHT = 20.0
ISLAND_RADIUS = 20.0
ISLAND_DEPTH = 2.0
SLOT_LENGTH = 30.0
SLOT_WIDTH = 6.0
SLOT_OFFSET = 5.0
COUNTERSINK_ANGLE = 82.0
HOLE_DIA = 6.0
COUNTERSINK_DIA = 10.0
HOLE_ROWS = 2
HOLE_COLS = 2
HOLE_SPACING_X = 25.0
HOLE_SPACING_Y = 20.0
EDGE_CHAMFER = 0.8

plate = s3d.at(s3d.box("base_plate", PLATE_WIDTH, PLATE_DEPTH, PLATE_THICK), x=-TAB_WIDTH / 2)
tab = s3d.at(s3d.box("tab", TAB_WIDTH, TAB_HEIGHT, PLATE_THICK), x=PLATE_WIDTH / 2, z=PLATE_THICK / 2)
s3d.join(plate, tab)
s3d.chamfer(plate, EDGE_CHAMFER, angle=30)

hole_frames = s3d.grid(HOLE_COLS, HOLE_ROWS, HOLE_SPACING_X, HOLE_SPACING_Y).move(x=-TAB_WIDTH / 2)
s3d.hole(plate, COUNTERSINK_DIA, on=hole_frames)
s3d.hole(plate, COUNTERSINK_DIA, on=[(-TAB_WIDTH / 2, HOLE_SPACING_Y * 1.5)])

slot_x = PLATE_WIDTH / 2 - SLOT_OFFSET - SLOT_WIDTH / 2 - TAB_WIDTH / 2
slot = s3d.extrude("slot", s3d.slot(SLOT_LENGTH, SLOT_WIDTH), PLATE_THICK + TAB_HEIGHT + ISLAND_DEPTH)
slot = s3d.at(slot, x=slot_x, z=PLATE_THICK / 2 - (PLATE_THICK + TAB_HEIGHT + ISLAND_DEPTH) / 2)
s3d.cut(plate, slot)

recess = s3d.cylinder("island_recess", ISLAND_RADIUS * 2, ISLAND_DEPTH)
recess = s3d.at(recess, x=-TAB_WIDTH / 2, z=PLATE_THICK - ISLAND_DEPTH)
s3d.cut(plate, recess)