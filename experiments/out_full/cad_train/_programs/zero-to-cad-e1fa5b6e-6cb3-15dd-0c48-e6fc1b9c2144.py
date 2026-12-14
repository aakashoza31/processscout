import sand3d as s3d

PLATE_LENGTH = 80.0
PLATE_WIDTH = 50.0
PLATE_THICKNESS = 4.0
RIM_WIDTH = 2.0
MARGIN = 8.0
HOLE_DIAMETER = 6.0
COUNTERSINK_DIAMETER = 10.0
COUNTERSINK_ANGLE = 82.0
COL_COUNT = 4
ROW_COUNT = 4
TAB_WIDTH = 10.0
TAB_THICKNESS = 3.0
TAB_MARGIN = 4.0
TAB_HOLE_DIAMETER = 4.0
RIB_WIDTH = 12.0
RIB_THICKNESS = 4.0
CHAMFER_SIZE = 0.5

outer = s3d.box("rim blank", PLATE_LENGTH, PLATE_WIDTH, PLATE_THICKNESS)
opening = s3d.at(s3d.box("rim opening", PLATE_LENGTH - 2 * RIM_WIDTH, PLATE_WIDTH - 2 * RIM_WIDTH, PLATE_THICKNESS + 2 * CHAMFER_SIZE + 2), z=-CHAMFER_SIZE - 1)
s3d.cut(outer, opening)
s3d.chamfer(outer, CHAMFER_SIZE)
rib = s3d.at(s3d.box("rib", RIB_WIDTH, PLATE_LENGTH, RIB_THICKNESS))
top_tab = s3d.at(s3d.box("top tab", PLATE_LENGTH - 2 * TAB_MARGIN, TAB_WIDTH, TAB_THICKNESS), y=PLATE_WIDTH / 2 + TAB_THICKNESS / 2)
bottom_tab = s3d.at(s3d.box("bottom tab", PLATE_LENGTH - 2 * TAB_MARGIN, TAB_WIDTH, TAB_THICKNESS), y=-PLATE_WIDTH / 2 - TAB_THICKNESS / 2)
left_tab = s3d.at(s3d.box("left tab", TAB_WIDTH, PLATE_WIDTH - 2 * TAB_MARGIN, TAB_THICKNESS), x=-PLATE_LENGTH / 2 - TAB_THICKNESS / 2)
right_tab = s3d.at(s3d.box("right tab", TAB_WIDTH, PLATE_WIDTH - 2 * TAB_MARGIN, TAB_THICKNESS), x=PLATE_LENGTH / 2 + TAB_THICKNESS / 2)
s3d.join(outer, rib, top_tab, bottom_tab, left_tab, right_tab)
hole_spacing_x = (PLATE_LENGTH - 2 * MARGIN) / (COL_COUNT - 1)
hole_spacing_y = (PLATE_WIDTH - 2 * MARGIN) / (ROW_COUNT - 1)
s3d.hole(outer, HOLE_DIAMETER, depth=PLATE_THICKNESS + 2 * CHAMFER_SIZE + 2, csk=(COUNTERSINK_DIAMETER, COUNTERSINK_ANGLE), on=s3d.grid(COL_COUNT, ROW_COUNT, hole_spacing_x, hole_spacing_y).move(x=PLATE_LENGTH / 2, y=PLATE_WIDTH / 2))
tab_hole_spacing = (PLATE_LENGTH - 2 * TAB_MARGIN) / 3
tab_frames = s3d.grid(3, 1, tab_hole_spacing, 0)
s3d.hole(outer, TAB_HOLE_DIAMETER, depth=PLATE_THICKNESS + 2 * CHAMFER_SIZE + 2, on=tab_frames.move(y=PLATE_WIDTH / 2 + TAB_THICKNESS / 2))
s3d.hole(outer, TAB_HOLE_DIAMETER, depth=PLATE_THICKNESS + 2 * CHAMFER_SIZE + 2, on=tab_frames.move(y=-PLATE_WIDTH / 2 - TAB_THICKNESS / 2))