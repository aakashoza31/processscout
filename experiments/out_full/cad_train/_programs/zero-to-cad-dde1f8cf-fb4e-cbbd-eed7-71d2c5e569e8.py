import sand3d as s3d

BACK_WIDTH = 80.0
BACK_HEIGHT = 60.0
FRONT_WIDTH = 80.0
FRONT_HEIGHT = 50.0
DEPTH = 20.0
EDGE_CHAMFER = 0.5
HOLE_DIAMETER = 5.0
CSK_DIAMETER = 9.0
CSK_ANGLE = 90
HOLE_SPACING = 30.0
RIB_WIDTH = 5.0
RIB_HEIGHT = 40.0
RIB_THICKNESS = 2.0
RIB_SPACING = 20.0

back = s3d.at(s3d.rect(BACK_WIDTH, BACK_HEIGHT), on=s3d.Frame((0, DEPTH / 2, 30), normal=(0, -1, 0), up=(0, 0, 1)))
front = s3d.at(s3d.rect(FRONT_WIDTH, FRONT_HEIGHT), on=s3d.Frame((0, -DEPTH / 2, 30), normal=(0, -1, 0), up=(0, 0, 1)))
bracket = s3d.loft("WallMountBracket", back, front)
s3d.chamfer(bracket, EDGE_CHAMFER)
