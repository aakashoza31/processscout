import sand3d as s3d
import math
BRACKET_DEPTH = 15.0
BACK_WIDTH = 80.0
BACK_HEIGHT = 30.0
FRONT_WIDTH = 50.0
FRONT_HEIGHT = 20.0
FRONT_ANGLE = -10.0
RIB_WIDTH = 6.0
RIB_HEIGHT = 26.0
CHAMFER_SIZE = 1.0
HOLE_DIAMETER = 5.0
HOLE_SPACING_X = 30.0
HOLE_SPACING_Y = 10.0
HOLE_COLUMNS = 3
HOLE_ROWS = 2
back = s3d.at(s3d.rect(BACK_WIDTH, BACK_HEIGHT), on=s3d.Frame((0, 0, 0), normal=(0, -1, 0), up=(0, 0, 1)))
front = s3d.at(s3d.rect(FRONT_WIDTH, FRONT_HEIGHT), on=s3d.Frame((0, -BRACKET_DEPTH, 0), normal=(0, -1, 0), up=(0, 0, 1)).turn(rx=FRONT_ANGLE))
body = s3d.loft("bracket", back, front)
s3d.chamfer(body, CHAMFER_SIZE, angle=1.0)
hole_frames = s3d.grid(HOLE_COLUMNS, HOLE_ROWS, HOLE_SPACING_X, HOLE_SPACING_Y, on=s3d.Frame((0, -BRACKET_DEPTH / 2, 0), normal=(0, -1, 0), up=(0, 0, 1)))
s3d.hole(body, HOLE_DIAMETER, depth=BRACKET_DEPTH + 2 * CHAMFER_SIZE, on=hole_frames)
rib = s3d.at(s3d.box("rib", RIB_WIDTH, BRACKET_DEPTH, RIB_HEIGHT), y=-BRACKET_DEPTH / 2, z=-RIB_HEIGHT / 2)
s3d.join(body, rib)
s3d.transform(body, y=BRACKET_DEPTH / 2, z=RIB_HEIGHT / 2)