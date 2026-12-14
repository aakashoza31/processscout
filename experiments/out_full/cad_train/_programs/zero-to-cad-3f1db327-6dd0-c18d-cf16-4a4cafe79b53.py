import sand3d as s3d

PLATE_WIDTH = 60.0
PLATE_HEIGHT = 30.0
PLATE_THICKNESS = 12.0
HOLE_DIAMETER = 5.0
FILLET_RADIUS = 0.8
CHAMFER_SIZE = 0.5

bracket = s3d.extrude("WallMountBracket", s3d.rect(PLATE_WIDTH, PLATE_HEIGHT, r=FILLET_RADIUS), PLATE_THICKNESS)
s3d.chamfer(bracket, CHAMFER_SIZE, angle=45)
s3d.hole(bracket, HOLE_DIAMETER, on=(10.0, 0.0))