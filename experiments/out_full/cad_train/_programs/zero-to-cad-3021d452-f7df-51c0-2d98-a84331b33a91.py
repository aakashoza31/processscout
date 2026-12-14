import sand3d as s3d

LENGTH = 80.0
WIDTH = 30.0
THICKNESS = 8.0
HINGE_RADIUS = 10.0
FILLET_RADIUS = 2.0
RIB_HEIGHT = 4.0
RIB_WIDTH = 20.0
RIB_THICKNESS = 2.0
RIB_FILLET = 0.5
HOLE_DIAMETER = 4.0
HOLE_DEPTH = THICKNESS - 1.0
HOLE_SPACING = 20.0
SLOT_LEN = 8.0
SLOT_WID = 4.0
SLOT_ROWS = 2
SLOT_COLS = 3
SLOT_PITCH_X = 15.0
SLOT_PITCH_Y = 10.0
TAB_WIDTH = 12.0
TAB_LENGTH = 20.0
TAB_THICKNESS = 3.0
TAB_HOLE_DIA = 3.0
POCKET_LEN = 30.0
POCKET_WID = 12.0
POCKET_DEPTH = 3.0
CHAMFER_DIST = 1.0

base = s3d.extrude("Base", s3d.rect(LENGTH, WIDTH, chamfer=CHAMFER_DIST), THICKNESS)
s3d.hole(base, HINGE_RADIUS * 2, on=(LENGTH / 2 - HINGE_RADIUS, 0), depth=THICKNESS)
rib = s3d.extrude("Rib", s3d.rect(RIB_WIDTH, RIB_THICKNESS), RIB_HEIGHT)
rib = s3d.fillet(rib, RIB_FILLET)
rib = s3d.at(rib, x=-LENGTH / 4, z=THICKNESS)
s3d.join(base, rib)
s3d.hole(base, HOLE_DIAMETER, on=s3d.grid(2, 2, HOLE_SPACING, WIDTH / 2 - HOLE_DIAMETER), depth=HOLE_DEPTH)
slots = s3d.extrude("Slot cutter", s3d.slot(SLOT_LEN, SLOT_WID), THICKNESS / 4)
s3d.cut(base, s3d.at(slots, on=s3d.grid(SLOT_COLS, SLOT_ROWS, SLOT_PITCH_X, SLOT_PITCH_Y), z=THICKNESS - THICKNESS / 4))
tab_x = -LENGTH / 2 + TAB_LENGTH / 2
tab = s3d.extrude("Tab", s3d.rect(TAB_LENGTH, TAB_WIDTH), TAB_THICKNESS)
tab = s3d.at(tab, x=tab_x)
s3d.join(base, tab)
s3d.hole(base, TAB_HOLE_DIA, on=(tab_x, 0), depth=TAB_THICKNESS)
s3d.pocket(base, s3d.rect(POCKET_LEN, POCKET_WID), depth=POCKET_DEPTH, on=base.face("top"))