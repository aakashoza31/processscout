import sand3d as s3d
BASE_WIDTH = 80.0
BASE_HEIGHT = 50.0
BASE_THICKNESS = 12.0
CAVITY_WIDTH = 60.0
CAVITY_HEIGHT = 30.0
CAVITY_DEPTH = 6.0
SLOT_WIDTH = 6.0
SLOT_LENGTH = 30.0
SLOT_SPACING = 25.0
HOLE_DIAMETER = 4.0
HOLE_HEAD_DIAMETER = 8.0
HOLE_HEAD_ANGLE = 90
RIB_WIDTH = 8.0
RIB_THICKNESS = 4.0
RIB_MARGIN = 5.0
EDGE_CHAMFER = 0.8
base = s3d.box("ConverterBracket", BASE_WIDTH, BASE_HEIGHT, BASE_THICKNESS)
s3d.pocket(base, s3d.rect(CAVITY_WIDTH, CAVITY_HEIGHT), depth=CAVITY_DEPTH)
slots = s3d.at(s3d.box("slot cutter", SLOT_WIDTH, SLOT_LENGTH, BASE_THICKNESS), on=s3d.grid(3, 1, SLOT_SPACING))
s3d.cut(base, slots)
underside = s3d.Frame((0, 0, 0), normal=(0, 0, -1))
s3d.hole(base, HOLE_DIAMETER, csk=(HOLE_HEAD_DIAMETER, HOLE_HEAD_ANGLE), on=s3d.grid(3, 1, SLOT_SPACING, on=underside))
rib = s3d.box("rib", RIB_WIDTH, BASE_HEIGHT - 2 * RIB_MARGIN, RIB_THICKNESS)
s3d.join(base, rib)
s3d.chamfer(base, EDGE_CHAMFER)