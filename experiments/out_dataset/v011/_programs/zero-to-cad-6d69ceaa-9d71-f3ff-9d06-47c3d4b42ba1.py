import sand3d as s3d

PLATE_WIDTH = 80.0
PLATE_DEPTH = 30.0
PLATE_THICKNESS = 5.0
TAB_HEIGHT = 20.0
TAB_WIDTH = 30.0
TAB_EXTENSION = 15.0
CORNER_CHAMFER = 2.0
BOLT_HOLE_DIAMETER = 5.0
BOLT_HEAD_DIAMETER = 9.0
BOLT_HEAD_DEPTH = 4.0
BOLT_HOLE_OFFSET_X = 0.0
BOLT_HOLE_OFFSET_Y = -10.0
RIB_HEIGHT = 2.0
RIB_WIDTH = 20.0
RIB_DEPTH = 10.0
SLOT_WIDTH = 8.0
SLOT_DEPTH = 10.0
INTERLOCK_OVERLAP = 1.0

base_y = -(PLATE_DEPTH + TAB_EXTENSION) / 2
base = s3d.at(s3d.extrude("lower plate chamfer", s3d.rect(PLATE_WIDTH - 2 * CORNER_CHAMFER, PLATE_DEPTH - 2 * CORNER_CHAMFER), CORNER_CHAMFER, taper=-45), y=base_y)
upper = s3d.at(s3d.box("upper plate", PLATE_WIDTH, PLATE_DEPTH, PLATE_THICKNESS - CORNER_CHAMFER), y=base_y, z=CORNER_CHAMFER)
s3d.join(base, upper)
TAB_BOTTOM = PLATE_THICKNESS - INTERLOCK_OVERLAP
TAB_TOP = TAB_BOTTOM + TAB_HEIGHT
tab_center_y = PLATE_DEPTH / 2 + TAB_EXTENSION / 2 - (PLATE_DEPTH + TAB_EXTENSION) / 2
tab = s3d.at(s3d.box("tab", TAB_WIDTH, TAB_EXTENSION, TAB_HEIGHT), y=tab_center_y, z=TAB_BOTTOM)
s3d.join(base, tab)
slot = s3d.at(s3d.box("slot cutter", SLOT_WIDTH, TAB_HEIGHT, SLOT_DEPTH), y=tab_center_y, z=TAB_TOP - SLOT_DEPTH)
s3d.cut(base, slot)
hole_y = tab_center_y + BOLT_HOLE_OFFSET_Y
s3d.hole(base, BOLT_HOLE_DIAMETER, on=(BOLT_HOLE_OFFSET_X, hole_y), cbore=(BOLT_HEAD_DIAMETER, BOLT_HEAD_DEPTH))
pocket = s3d.at(s3d.box("underside pocket cutter", RIB_WIDTH, RIB_DEPTH, RIB_HEIGHT), x=-PLATE_WIDTH / 4, y=base_y - PLATE_DEPTH / 4)
s3d.cut(base, pocket)