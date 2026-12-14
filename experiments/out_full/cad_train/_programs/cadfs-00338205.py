import sand3d as s3d
import math

LOWER_RADIUS = 35
UPPER_RADIUS = 41.5
PART_HEIGHT = 75
INNER_RADIUS = 33.5
INNER_DEPTH = 53
NOTCH_DEPTH = 55
NOTCH_X0 = 37.83
NOTCH_Z0 = 51.9
NOTCH_X1 = 40.55
NOTCH_Z1 = 51.9
NOTCH_X2 = 42.3
NOTCH_Z2 = 75
NOTCH_X3 = 32.98
NOTCH_Z3 = 75

body = s3d.extrude("LoftedBody", s3d.circle(2 * LOWER_RADIUS), PART_HEIGHT, taper=-math.degrees(math.atan((UPPER_RADIUS - LOWER_RADIUS) / PART_HEIGHT)))
s3d.hole(body, 2 * INNER_RADIUS, depth=INNER_DEPTH, on=body.face("bottom"))
notch_profile = s3d.poly([(NOTCH_X0, NOTCH_Z0), (NOTCH_X1, NOTCH_Z1), (NOTCH_X2, NOTCH_Z2), (NOTCH_X3, NOTCH_Z3)])
notch = s3d.extrude("NotchCutter", notch_profile, NOTCH_DEPTH)
notch = s3d.at(notch, y=NOTCH_DEPTH / 2, rx=90)
s3d.cut(body, notch)