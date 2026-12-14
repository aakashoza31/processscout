import sand3d as s3d

BASE_LENGTH = 80.0
BASE_WIDTH = 60.0
BASE_THICKNESS = 8.0
CHAMFER_SIZE = 1.0
RIB_LENGTH = 70.0
RIB_WIDTH = 12.0
RIB_HEIGHT = 6.0
GROOVE_DEPTH = 2.0
GROOVE_LENGTH = 30.0
EDGE_MARGIN = 10.0
HOLE_DIAMETER = 3.5
HOLE_ROWS = 2
HOLE_COLS = 4

base = s3d.extrude("Part", s3d.rect(BASE_LENGTH, BASE_WIDTH, chamfer=CHAMFER_SIZE), BASE_THICKNESS)
rib = s3d.at(s3d.box("Rib", RIB_LENGTH, RIB_WIDTH, RIB_HEIGHT), z=BASE_THICKNESS)
s3d.join(base, rib)
groove_profile = s3d.rect(GROOVE_LENGTH, RIB_WIDTH)
groove = s3d.at(s3d.extrude("GrooveCutter", groove_profile, GROOVE_DEPTH), z=BASE_THICKNESS + RIB_HEIGHT - GROOVE_DEPTH)
s3d.cut(base, groove)
s3d.hole(base, HOLE_DIAMETER, on=s3d.grid(HOLE_COLS, HOLE_ROWS, (BASE_LENGTH - 2 * EDGE_MARGIN) / (HOLE_COLS - 1), (BASE_WIDTH - 2 * EDGE_MARGIN) / (HOLE_ROWS - 1)))