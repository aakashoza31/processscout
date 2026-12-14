import sand3d as s3d

X_LEFT = -62.94
X_RIGHT = 57.06
Y_BOTTOM = -41.99
Y_TOP = 63.01
DEPTH = 28
ARC_START_X = -17.51
ARC_END_X = -6.95
HOLE_DIAMETER = 12

width = X_RIGHT - X_LEFT
height = Y_TOP - Y_BOTTOM
center_x = (X_LEFT + X_RIGHT) / 2
notch_x = (ARC_START_X + ARC_END_X) / 2 - center_x
body = s3d.extrude("Body", s3d.rect(width, height), DEPTH)
s3d.hole(body, HOLE_DIAMETER, on=(notch_x, height / 2))