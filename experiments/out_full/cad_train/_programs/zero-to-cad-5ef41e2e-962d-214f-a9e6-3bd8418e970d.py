import sand3d as s3d

PLATE_LENGTH = 80.0
PLATE_WIDTH = 60.0
PLATE_THICKNESS = 6.0
HOLE_DIA = 5.0
HOLE_OFFSET_X = 30.0
HOLE_OFFSET_Y = 20.0
SLOT_WIDTH = 8.0
SLOT_LENGTH = 20.0
HEX_HOLE_DIA = 6.0
HEX_SPACING = 12.0
HEX_ROWS = 4
HEX_COLS = 5

plate = s3d.box("Plate", PLATE_LENGTH, PLATE_WIDTH, PLATE_THICKNESS)
s3d.hole(plate, HOLE_DIA, on=s3d.grid(2, 2, 2 * HOLE_OFFSET_X, 2 * HOLE_OFFSET_Y))
s3d.hole(plate, HEX_HOLE_DIA, on=s3d.grid(5, 1, HEX_SPACING * 1.5).move(y=-HEX_SPACING))
s3d.hole(plate, HEX_HOLE_DIA, on=s3d.grid(6, 1, HEX_SPACING * 1.5).move(y=-HEX_SPACING * 1.5))
s3d.hole(plate, HEX_HOLE_DIA, on=s3d.grid(5, 1, HEX_SPACING * 1.5))
s3d.hole(plate, HEX_HOLE_DIA, on=s3d.grid(6, 1, HEX_SPACING * 1.5).move(y=-HEX_SPACING * 0.5))
s3d.hole(plate, HEX_HOLE_DIA, on=s3d.grid(5, 1, HEX_SPACING * 1.5).move(y=HEX_SPACING))
s3d.hole(plate, HEX_HOLE_DIA, on=s3d.grid(6, 1, HEX_SPACING * 1.5).move(y=HEX_SPACING * 0.5))
notch = s3d.box("notch", PLATE_THICKNESS, SLOT_WIDTH, PLATE_THICKNESS)
s3d.cut(plate, s3d.at(notch, x=-(PLATE_LENGTH / 2 - PLATE_THICKNESS / 2)), s3d.at(s3d.copy(notch), x=PLATE_LENGTH / 2 - PLATE_THICKNESS / 2))