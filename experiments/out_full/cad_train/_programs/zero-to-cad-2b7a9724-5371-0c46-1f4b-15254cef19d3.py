import sand3d as s3d

LENGTH = 80.0
WIDTH = 15.0
THICKNESS = 3.0
CHAMFER = 0.5
NOTCH_WIDTH = 30.0
NOTCH_HEIGHT = 6.0
HOLE_ROWS = 2
HOLE_COLS = 3
HOLE_SPACING_X = 20.0
HOLE_SPACING_Y = 8.0
HOLE_DIAMETER = 2.5
HOLE_OFFSET = 10.0

INNER_LENGTH = LENGTH - 10.0
INNER_WIDTH = WIDTH - 2.0

frame = s3d.extrude("Frame", s3d.rect(LENGTH, WIDTH), THICKNESS)
s3d.pocket(frame, s3d.rect(INNER_LENGTH, INNER_WIDTH), depth=THICKNESS, on=frame.face("top"))
s3d.chamfer(frame, CHAMFER, edges="side")