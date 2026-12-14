import sand3d as s3d

PLATE_WIDTH = 70.0
PLATE_DEPTH = 30.0
PLATE_THICKNESS = 2.5
CHAMFER_DISTANCE = 0.8
TAB_WIDTH = 10.0
TAB_HEIGHT = 15.0
RIB_THICKNESS = 3.0
RIB_SPACING = 20.0
RIB_HEIGHT = 4.0
HOLE1_OFFSET_X = -20.0
HOLE1_OFFSET_Y = 0.0
HOLE1_DIAMETER = 4.0
HOLE2_OFFSET_X = 20.0
HOLE2_OFFSET_Y = 0.0
HOLE2_DIAMETER = 4.0

base = s3d.box("Plate", PLATE_WIDTH, PLATE_DEPTH, PLATE_THICKNESS)
tab = s3d.box("Tab", TAB_WIDTH, TAB_HEIGHT, PLATE_THICKNESS)
tab = s3d.chamfer(tab, CHAMFER_DISTANCE, edges="top")
tab_x = PLATE_WIDTH / 2 + TAB_WIDTH / 2
right_tab = s3d.at(s3d.copy(tab), x=tab_x)
left_tab = s3d.at(tab, x=-tab_x)
s3d.join(base, right_tab, left_tab)
slots = s3d.box("Slot cutter", RIB_THICKNESS, RIB_HEIGHT, PLATE_THICKNESS)
slots = s3d.at(slots, on=s3d.grid(2, 1, RIB_SPACING))
s3d.cut(base, slots)
s3d.hole(base, HOLE1_DIAMETER, on=(HOLE1_OFFSET_X, HOLE1_OFFSET_Y))
s3d.hole(base, HOLE2_DIAMETER, on=(HOLE2_OFFSET_X, HOLE2_OFFSET_Y))