import sand3d as s3d

PLATE_WIDTH = 80.0
PLATE_HEIGHT = 50.0
PLATE_DEPTH = 10.0
FLANGE_RADIUS = 15.0
CHAMFER = 1.0
HOLE_DIAMETER = 5.0
HOLE_HEAD_DIAMETER = 9.0
HOLE_HEAD_ANGLE = 90
HOLE_DEPTH = 12.0

bracket = s3d.extrude("WallMountBracket", s3d.rect(PLATE_WIDTH, PLATE_HEIGHT), PLATE_DEPTH)
s3d.chamfer(bracket, CHAMFER, edges="all", angle=30.0)