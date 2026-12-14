import sand3d as s3d

BASE_LENGTH = 80.0
BASE_WIDTH = 50.0
TOP_LENGTH = 60.0
TOP_WIDTH = 40.0
LOFT_HEIGHT = 40.0
RIB_THICKNESS = 4.0
RIB_OFFSET_Y = 15.0
RIB_COUNT = 2
HOLE_DIAMETER = 5.0
HOLE_SPACING_Y = 20.0
HOLE_ROWS = 2
HOLE_COLUMNS = 3
CHAMFER_SIZE = 1.0

body = s3d.loft("Bracket",
    s3d.at(s3d.rect(BASE_LENGTH, BASE_WIDTH), z=0),
    s3d.at(s3d.rect(TOP_LENGTH, TOP_WIDTH), z=LOFT_HEIGHT))
ribs = s3d.at(s3d.box("Rib", RIB_THICKNESS, BASE_LENGTH * 0.9, LOFT_HEIGHT * 0.9),
    on=s3d.grid(1, RIB_COUNT, 0, BASE_WIDTH - 2 * RIB_OFFSET_Y), z=LOFT_HEIGHT * 0.05)
s3d.join(body, ribs)
s3d.hole(body, HOLE_DIAMETER,
    on=s3d.grid(HOLE_COLUMNS, HOLE_ROWS, BASE_LENGTH / (HOLE_COLUMNS + 1), BASE_WIDTH / (HOLE_ROWS + 1)))
s3d.chamfer(body, CHAMFER_SIZE, edges="side", angle=1)