import sand3d as s3d

X_LEFT = -30
X_TOP_RIGHT = 30
X_LOWER_RIGHT = 58.01
X_BOTTOM_RIGHT = 19.28
Y_ORIGIN = 0
Y_TOP = 25
Y_LOWER_RIGHT = -15
Y_BOTTOM_RIGHT = -25
Y_LEFT_BOTTOM = -16.54
HALF_DEPTH = 25

# The outline follows the six sketch vertices in order.
profile = s3d.poly([(X_LEFT, Y_ORIGIN), (X_LEFT, Y_TOP), (X_TOP_RIGHT, Y_TOP), (X_LOWER_RIGHT, Y_LOWER_RIGHT), (X_BOTTOM_RIGHT, Y_BOTTOM_RIGHT), (X_LEFT, Y_LEFT_BOTTOM)])
part = s3d.extrude("ExtrudedProfile", profile, 2 * HALF_DEPTH, both=True)
part = s3d.at(part, x=-(X_LEFT + X_LOWER_RIGHT) / 2, z=HALF_DEPTH)
