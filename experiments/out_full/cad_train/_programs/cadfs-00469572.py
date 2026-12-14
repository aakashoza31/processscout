import sand3d as s3d
import math

SIDE_LENGTH = 457.0
THICKNESS = 17.0
HOLE_WIDTH = 120.0
HOLE_HEIGHT = 120.0
HOLE_LEFT_X = -218.69
HOLE_BOTTOM_Y = 258.77

plate = s3d.extrude("HexPlate", s3d.polygon(6, SIDE_LENGTH * 2), THICKNESS)
s3d.pocket(plate, s3d.rect(HOLE_WIDTH, HOLE_HEIGHT), depth=THICKNESS, on=s3d.Frame((HOLE_LEFT_X + HOLE_WIDTH / 2, HOLE_BOTTOM_Y + HOLE_HEIGHT / 2, THICKNESS)))