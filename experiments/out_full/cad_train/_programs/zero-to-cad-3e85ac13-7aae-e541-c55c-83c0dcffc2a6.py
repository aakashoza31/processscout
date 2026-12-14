import sand3d as s3d

BLOCK_LENGTH = 80
BLOCK_WIDTH = 40
BLOCK_HEIGHT = 20
CORNER_CHAMFER = 2
RECESS_LENGTH = 60
RECESS_WIDTH = 30
RECESS_DEPTH = 10
BEARING_RADIUS = 12
BEARING_DEPTH = 8
HOLE_DIAMETER = 4
HOLE_SPACING_X = 20
HOLE_SPACING_Y = 15
HOLE_ROWS = 2
HOLE_COLS = 4

body = s3d.box("Parametric block", BLOCK_LENGTH, BLOCK_WIDTH, BLOCK_HEIGHT)
s3d.chamfer(body, CORNER_CHAMFER)
s3d.pocket(body, s3d.rect(RECESS_LENGTH, RECESS_WIDTH), depth=RECESS_DEPTH, on=body.face("top"))
s3d.pocket(body, s3d.circle(BEARING_RADIUS * 2), depth=BEARING_DEPTH, on=body.face("bottom"))
hole_frames = s3d.grid(HOLE_COLS, HOLE_ROWS, HOLE_SPACING_X, HOLE_SPACING_Y).move(x=-((HOLE_COLS - 1) * HOLE_SPACING_X) / 2, y=-((HOLE_ROWS - 1) * HOLE_SPACING_Y) / 2)
s3d.hole(body, HOLE_DIAMETER, on=hole_frames)