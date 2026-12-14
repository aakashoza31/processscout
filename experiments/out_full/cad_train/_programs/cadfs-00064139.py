import sand3d as s3d

X_MIN = -75.5
X_MAX = 42.3
Y_MIN = -75.28
Y_MAX = 37.41
BASE_HEIGHT = 50.8
CUT_Y_MAX = -42.55
CUT_BOTTOM = 24.22

WIDTH = X_MAX - X_MIN
DEPTH = Y_MAX - Y_MIN
Y_CENTRE = (Y_MIN + Y_MAX) / 2

shape = s3d.extrude("SteppedSolid", s3d.poly([(-DEPTH / 2, 0), (DEPTH / 2, 0), (DEPTH / 2, BASE_HEIGHT), (CUT_Y_MAX - Y_CENTRE, BASE_HEIGHT), (CUT_Y_MAX - Y_CENTRE, CUT_BOTTOM), (-DEPTH / 2, CUT_BOTTOM)]), WIDTH)
shape = s3d.at(shape, x=-WIDTH / 2, rx=90, rz=90)