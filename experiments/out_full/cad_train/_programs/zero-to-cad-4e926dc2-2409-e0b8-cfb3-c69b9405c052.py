import sand3d as s3d

BASE_LENGTH = 80.0
BASE_WIDTH = 40.0
BASE_THICKNESS = 6.0
RIB_WIDTH = 6.0
RIB_HEIGHT = 4.0
RIB_OFFSET = 8.0
POCKET_LENGTH = 30.0
POCKET_WIDTH = 20.0
POCKET_DEPTH = 2.0
SLOT_WIDTH = 4.0
SLOT_LENGTH = 20.0
SLOT_OFFSET = 12.0
HOLE_DIAMETER = 8.5
CBORE_DIAMETER = 13.5
CBORE_DEPTH = 5.0
HOLE_SPACING = 20.0
HOLE_START_OFFSET = 20.0
EDGE_CHAMFER = 1.0

base = s3d.box("Base", BASE_LENGTH, BASE_WIDTH, BASE_THICKNESS)
rib_length = BASE_WIDTH - 2 * RIB_OFFSET
left_rib = s3d.at(s3d.box("Left rib", RIB_WIDTH, rib_length, RIB_HEIGHT), x=-BASE_LENGTH / 2 + RIB_OFFSET)
right_rib = s3d.at(s3d.box("Right rib", RIB_WIDTH, rib_length, RIB_HEIGHT), x=BASE_LENGTH / 2 - RIB_OFFSET)
s3d.join(base, left_rib, right_rib)
s3d.pocket(base, s3d.rect(POCKET_LENGTH, POCKET_WIDTH), depth=POCKET_DEPTH, on=base.face("top"))
slot_x = BASE_LENGTH / 2 - RIB_OFFSET - SLOT_OFFSET
slot_tool = s3d.at(s3d.extrude("Cable slot cutter", s3d.rect(SLOT_WIDTH, SLOT_LENGTH), BASE_THICKNESS), x=slot_x)
s3d.cut(base, slot_tool)
s3d.hole(base, HOLE_DIAMETER, on=s3d.grid(4, 1, HOLE_SPACING).move(x=HOLE_START_OFFSET / 2), cbore=(CBORE_DIAMETER, CBORE_DEPTH))
s3d.chamfer(base, EDGE_CHAMFER, angle=89.9)