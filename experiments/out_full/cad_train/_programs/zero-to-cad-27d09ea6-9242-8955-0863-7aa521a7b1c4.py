import sand3d as s3d
WIDTH = 80.0
DEPTH = 20.0
THICKNESS = 6.0
RIB_WIDTH = 30.0
RIB_LENGTH = 60.0
RIB_HEIGHT = 4.0
SLOT_WIDTH = 3.0
SLOT_LENGTH = 12.0
SLOT_COUNT = 5
SLOT_SPACING = 12.0
SLOT_DEPTH = 20.0
CBORE_HOLE_DIAMETER = 4.0
CBORE_DIAMETER = 7.0
CBORE_DEPTH = 3.0
CHAMFER = 0.8
FILLET = 0.4
TAB_WIDTH = 10.0
TAB_HEIGHT = 4.0
TAB_THICKNESS = 2.0
TAB_HOLE_DIAMETER = 2.0
base = s3d.at(s3d.extrude("Base", s3d.rect(WIDTH, DEPTH, chamfer=CHAMFER), THICKNESS), x=1)
rib = s3d.at(s3d.box("Rib", RIB_WIDTH, RIB_LENGTH, RIB_HEIGHT), x=1, z=THICKNESS)
s3d.fillet(rib, FILLET, edges="top")
s3d.join(base, rib)
slots = s3d.at(s3d.box("Slot cutter", SLOT_WIDTH, SLOT_DEPTH, SLOT_LENGTH), on=s3d.grid(SLOT_COUNT, 1, SLOT_SPACING).move(x=1, y=RIB_LENGTH / 2 - SLOT_DEPTH / 2), z=THICKNESS / 2 + RIB_HEIGHT / 2 - SLOT_LENGTH / 2 + THICKNESS / 2)
s3d.cut(base, slots)
tab_x = 1 - (WIDTH / 2 + TAB_THICKNESS / 2)
tab = s3d.at(s3d.box("Tab", TAB_THICKNESS, TAB_WIDTH, TAB_HEIGHT), x=tab_x, z=THICKNESS / 2 - TAB_HEIGHT / 2)
s3d.join(base, tab)
s3d.hole(base, TAB_HOLE_DIAMETER, on=s3d.Frame((tab_x, 0, THICKNESS / 2), normal=(1, 0, 0)), depth=TAB_THICKNESS + FILLET * 2)
s3d.hole(base, CBORE_HOLE_DIAMETER, cbore=(CBORE_DIAMETER, CBORE_DEPTH), on=(1, 0))