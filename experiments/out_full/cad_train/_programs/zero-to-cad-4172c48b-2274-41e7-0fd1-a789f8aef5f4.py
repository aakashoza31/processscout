import sand3d as s3d

LENGTH = 80.0
WIDTH = 20.0
THICKNESS = 8.0
RIB_DEPTH = 2.0
RIB_WIDTH = 3.0
RIB_SPACING = 4.0
SLOT_LENGTH = 30.0
SLOT_WIDTH = 5.0
HOLE_DIAMETER = 6.0
CHAMFER_DIST = 0.5
MARGIN_FROM_END = 10.0

base = s3d.box("Base", LENGTH, WIDTH, THICKNESS)
s3d.hole(base, HOLE_DIAMETER, on=(-LENGTH / 2 + MARGIN_FROM_END + HOLE_DIAMETER, 0))
slot = s3d.box("SlotCutter", SLOT_LENGTH, SLOT_WIDTH, THICKNESS)
s3d.cut(base, s3d.at(slot, x=-LENGTH / 2 + MARGIN_FROM_END + SLOT_LENGTH / 2))
groove = s3d.box("UndersideGroove", RIB_WIDTH, RIB_DEPTH, RIB_DEPTH)
grooves = s3d.at(groove, on=s3d.grid(10, 1, RIB_WIDTH + RIB_SPACING).move(x=-LENGTH / 2 + MARGIN_FROM_END + RIB_WIDTH / 2), z=-RIB_DEPTH + RIB_DEPTH / 2)
s3d.cut(base, grooves)
s3d.chamfer(base, CHAMFER_DIST, edges="top")