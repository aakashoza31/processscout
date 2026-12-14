import sand3d as s3d

BASE_DIA = 80.0
BASE_THK = 6.0
CHAMFER_DIST = 0.5
HOLE_DIA = 10.0
HOLE_SPACING = 30.0

bracket = s3d.cylinder("bracket", BASE_DIA, BASE_THK)
s3d.hole(bracket, HOLE_DIA, on=s3d.grid(2, 2, HOLE_SPACING, HOLE_SPACING))
s3d.chamfer(bracket, CHAMFER_DIST, edges="top")