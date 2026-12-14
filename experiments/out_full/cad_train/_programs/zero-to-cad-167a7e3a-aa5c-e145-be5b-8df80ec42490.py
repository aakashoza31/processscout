import sand3d as s3d

WIDTH = 80.0
DEPTH = 60.0
THICKNESS = 8.0
EDGE_CHAMFER = 1.0
RIDGE_HEIGHT = 5.0
RIDGE_WIDTH = 10.0
SNAP_THICKNESS = 2.0
SNAP_GAP = 0.5
SNAP_ANGLE = 30.0
HOLE_ROWS = 2
HOLE_COLS = 4
SPACING_X = 20.0
SPACING_Y = 20.0
OFFSET_X = 15.0
OFFSET_Y = 15.0
HOLE_DIAMETER = 4.0
CBORE_DIAMETER = 6.5
CBORE_DEPTH = 3.0

base = s3d.at(s3d.extrude("Base", s3d.rect(WIDTH, DEPTH, chamfer=EDGE_CHAMFER), THICKNESS), y=1.5)
ridge_profile = s3d.poly([(0, 0), (RIDGE_WIDTH, 0), (RIDGE_WIDTH, RIDGE_HEIGHT - SNAP_THICKNESS), (RIDGE_WIDTH - SNAP_GAP, RIDGE_HEIGHT - SNAP_THICKNESS), (RIDGE_WIDTH - SNAP_GAP, RIDGE_HEIGHT), (0, RIDGE_HEIGHT)])
ridge_frame = s3d.Frame((0, -DEPTH / 2 + RIDGE_WIDTH / 2 + 1.5, 0), normal=(0, -1, 0), up=(0, 0, 1))
ridge = s3d.extrude("Ridge", ridge_profile, THICKNESS, on=ridge_frame)
s3d.fillet(ridge, 0.5, edges="top")
s3d.join(base, ridge)
pattern = s3d.grid(HOLE_COLS, HOLE_ROWS, SPACING_X, SPACING_Y).move(x=OFFSET_X + (HOLE_COLS - 1) * SPACING_X / 2, y=OFFSET_Y + (HOLE_ROWS - 1) * SPACING_Y / 2 + 1.5)
s3d.hole(base, HOLE_DIAMETER, cbore=(CBORE_DIAMETER, CBORE_DEPTH), on=pattern)