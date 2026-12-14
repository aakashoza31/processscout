import sand3d as s3d

X_LEFT = -57.44
X_RIGHT = 18.76
X_UPPER_LEFT = -56.47
Y_BOTTOM = -37.61
Y_MID = -12.21
Y_TOP = 13.18
EXTRUSION_DEPTH = 50.8

s3d.extrude("ExtrudedProfile", s3d.poly([(X_LEFT, Y_BOTTOM), (X_RIGHT, Y_BOTTOM), (X_RIGHT, Y_MID), (X_UPPER_LEFT, Y_TOP)]), EXTRUSION_DEPTH, on=s3d.Frame((-(X_LEFT + X_RIGHT) / 2, -(Y_BOTTOM + Y_TOP) / 2, 0)))