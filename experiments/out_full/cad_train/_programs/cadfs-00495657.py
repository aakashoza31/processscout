import sand3d as s3d
import math

SHOULDER_X = 31.39
SHOULDER_Y = 28.85
UPPER_Y = 49.89
RIGHT_X = 59.69
LOWER_Y = -23.04
SWEEP_LENGTH = 90.67
HOLE_X = 22.5
HOLE_Y = -15.15
HOLE_RADIUS = 2.5
CHAMFER_WIDTH = 5.0

body = s3d.extrude("Body", s3d.poly([(0, 0), (SHOULDER_X, SHOULDER_Y), (SHOULDER_X, UPPER_Y), (RIGHT_X, UPPER_Y), (RIGHT_X, LOWER_Y), (0, LOWER_Y)]), SWEEP_LENGTH)
body = s3d.at(body, x=-RIGHT_X / 2, y=-(UPPER_Y + LOWER_Y) / 2)
s3d.hole(body, 2 * HOLE_RADIUS, on=(HOLE_X - RIGHT_X / 2, HOLE_Y - (UPPER_Y + LOWER_Y) / 2))
s3d.chamfer(body, CHAMFER_WIDTH, angle=20)
