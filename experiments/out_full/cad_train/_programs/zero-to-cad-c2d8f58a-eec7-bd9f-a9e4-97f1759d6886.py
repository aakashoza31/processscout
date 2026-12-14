import sand3d as s3d

BODY_WIDTH = 50.0
BODY_DEPTH = 30.0
BODY_THICKNESS = 8.0
BODY_HEIGHT = 20.0
CHAMFER_LEN = 1.0
HOLE_DIAMETER = 5.0
TAP_DEPTH = 6.0
HOLE_SPACING_X = 30.0
HOLE_SPACING_Y = 15.0
HOLE_GRID_ROWS = 2
HOLE_GRID_COLS = 2

spacer = s3d.extrude("ZSpacer", s3d.rect(BODY_WIDTH, BODY_DEPTH, chamfer=CHAMFER_LEN), BODY_THICKNESS)
opening = s3d.at(s3d.extrude("opening", s3d.rect(BODY_WIDTH * 0.8, BODY_DEPTH * 0.6, chamfer=CHAMFER_LEN), BODY_THICKNESS + 2), z=-1)
s3d.cut(spacer, opening)