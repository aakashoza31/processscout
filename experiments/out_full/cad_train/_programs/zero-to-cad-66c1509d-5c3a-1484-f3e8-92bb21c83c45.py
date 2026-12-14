import sand3d as s3d

BASE_LENGTH = 80.0
BASE_WIDTH = 60.0
BASE_THICKNESS = 5.0
FLANGE_LEG_LENGTH = 30.0
FLANGE_LEG_THICKNESS = 10.0
FLANGE_HEIGHT = 8.0
COLUMN_WIDTH = 12.0
COLUMN_DEPTH = 12.0
COLUMN_HEIGHT = 20.0
HOLE_DIAMETER = 3.0
HOLE_DEPTH = 15.0
HOLE_SPACING = 5.0
CHAMFER_SIZE = 0.5

base = s3d.extrude("Base", s3d.rect(BASE_LENGTH, BASE_WIDTH, chamfer=CHAMFER_SIZE), BASE_THICKNESS)
outer_size = FLANGE_LEG_LENGTH + FLANGE_LEG_THICKNESS
flange = s3d.at(s3d.extrude("Flange", s3d.rect(outer_size, outer_size), FLANGE_HEIGHT), z=BASE_THICKNESS)
interior = s3d.at(s3d.extrude("FlangeInterior", s3d.rect(FLANGE_LEG_LENGTH, FLANGE_LEG_LENGTH), FLANGE_HEIGHT + CHAMFER_SIZE * 4), z=BASE_THICKNESS - CHAMFER_SIZE * 2)
s3d.cut(flange, interior)
column_x = FLANGE_LEG_THICKNESS / 2 + COLUMN_WIDTH / 2
column_bottom = BASE_THICKNESS + FLANGE_HEIGHT
column = s3d.at(s3d.extrude("Column", s3d.rect(COLUMN_WIDTH, COLUMN_DEPTH), COLUMN_HEIGHT), x=column_x, z=column_bottom)
s3d.hole(column, HOLE_DIAMETER, depth=HOLE_DEPTH, on=s3d.grid(3, 1, HOLE_SPACING).move(y=-HOLE_SPACING, z=column_bottom + COLUMN_HEIGHT))
s3d.chamfer(column, CHAMFER_SIZE, angle=30)
s3d.join(base, flange, column)