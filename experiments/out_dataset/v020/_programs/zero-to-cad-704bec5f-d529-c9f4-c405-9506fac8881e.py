import sand3d as s3d

BASE_WIDTH = 70.0
BASE_DEPTH = 30.0
BASE_THICKNESS = 5.0
TAB_WIDTH = 25.0
TAB_DEPTH = 20.0
TAB_HEIGHT = 8.0
CHAMFER_DIST = 0.8
HOLE_POSITION_X = 35.0
HOLE_DIAMETER = 4.0
HOLE_CBORE_DIAMETER = 6.0
HOLE_CBORE_DEPTH = 3.0
SLOT_WIDTH = 5.0
SLOT_LENGTH = 15.0
SLOT_OFFSET = 5.0

base = s3d.box("Part", BASE_WIDTH, BASE_DEPTH, BASE_THICKNESS)
tab_y = BASE_DEPTH / 2 - TAB_DEPTH / 2
tab = s3d.at(s3d.box("Tab", TAB_WIDTH, TAB_DEPTH, TAB_HEIGHT), y=tab_y, z=BASE_THICKNESS)
s3d.join(base, tab)
hole_x = HOLE_POSITION_X - BASE_WIDTH / 2
s3d.hole(base, HOLE_DIAMETER, on=(hole_x, 0), cbore=(HOLE_CBORE_DIAMETER, HOLE_CBORE_DEPTH))
slot_y = tab_y + SLOT_OFFSET
slot = s3d.at(s3d.box("Slot tool", SLOT_WIDTH, SLOT_LENGTH, TAB_HEIGHT), y=slot_y, z=BASE_THICKNESS)
s3d.cut(base, slot)
s3d.chamfer(base, CHAMFER_DIST, edges="bottom")