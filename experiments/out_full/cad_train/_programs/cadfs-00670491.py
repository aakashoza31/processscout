import sand3d as s3d
import math

PART_WIDTH = 80.0
PART_LENGTH = 46.0
PART_THICKNESS = 20.0
HOLE_RADIUS = 16.0
HOLE_ANGLE = 45.0
HOLE_CENTER_X = -5.66

body = s3d.box("Body", PART_WIDTH, PART_LENGTH, PART_THICKNESS)
s3d.hole(body, HOLE_RADIUS * 2, depth=150.0, on=s3d.Frame((HOLE_CENTER_X, 0, PART_THICKNESS / 2), normal=(math.sin(math.radians(HOLE_ANGLE)), 0, math.cos(math.radians(HOLE_ANGLE)))))