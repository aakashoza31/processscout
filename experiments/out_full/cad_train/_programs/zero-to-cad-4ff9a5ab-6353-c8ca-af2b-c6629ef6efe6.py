import sand3d as s3d

BASE_WIDTH = 80.0
BASE_LENGTH = 60.0
BASE_THICKNESS = 6.0
RAISED_HEIGHT = 8.0
OUTER_HEX_DIA = 55.0
INNER_HEX_DIA = 45.0
CHAMFER_DIST = 1.0
HOLE_DIA = 4.0
HOLE_SPACING_X = 30.0
HOLE_SPACING_Y = 20.0

base = s3d.box("Base", BASE_WIDTH, BASE_LENGTH, BASE_THICKNESS)
outer = s3d.at(s3d.extrude("HexOuter", s3d.polygon(6, OUTER_HEX_DIA), RAISED_HEIGHT), z=BASE_THICKNESS)
inner = s3d.at(s3d.extrude("HexInner", s3d.polygon(6, INNER_HEX_DIA), RAISED_HEIGHT), z=BASE_THICKNESS)
frame = s3d.cut(outer, inner)
s3d.join(base, frame)
s3d.chamfer(base, CHAMFER_DIST, edges="side")
s3d.hole(base, HOLE_DIA, on=s3d.grid(4, 2, HOLE_SPACING_X, HOLE_SPACING_Y))