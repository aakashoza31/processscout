import sand3d as s3d

PLATE_WIDTH = 80.0
PLATE_HEIGHT = 60.0
PLATE_THICKNESS = 8.0
LIP_WIDTH = 70.0
LIP_HEIGHT = 20.0
CLAMP_RADIUS = 12.0
HOLE_DIAMETER = 6.0
HOLE_SPACING = 30.0
CHAMFER_DISTANCE = 1.0

bracket = s3d.loft("WallMountBracket", s3d.at(s3d.rect(PLATE_WIDTH, PLATE_HEIGHT), on=s3d.Frame((0, 0, 0))), s3d.at(s3d.rect(LIP_WIDTH, LIP_HEIGHT), on=s3d.Frame((0, 0, PLATE_THICKNESS))))
s3d.hole(bracket, HOLE_DIAMETER, on=s3d.grid(2, 2, HOLE_SPACING, HOLE_SPACING))
s3d.hole(bracket, CLAMP_RADIUS * 2, on=s3d.Frame((0, LIP_HEIGHT / 2, PLATE_THICKNESS)), depth=PLATE_THICKNESS)
s3d.chamfer(bracket, CHAMFER_DISTANCE, edges="end")