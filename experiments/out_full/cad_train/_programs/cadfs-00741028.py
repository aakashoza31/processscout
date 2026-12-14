import sand3d as s3d

X_LEFT = -25.63
X_STEP = 4.37
X_RIGHT = 29.37
Y_BOTTOM = -15.0
Y_STEP = 0.0
Y_TOP = 15.0
BODY_DEPTH = 30.0
NOTCH_DEPTH = 5.0
NOTCH_RADIUS = 7.5
NOTCH_Y = -15.04
NOTCH_CENTERS_X = (-15.56, 19.44)

body = s3d.extrude("Stepped extrusion", s3d.poly([(X_LEFT, Y_BOTTOM), (X_RIGHT, Y_BOTTOM), (X_RIGHT, Y_STEP), (X_STEP, Y_STEP), (X_STEP, Y_TOP), (X_LEFT, Y_TOP)]), BODY_DEPTH)
s3d.hole(body, 2 * NOTCH_RADIUS, depth=NOTCH_DEPTH, on=[(x, NOTCH_Y) for x in NOTCH_CENTERS_X])
