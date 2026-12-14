import sand3d as s3d
PLATE_LENGTH = 80.0
PLATE_WIDTH = 60.0
PLATE_THICKNESS = 8.0
LIP_WIDTH = 6.0
LIP_HEIGHT = 4.0
POCKET_MARGIN = 5.0
POCKET_DEPTH = 5.0
HOLE_DIAMETER = 4.0
HOLE_ROWS = 3
HOLE_COLS = 4
HOLE_SPACING_X = 15.0
HOLE_SPACING_Y = 12.0
CHAMFER_SIZE = 1.0

pocket_width = PLATE_LENGTH - 2 * LIP_WIDTH - 2 * POCKET_MARGIN
pocket_height = PLATE_WIDTH - 2 * LIP_WIDTH - 2 * POCKET_MARGIN
base = s3d.box("base", PLATE_LENGTH, PLATE_WIDTH, PLATE_THICKNESS)
lip = s3d.extrude("lip", s3d.rect(PLATE_LENGTH + 2 * LIP_WIDTH, PLATE_WIDTH + 2 * LIP_WIDTH), LIP_HEIGHT)
lip = s3d.at(lip, z=PLATE_THICKNESS)
s3d.join(base, lip)
s3d.hole(base, HOLE_DIAMETER, on=s3d.grid(HOLE_COLS, HOLE_ROWS, HOLE_SPACING_X, HOLE_SPACING_Y))
s3d.pocket(base, s3d.rect(pocket_width, pocket_height), depth=POCKET_DEPTH, on=base.face("top"))
s3d.chamfer(base, CHAMFER_SIZE, edges="all")