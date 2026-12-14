import sand3d as s3d

CORE_RADIUS = 10.0
CORE_HEIGHT = 20.0
MID_WIDTH = 30.0
MID_HEIGHT = 20.0
MID_LENGTH = 30.0
REAR_WIDTH = 70.0
REAR_HEIGHT = 40.0
HOLE_DIAMETER = 5.0
HOLE_SPACING_X = 40.0
HOLE_SPACING_Y = 20.0
CHAMFER_SIZE = 1.0

housing = s3d.loft("Lofted housing",
    s3d.at(s3d.circle(CORE_RADIUS * 2), z=0),
    s3d.at(s3d.rect(MID_WIDTH, MID_HEIGHT), z=CORE_HEIGHT),
    s3d.at(s3d.rect(REAR_WIDTH, REAR_HEIGHT), z=CORE_HEIGHT + MID_LENGTH))
holes = s3d.grid(2, 2, HOLE_SPACING_X, HOLE_SPACING_Y, on=housing.face("end"))
s3d.hole(housing, HOLE_DIAMETER, on=holes, csk=(HOLE_DIAMETER + 2 * CHAMFER_SIZE, 90))
s3d.chamfer(housing, CHAMFER_SIZE, edges="end", angle=30)