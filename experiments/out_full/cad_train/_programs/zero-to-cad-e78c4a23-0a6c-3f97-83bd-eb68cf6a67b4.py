import sand3d as s3d
import math

PLATE_LENGTH = 100.0
PLATE_WIDTH = 80.0
PLATE_THICKNESS = 5.0
CORNER_RADIUS = 4.0
CENTRAL_HOLE_DIAMETER = 30.0
TAB_LENGTH = 20.0
TAB_WIDTH = 12.0
TAB_THICKNESS = PLATE_THICKNESS
RIB_WIDTH = 6.0
RIB_THICKNESS = 4.0
HOLE_DIAMETER = 6.0
COUNTERSINK_DIAMETER = 10.0
COUNTERSINK_ANGLE = 82.0
HOLE_ROWS = 2
HOLES_PER_ROW = 5
ROW_SPACING = 30.0
EDGE_MARGIN = 15.0
CHAMFER_SIZE = 1.0

base = s3d.extrude("base", s3d.rect(PLATE_LENGTH, PLATE_WIDTH, chamfer=CHAMFER_SIZE), PLATE_THICKNESS)
tabs = [
    s3d.at(s3d.box("tab", TAB_LENGTH, TAB_WIDTH, TAB_THICKNESS), x=0, y=PLATE_WIDTH / 2 + TAB_WIDTH / 2),
    s3d.at(s3d.box("tab", TAB_LENGTH, TAB_WIDTH, TAB_THICKNESS), x=0, y=-PLATE_WIDTH / 2 - TAB_WIDTH / 2),
    s3d.at(s3d.box("tab", TAB_WIDTH, TAB_LENGTH, TAB_THICKNESS), x=-PLATE_LENGTH / 2 - TAB_WIDTH / 2, y=0),
    s3d.at(s3d.box("tab", TAB_WIDTH, TAB_LENGTH, TAB_THICKNESS), x=PLATE_LENGTH / 2 + TAB_WIDTH / 2, y=0),
]
horizontal_rib = s3d.at(s3d.box("horizontal rib", PLATE_LENGTH - 2 * EDGE_MARGIN, RIB_WIDTH, RIB_THICKNESS), z=PLATE_THICKNESS - RIB_THICKNESS)
vertical_rib = s3d.at(s3d.box("vertical rib", RIB_WIDTH, PLATE_WIDTH - 2 * EDGE_MARGIN, RIB_THICKNESS), z=PLATE_THICKNESS - RIB_THICKNESS)
s3d.join(base, tabs, horizontal_rib, vertical_rib)
s3d.hole(base, CENTRAL_HOLE_DIAMETER)
col_spacing = (PLATE_LENGTH - 2 * EDGE_MARGIN) / (HOLES_PER_ROW - 1)
first_row = s3d.grid(HOLES_PER_ROW, 1, col_spacing).move(x=-PLATE_LENGTH / 2 + EDGE_MARGIN, y=-ROW_SPACING / 2)
second_row = s3d.grid(HOLES_PER_ROW - 1, 1, col_spacing).move(x=-PLATE_LENGTH / 2 + EDGE_MARGIN + col_spacing / 2, y=ROW_SPACING / 2)
s3d.hole(base, HOLE_DIAMETER, csk=(COUNTERSINK_DIAMETER, COUNTERSINK_ANGLE), on=[*first_row, *second_row])