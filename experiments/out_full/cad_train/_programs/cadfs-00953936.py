import sand3d as s3d
import math

MAJOR_RADIUS = 43.87
MINOR_RADIUS = 29.53
MAJOR_AXIS_X = -1.0
MAJOR_AXIS_Y = -0.0247
PLATE_THICKNESS = 1.0
OFFSET_DISTANCE = 25.4
# Sketch text centres and nominal font heights, in millimetres.
S_X = -18.66
S_Y = 0.0
S_HEIGHT = 25.64
F_X = 0.0
F_Y = -14.21
F_HEIGHT = 23.45
ELLIPSE_ANGLE = math.degrees(math.atan2(MAJOR_AXIS_Y, MAJOR_AXIS_X))

plate = s3d.extrude("Elliptical plate", s3d.ellipse(2 * MAJOR_RADIUS, 2 * MINOR_RADIUS), PLATE_THICKNESS)
plate = s3d.at(plate, z=OFFSET_DISTANCE)
plate = s3d.transform(plate, rz=ELLIPSE_ANGLE)
plate = s3d.cut(plate,
    s3d.at(s3d.extrude("s opening", s3d.text("s", S_HEIGHT), PLATE_THICKNESS * 3), x=S_X, y=S_Y, z=OFFSET_DISTANCE - PLATE_THICKNESS),
    s3d.at(s3d.extrude("F opening", s3d.text("F", F_HEIGHT), PLATE_THICKNESS * 3), x=F_X, y=F_Y, z=OFFSET_DISTANCE - PLATE_THICKNESS))