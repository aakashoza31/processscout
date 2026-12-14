import sand3d as s3d

BASE_LENGTH = 80.0
BASE_WIDTH = 60.0
BASE_THICKNESS = 8.0
TAB_WIDTH = 20.0
TAB_HEIGHT = 10.0
CUT_WIDTH = 30.0
CUT_HEIGHT = 5.0
CUT_DEPTH = 4.0
HOLE_DIAMETER = 5.0
HOLE_SPACING_X = 20.0
HOLE_SPACING_Y = 20.0
HOLE_ROWS = 2
HOLE_COLS = 2
CHAMFER_DIST = 1.0

plate = s3d.box("BasePlate", BASE_LENGTH, BASE_WIDTH, BASE_THICKNESS)
s3d.chamfer(plate, CHAMFER_DIST)
s3d.hole(plate, HOLE_DIAMETER, on=s3d.grid(HOLE_COLS, HOLE_ROWS, HOLE_SPACING_X, HOLE_SPACING_Y))
arch = s3d.poly([(-CUT_WIDTH / 2, 0), (CUT_WIDTH / 2, 0), s3d.spline([(-CUT_WIDTH / 2, 0), (-CUT_WIDTH / 4, CUT_HEIGHT * 0.75), (0, CUT_HEIGHT), (CUT_WIDTH / 4, CUT_HEIGHT * 0.75), (CUT_WIDTH / 2, 0)], tangents=((1, 0), (1, 0)))])
s3d.pocket(plate, arch, depth=CUT_DEPTH, on=plate.face("top"))