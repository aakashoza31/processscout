import sand3d as s3d

OUTER_SIZE = 80.0
BASE_THICKNESS = 6.0
BORDER_HEIGHT = 5.0
BORDER_THICKNESS = 8.0
INNER_CAVITY_SIZE = OUTER_SIZE - 2 * BORDER_THICKNESS
HOLE_DIAMETER = 4.0
HOLE_ROWS = 4
HOLE_COLS = 4
HOLE_SPACING = 12.0
CHAMFER_SIZE = 0.5

part = s3d.extrude("tray", s3d.rect(OUTER_SIZE, OUTER_SIZE, chamfer=CHAMFER_SIZE), BASE_THICKNESS)
border = s3d.extrude("border", s3d.rect(OUTER_SIZE, OUTER_SIZE), BORDER_HEIGHT)
border = s3d.at(border, z=BASE_THICKNESS)
s3d.join(part, border)
cavity = s3d.extrude("cavity cutter", s3d.rect(INNER_CAVITY_SIZE, INNER_CAVITY_SIZE), BASE_THICKNESS + 2 * BORDER_HEIGHT)
cavity = s3d.at(cavity, z=BASE_THICKNESS)
s3d.cut(part, cavity)
s3d.hole(part, HOLE_DIAMETER, depth=BASE_THICKNESS, on=s3d.grid(HOLE_COLS, HOLE_ROWS, HOLE_SPACING, HOLE_SPACING))