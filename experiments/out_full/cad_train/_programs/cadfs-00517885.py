import sand3d as s3d

SHAFT_RADIUS = 3.175
SHAFT_LENGTH = 63.5
HEAD_DEPTH = 6.35
HEAD_RADIUS = 5.13
CYLINDER_SEGMENTS = 96

# Rounded to 0.01: measured vertices of the source hex-head sketch, in order.
HEX_POINTS = [(2.62, 5.31), (5.91, 0.38), (3.28, -4.93), (-2.62, -5.31), (-5.91, -0.38), (-3.28, 4.93)]

head = s3d.extrude("head", s3d.poly(HEX_POINTS), HEAD_DEPTH)
shaft = s3d.at(s3d.cylinder("shaft", SHAFT_RADIUS * 2, SHAFT_LENGTH), z=HEAD_DEPTH)
s3d.join(head, shaft)