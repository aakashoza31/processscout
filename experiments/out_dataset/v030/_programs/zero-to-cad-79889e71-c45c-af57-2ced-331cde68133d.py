import sand3d as s3d

SHEET_WIDTH = 80.0
SHEET_HEIGHT = 60.0
SHEET_THICKNESS = 4.0
HOLE_SIZE = 10.0
HOLE_SPACING_X = 15.0
HOLE_SPACING_Y = 15.0
HOLE_ROWS = 2
HOLE_COLS = 3
RIB_WIDTH = 6.0
RIB_THICKNESS = 2.0
RIB_HEIGHT = 8.0
EDGE_CHAMFER = 1.0

sheet = s3d.box("Stamped steel sheet", SHEET_WIDTH, SHEET_HEIGHT, SHEET_THICKNESS)
s3d.hole(sheet, HOLE_SIZE, on=s3d.grid(HOLE_COLS, HOLE_ROWS, HOLE_SPACING_X, HOLE_SPACING_Y))
s3d.chamfer(sheet, EDGE_CHAMFER, edges="side")
ribs = s3d.at(s3d.box("Reinforcement rib", RIB_WIDTH, RIB_THICKNESS, RIB_HEIGHT), z=SHEET_THICKNESS)
ribs = s3d.at(ribs, on=[s3d.Frame((0, SHEET_HEIGHT / 2 - RIB_THICKNESS / 2, 0)), s3d.Frame((0, -SHEET_HEIGHT / 2 + RIB_THICKNESS / 2, 0))])
s3d.join(sheet, ribs)