import sand3d as s3d

WIDTH = 80.0
DEPTH = 60.0
BASE_THICKNESS = 5.0
RIB_HEIGHT = 2.5
RIB_OFFSET = 3.0
HOLE_DIAMETER = 4.0
HOLE_EDGE_OFFSET = 6.0
CHAMFER = 0.8
SLOT_WIDTH = 15.0
SLOT_LENGTH = 30.0
SLOT_OFFSET = 10.0

base = s3d.extrude("base", s3d.rect(WIDTH, DEPTH, chamfer=CHAMFER), BASE_THICKNESS)
rib = s3d.at(s3d.extrude("rib", s3d.rect(WIDTH - 2 * RIB_OFFSET, DEPTH - 2 * RIB_OFFSET, chamfer=CHAMFER), RIB_HEIGHT), z=BASE_THICKNESS)
s3d.join(base, rib)
s3d.hole(base, HOLE_DIAMETER, on=s3d.grid(2, 2, WIDTH - 2 * HOLE_EDGE_OFFSET, DEPTH - 2 * HOLE_EDGE_OFFSET))