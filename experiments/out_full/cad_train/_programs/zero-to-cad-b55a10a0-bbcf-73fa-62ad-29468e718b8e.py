import sand3d as s3d

PLATE_WIDTH = 100
PLATE_DEPTH = 80
PLATE_THICKNESS = 5
T_SLOT_WIDTH = 6
T_SLOT_DEPTH = 30
T_SLOT_LEG_LENGTH = 30
KEYWAY_WIDTH = 8
KEYWAY_DEPTH = 20
KEYWAY_OFFSET = 10
HOLE_DIAMETER = 8.5
HOLE_PITCH_X = 20
HOLE_PITCH_Y = 20
HOLE_ROWS = 3
HOLE_COLS = 4
CHAMFER_SIZE = 0.8

plate = s3d.extrude("plate", s3d.rect(PLATE_WIDTH, PLATE_DEPTH, chamfer=CHAMFER_SIZE), PLATE_THICKNESS)
s3d.pocket(plate, s3d.rect(T_SLOT_WIDTH, T_SLOT_DEPTH), depth=PLATE_THICKNESS / 2, on=plate.face("bottom"))
slot_top_center_y = T_SLOT_DEPTH / 2 - T_SLOT_WIDTH / 2
s3d.pocket(plate, s3d.rect(T_SLOT_LEG_LENGTH, T_SLOT_WIDTH), depth=PLATE_THICKNESS / 2, on=plate.face("bottom").move(y=slot_top_center_y))
keyway_center_x = PLATE_WIDTH / 2 - KEYWAY_DEPTH / 2 - KEYWAY_OFFSET
s3d.pocket(plate, s3d.rect(KEYWAY_DEPTH, KEYWAY_WIDTH), depth=PLATE_THICKNESS / 2, on=plate.face("bottom").move(x=keyway_center_x))
s3d.hole(plate, HOLE_DIAMETER, on=s3d.grid(HOLE_COLS, HOLE_ROWS, HOLE_PITCH_X, HOLE_PITCH_Y))
s3d.hole(plate, HOLE_DIAMETER, on=s3d.grid(HOLE_COLS - 1, HOLE_ROWS - 1, HOLE_PITCH_X, HOLE_PITCH_Y).move(x=HOLE_PITCH_X / 2, y=HOLE_PITCH_Y / 2))