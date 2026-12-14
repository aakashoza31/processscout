import sand3d as s3d

BASE_LENGTH = 80.0
BASE_WIDTH = 60.0
BASE_THICKNESS = 10.0
CAVITY_LENGTH = 40.0
CAVITY_WIDTH = 30.0
CAVITY_DEPTH = 6.0
TRIANGLE_SIDE = 8.0
TRIANGLE_ROWS = 2
TRIANGLE_COLS = 3
ROW_SPACING = 20.0
COL_SPACING = 20.0
CHAMFER_DIST = 0.8

base = s3d.box("base", BASE_LENGTH, BASE_WIDTH, BASE_THICKNESS)
triangle = s3d.extrude("triangle", s3d.polygon(3, TRIANGLE_SIDE * 0.92), BASE_THICKNESS * 3)
s3d.at(triangle, rz=90, z=-BASE_THICKNESS)
triangle_frames = s3d.grid(TRIANGLE_COLS, TRIANGLE_ROWS, COL_SPACING, ROW_SPACING, stagger=True)
s3d.cut(base, s3d.at(triangle, on=triangle_frames))
s3d.chamfer(base, CHAMFER_DIST, edges="side")