import sand3d as s3d

LENGTH = 80.0
WIDTH = 60.0
CORNER_RADIUS = 6.0
BASE_THICK = 1.5
RIB_THICK = 2.0
RIB_WIDTH = 4.0
RIB_SPACING = 12.0
RIB_COUNT = 3
TOP_THICK = 1.5
HOLE_DIA = 6.0
HOLE_PITCH_X = 20.0
HOLE_PITCH_Y = 25.0
HOLE_COLS = 3
HOLE_ROWS = 2
CHAMFER_DIST = 0.5
BEARING_SEAT_DIA = 20.0
BEARING_SEAT_DEPTH = BASE_THICK + RIB_THICK + 0.5

plate = s3d.extrude("base", s3d.rect(LENGTH, WIDTH, r=CORNER_RADIUS), BASE_THICK)
rib_length = LENGTH - 2 * CORNER_RADIUS
start_x = -(WIDTH / 2) + CORNER_RADIUS + RIB_SPACING / 2
ribs = s3d.at(s3d.box("rib", RIB_WIDTH, rib_length, RIB_THICK), on=s3d.grid(RIB_COUNT, 1, RIB_SPACING), x=start_x, z=BASE_THICK)
s3d.join(plate, ribs)
top = s3d.at(s3d.box("top", LENGTH, WIDTH, TOP_THICK), z=BASE_THICK + RIB_THICK)
s3d.join(plate, top)
s3d.hole(plate, BEARING_SEAT_DIA, depth=BEARING_SEAT_DEPTH, on=(0, 0, BASE_THICK + RIB_THICK + TOP_THICK - BEARING_SEAT_DEPTH))
s3d.hole(plate, HOLE_DIA, on=s3d.grid(HOLE_COLS, HOLE_ROWS, HOLE_PITCH_X, HOLE_PITCH_Y))
s3d.chamfer(plate, CHAMFER_DIST, edges="side", angle=10.0)