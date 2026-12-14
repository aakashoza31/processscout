import sand3d as s3d

X_MIN = -65.73
X_MAX = 98.76
Y_MIN = -65.1
Y_MAX = 28.64
CORNER_CUT = 25.4
BASE_OFFSET = 25.4
HEIGHT = 131.064

WIDTH = X_MAX - X_MIN
DEPTH = Y_MAX - Y_MIN
CENTER_X = (X_MAX + X_MIN) / 2
CENTER_Y = (Y_MAX + Y_MIN) / 2

solid = s3d.extrude("Solid", s3d.poly([
    (X_MIN + CORNER_CUT, Y_MIN),
    (X_MAX - CORNER_CUT, Y_MIN),
    (X_MAX, Y_MIN + CORNER_CUT),
    (X_MAX, Y_MAX - CORNER_CUT),
    (X_MAX - CORNER_CUT, Y_MAX),
    (X_MIN + CORNER_CUT, Y_MAX),
    (X_MIN, Y_MAX - CORNER_CUT),
    (X_MIN, Y_MIN + CORNER_CUT),
]), HEIGHT)
s3d.at(solid, x=CENTER_X, y=CENTER_Y, z=BASE_OFFSET)