import sand3d as s3d
import math

MAJOR_RADIUS = 21.25
MINOR_RADIUS = 10.15
MAJOR_AXIS_X = -0.834
MAJOR_AXIS_Y = -0.551
THICKNESS = 6.858
SKETCH_OFFSET = 25.4
HOLE_X = 5.7
HOLE_Y = 3.06
HOLE_RADIUS = 6.05
HOLE_DEPTH = 5.08

ellipse_angle = math.degrees(math.atan2(MAJOR_AXIS_Y, MAJOR_AXIS_X))
body = s3d.extrude("Elliptical body", s3d.ellipse(2 * MAJOR_RADIUS, 2 * MINOR_RADIUS), THICKNESS)
body = s3d.at(body, rz=ellipse_angle)
s3d.hole(body, 2 * HOLE_RADIUS, depth=HOLE_DEPTH, on=s3d.Frame((HOLE_X, HOLE_Y, THICKNESS)))