import sand3d as s3d

BASE_LENGTH = 70.0
BASE_WIDTH = 30.0
TOP_LENGTH = 50.0
TOP_WIDTH = 25.0
HINGE_HEIGHT = 40.0
HOLE_DIAMETER = 8.0
POCKET_LENGTH = 30.0
POCKET_WIDTH = 15.0
POCKET_DEPTH = 5.0
CHAMFER_SIZE = 0.5
POCKET_OFFSET_Y = BASE_WIDTH / 2 - POCKET_WIDTH / 2 - 2.0

bracket = s3d.loft("Bracket", s3d.at(s3d.rect(BASE_LENGTH, BASE_WIDTH), z=0), s3d.at(s3d.rect(TOP_LENGTH, TOP_WIDTH), z=HINGE_HEIGHT))
s3d.hole(bracket, HOLE_DIAMETER)
s3d.pocket(bracket, s3d.rect(POCKET_LENGTH, POCKET_WIDTH), depth=POCKET_DEPTH, on=s3d.Frame((0, POCKET_OFFSET_Y, 0), normal=(0, 0, -1)))
s3d.chamfer(bracket, CHAMFER_SIZE)