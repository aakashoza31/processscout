import sand3d as s3d

BASE_WIDTH = 80.0
BASE_LENGTH = 60.0
BASE_THICKNESS = 12.0
POCKET_WIDTH = 40.0
POCKET_LENGTH = 30.0
POCKET_DEPTH = 8.0
TOP_FILLET_RADIUS = 2.0
EDGE_CHAMFER = 0.8
HOLE_DIAMETER = 4.0
HOLE_SPACING = 20.0
RIB_HEIGHT = 4.0
RIB_THICKNESS = 2.0
RIB_OFFSET = 5.0

base = s3d.box("ParametricBase", BASE_WIDTH, BASE_LENGTH, BASE_THICKNESS)
s3d.chamfer(base, EDGE_CHAMFER, angle=30)
s3d.soften(base, TOP_FILLET_RADIUS, angle=75)
s3d.pocket(base, s3d.rect(POCKET_WIDTH, POCKET_LENGTH), depth=POCKET_DEPTH, on=base.face("top"))
rib = s3d.at(s3d.box("InternalRib", RIB_THICKNESS, BASE_WIDTH - 2 * RIB_OFFSET, RIB_HEIGHT), z=RIB_OFFSET)
s3d.join(base, rib)
s3d.hole(base, HOLE_DIAMETER, depth=BASE_LENGTH, on=s3d.grid(2, 1, BASE_WIDTH - 2 * HOLE_SPACING, on=s3d.Frame((0, BASE_LENGTH / 2, BASE_THICKNESS / 2), normal=(0, 1, 0), up=(0, 0, 1))))