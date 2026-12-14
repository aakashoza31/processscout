import sand3d as s3d

STRAP_LENGTH = 80.0
STRAP_WIDTH = 15.0
STRAP_THICKNESS = 6.0
RIB_WIDTH = 2.0
RIB_HEIGHT = 4.0
RIB_SPACING = 12.0
RIB_COUNT = 5
SLOT_LENGTH = 30.0
SLOT_WIDTH = 8.0
HOLE_DIAMETER = 3.0
HOLE_OFFSET = 10.0
CHAMFER = 0.5

strap = s3d.box("strap", STRAP_LENGTH, STRAP_WIDTH, STRAP_THICKNESS)
s3d.chamfer(strap, CHAMFER, angle=45)
for start, end in [(-15.0, -11.0), (-9.0, 1.0), (3.0, 13.0)]:
    tool = s3d.box("slot_section", end - start, SLOT_WIDTH, STRAP_THICKNESS)
    tool = s3d.at(tool, x=(start + end) / 2, z=STRAP_THICKNESS / 2)
    s3d.cut(strap, tool)
s3d.hole(strap, HOLE_DIAMETER, on=[(-STRAP_LENGTH / 2 + HOLE_OFFSET, 0), (STRAP_LENGTH / 2 - HOLE_OFFSET, 0)])