import sand3d as s3d

BASE_LENGTH = 80.0
BASE_WIDTH = 60.0
BASE_THICKNESS = 5.0
RIB_LENGTH = 60.0
RIB_WIDTH = 20.0
RIB_HEIGHT = 8.0
RIB_OFFSET_Y = 10.0
HOLE_DIAMETER = 3.0
HOLE_SPACING = 6.0
HOLE_COUNT = 10
HOLE_CHAMFER = 0.4
EDGE_FILLET = 1.5
RIB_FILLET = 2.0

base = s3d.extrude("base", s3d.rect(BASE_LENGTH, BASE_WIDTH, r=EDGE_FILLET), BASE_THICKNESS)
rib = s3d.at(s3d.extrude("rib", s3d.rect(RIB_LENGTH, RIB_WIDTH, r=RIB_FILLET), RIB_HEIGHT), on=base.face("top"))
s3d.join(base, rib)
holes = s3d.grid(HOLE_COUNT, 1, HOLE_SPACING)
s3d.hole(base, HOLE_DIAMETER, on=holes, csk=(HOLE_DIAMETER + 2 * HOLE_CHAMFER, 90))