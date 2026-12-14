import sand3d as s3d

BASE_LENGTH = 80.0
BASE_WIDTH = 60.0
BASE_THICKNESS = 8.0
SLOT_WIDTH = 12.0
SLOT_DEPTH = 4.0
SLOT_LENGTH = 60.0
HOLE_DIAMETER = 5.0
COUNTERSINK_DIAMETER = 9.0
COUNTERSINK_ANGLE = 82.0
HOLE_SPACING_X = 20.0
HOLE_SPACING_Y = 20.0
HOLE_ROWS = 2
HOLE_COLS = 2
RIB_WIDTH = 6.0
RIB_HEIGHT = 3.0
RIB_SPACING = 15.0
CHAMFER_SIZE = 0.8

rib_count = int(BASE_WIDTH // RIB_SPACING)
ribs = [s3d.chamfer(s3d.box("rib", BASE_LENGTH, RIB_WIDTH, RIB_HEIGHT), CHAMFER_SIZE, edges="bottom") for _ in range(rib_count)]
base = s3d.at(s3d.box("base", BASE_LENGTH, BASE_WIDTH, BASE_THICKNESS), z=3)
for i, rib in enumerate(ribs):
    s3d.at(rib, y=-BASE_WIDTH / 2 + RIB_SPACING / 2 + i * RIB_SPACING, z=0)
s3d.join(base, ribs)
s3d.hole(base, HOLE_DIAMETER, depth=BASE_THICKNESS + 2, csk=(COUNTERSINK_DIAMETER, COUNTERSINK_ANGLE), on=s3d.grid(HOLE_COLS, HOLE_ROWS, HOLE_SPACING_X, HOLE_SPACING_Y, on=base.face("top")).move(x=-20, y=-10))