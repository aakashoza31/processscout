import sand3d as s3d

BASE_WIDTH = 20.0
BASE_HEIGHT = 30.0
TOP_WIDTH = 60.0
TOP_HEIGHT = 80.0
LOFT_HEIGHT = 80.0
STEP = 10.0
RIB_THICKNESS = 3.0
RIB_WIDTH = 4.0
RIB_SPACING = 12.0
HOLE_DIA = 5.0
HOLE_DEPTH = 8.0
HOLE_ROWS = 3
HOLE_COLS = 4
HOLE_SPACING_X = 12.0
HOLE_SPACING_Y = 15.0
CHAMFER = 1.0

bottom = s3d.at(s3d.rect(BASE_WIDTH, BASE_HEIGHT, chamfer=CHAMFER), on=s3d.Frame((0, 0, 0)))
top = s3d.at(s3d.rect(TOP_WIDTH, TOP_HEIGHT, chamfer=CHAMFER), on=s3d.Frame((0, 0, LOFT_HEIGHT)))
body = s3d.loft("Loft", bottom, top)
ribs = s3d.at(s3d.box("Rib", RIB_WIDTH, RIB_THICKNESS, LOFT_HEIGHT), on=[s3d.Frame((-28, 0, 0)), s3d.Frame((-16, 0, 0)), s3d.Frame((-4, 0, 0)), s3d.Frame((8, 0, 0)), s3d.Frame((20, 0, 0))])
s3d.join(body, ribs)
s3d.hole(body, HOLE_DIA, depth=HOLE_DEPTH, on=s3d.grid(HOLE_COLS, HOLE_ROWS, HOLE_SPACING_X, HOLE_SPACING_Y).move(z=LOFT_HEIGHT))