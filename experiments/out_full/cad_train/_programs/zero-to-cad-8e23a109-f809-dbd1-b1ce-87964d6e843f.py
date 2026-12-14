import sand3d as s3d
import math

BACK_WIDTH = 50
BACK_HEIGHT = 30
FRONT_WIDTH = 30
FRONT_HEIGHT = 30
DEPTH = 20
CHAMFER = 1.0
HOLE_DIAMETER = 8
CSK_DIAMETER = 12
CSK_ANGLE = 90
HOLE_DEPTH = 21

back = s3d.at(s3d.rect(BACK_WIDTH, BACK_HEIGHT), on=s3d.Frame((0, -DEPTH / 2, BACK_HEIGHT / 2), normal=(0, 1, 0), up=(0, 0, 1)))
front = s3d.at(s3d.rect(FRONT_WIDTH, FRONT_HEIGHT), on=s3d.Frame((0, DEPTH / 2, BACK_HEIGHT / 2), normal=(0, 1, 0), up=(0, 0, 1)))
body = s3d.loft("WallMountLug", back, front)
s3d.chamfer(body, CHAMFER, angle=45)
s3d.hole(body, HOLE_DIAMETER, depth=HOLE_DEPTH, csk=(CSK_DIAMETER, CSK_ANGLE), on=s3d.Frame((0, DEPTH / 2, BACK_HEIGHT / 2), normal=(0, -1, 0), up=(0, 0, 1)))