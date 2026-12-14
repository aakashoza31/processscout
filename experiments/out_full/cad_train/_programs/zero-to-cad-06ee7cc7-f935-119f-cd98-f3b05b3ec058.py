import sand3d as s3d

BASE_LENGTH = 80.0
BASE_WIDTH = 30.0
BASE_THICKNESS = 5.0
SLOT_WIDTH = 10.0
SLOT_DEPTH = 12.0
TAB_HEIGHT = 20.0
TAB_WIDTH = 20.0
TAB_SPACING = 10.0
EDGE_CHAMFER = 0.8
HOLE_DIAMETER = 4.0
HOLE_SPACING_X = 15.0
HOLE_SPACING_Y = 20.0
HOLE_ROWS = 2
HOLE_COLUMNS = 3
HOLE_DEPTH = 3.0

base = s3d.extrude("base", s3d.rect(BASE_LENGTH, BASE_WIDTH, chamfer=EDGE_CHAMFER), BASE_THICKNESS)
s3d.pocket(base, s3d.rect(SLOT_WIDTH, SLOT_DEPTH, chamfer=EDGE_CHAMFER), depth=BASE_THICKNESS)
tab_offset = (TAB_SPACING + TAB_WIDTH) / 2
tabs = s3d.at(s3d.extrude("tab", s3d.rect(TAB_WIDTH, TAB_WIDTH, chamfer=EDGE_CHAMFER), TAB_HEIGHT), on=[s3d.Frame((-tab_offset, 0, 0)), s3d.Frame((tab_offset, 0, 0))])
s3d.join(base, tabs)
s3d.hole(base, HOLE_DIAMETER, depth=HOLE_DEPTH, on=s3d.grid(HOLE_COLUMNS, HOLE_ROWS, HOLE_SPACING_X, HOLE_SPACING_Y))