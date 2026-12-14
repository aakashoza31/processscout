import sand3d as s3d

BASE_WIDTH = 80.0
BASE_DEPTH = 60.0
BASE_THICKNESS = 5.0
COLUMN_WIDTH = 20.0
COLUMN_HEIGHT = 40.0
RIB_THICKNESS = 3.0
RIB_HEIGHT = 30.0
RIB_DEPTH = 4.0
RIB_SPACING = 12.0
RIB_ROWS = 3
BOLT_PATTERN_SPACING = 50.0
BOLT_HOLE_DIAMETER = 5.0
CHAMFER_DISTANCE = 0.8

base = s3d.box("base", BASE_WIDTH, BASE_DEPTH, BASE_THICKNESS)
column = s3d.at(s3d.box("column", COLUMN_WIDTH, COLUMN_WIDTH, COLUMN_HEIGHT), z=BASE_THICKNESS)
rib = s3d.at(s3d.box("rib", RIB_THICKNESS, RIB_DEPTH, RIB_HEIGHT), x=COLUMN_WIDTH / 2 + RIB_THICKNESS / 2, z=BASE_THICKNESS)
rib_row_2 = s3d.at(s3d.copy(rib), z=BASE_THICKNESS + RIB_SPACING)
rib_row_3 = s3d.at(s3d.copy(rib), z=BASE_THICKNESS + 2 * RIB_SPACING)
left_ribs = s3d.transform(s3d.copy(rib), mirror="x")
left_row_2 = s3d.transform(s3d.copy(rib_row_2), mirror="x")
left_row_3 = s3d.transform(s3d.copy(rib_row_3), mirror="x")
s3d.join(base, column, rib, rib_row_2, rib_row_3, left_ribs, left_row_2, left_row_3)
s3d.chamfer(base, CHAMFER_DISTANCE, edges="bottom")
s3d.hole(base, BOLT_HOLE_DIAMETER, on=s3d.grid(2, 2, BOLT_PATTERN_SPACING, BOLT_PATTERN_SPACING))