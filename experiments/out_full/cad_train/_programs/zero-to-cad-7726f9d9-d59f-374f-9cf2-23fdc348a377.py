import sand3d as s3d
PLATE_LENGTH = 80.0
PLATE_WIDTH = 50.0
PLATE_THICKNESS = 5.0
FIN_HEIGHT = 20.0
FIN_THICKNESS = 3.0
FIN_SPACING_X = 10.0
FIN_SPACING_Y = 12.0
FIN_ROWS = 3
FIN_COLUMNS = 5
SET_SCREW_DIAM = 4.0
SET_SCREW_HEAD_DIAM = 7.0
SET_SCREW_OFFSET_X = 10.0
SET_SCREW_OFFSET_Y = 8.0
CHAMFER_DIST = 0.5
CSK_ANGLE = 90.0

def fin_row(y, x_shift):
    fins = s3d.extrude("fins", s3d.rect(FIN_THICKNESS, FIN_SPACING_Y - FIN_THICKNESS), FIN_HEIGHT)
    return s3d.at(fins, on=s3d.grid(FIN_COLUMNS, 1, FIN_SPACING_X).move(x=-18.5 + x_shift, y=y))

plate = s3d.box("plate", PLATE_LENGTH, PLATE_WIDTH, PLATE_THICKNESS)
s3d.chamfer(plate, CHAMFER_DIST)
s3d.hole(plate, SET_SCREW_DIAM, on=(SET_SCREW_OFFSET_X, SET_SCREW_OFFSET_Y), csk=(SET_SCREW_HEAD_DIAM, CSK_ANGLE))
s3d.join(plate, fin_row(-19.0, 0), fin_row(-7.0, FIN_SPACING_X / 2.0), fin_row(5.0, 0))