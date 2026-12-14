import sand3d as s3d

X_LEFT = -42.79
X_RIGHT = 33.41
X_INNER = 24.26
Y_BOTTOM = 40.73
Y_TOP = 66.13
Y_INNER = 49.53
DEPTH = 3.175

WIDTH = X_RIGHT - X_LEFT
HEIGHT = Y_TOP - Y_BOTTOM

profile = s3d.poly([
    (X_LEFT, Y_BOTTOM),
    (X_RIGHT, Y_BOTTOM),
    (X_INNER, Y_INNER),
    (X_LEFT, Y_TOP),
])
part = s3d.extrude("ExtrudedProfile", profile, DEPTH)
s3d.at(part, x=-(X_LEFT + X_RIGHT) / 2, y=- (Y_BOTTOM + Y_TOP) / 2)
