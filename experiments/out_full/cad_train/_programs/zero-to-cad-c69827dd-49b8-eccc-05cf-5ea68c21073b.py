import sand3d as s3d

FLANGE_LENGTH = 80.0
FLANGE_WIDTH = 15.0
WEB_HEIGHT = 30.0
WEB_THICKNESS = 10.0
EXTRUDE_DEPTH = 12.0
CHAMFER_SIZE = 0.8
HOLE_DIAMETER = 4.0
HOLE_SPACING_X = 30.0
HOLE_SPACING_Y = 8.0
HOLE_COLS = 4
HOLE_ROWS = 2

frame = s3d.extrude("WallMountBracket", s3d.rect(FLANGE_LENGTH, WEB_HEIGHT + 2 * FLANGE_WIDTH), EXTRUDE_DEPTH)
void = s3d.at(s3d.extrude("InnerVoid", s3d.rect(FLANGE_LENGTH - WEB_THICKNESS, WEB_HEIGHT), EXTRUDE_DEPTH + 2 * CHAMFER_SIZE), z=-CHAMFER_SIZE)
s3d.cut(frame, void)
s3d.chamfer(frame, CHAMFER_SIZE, angle=30)
hole_grid = s3d.grid(HOLE_COLS, HOLE_ROWS, HOLE_SPACING_X, HOLE_SPACING_Y)
s3d.hole(frame, HOLE_DIAMETER, on=hole_grid.move(y=WEB_HEIGHT / 2 + FLANGE_WIDTH / 2))
s3d.hole(frame, HOLE_DIAMETER, on=hole_grid.move(y=-(WEB_HEIGHT / 2 + FLANGE_WIDTH / 2)))