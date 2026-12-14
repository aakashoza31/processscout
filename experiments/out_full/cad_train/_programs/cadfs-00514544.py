import sand3d as s3d

X_LEFT = -1855.57
X_RIGHT = 1700.43
Y_BOTTOM = -1029.18
Y_TOP = 1002.82
NOTCH_X = 1217.83
NOTCH_Y = 545.62
BASE_OFFSET = 25.4
BASE_DEPTH = 285.75

plate = s3d.extrude("ParametricNotchedPlate", s3d.poly([(X_LEFT, Y_BOTTOM), (X_RIGHT, Y_BOTTOM), (X_RIGHT, NOTCH_Y), (NOTCH_X, NOTCH_Y), (NOTCH_X, Y_TOP), (X_LEFT, Y_TOP)]), BASE_DEPTH)
s3d.at(plate, x=-(X_LEFT + X_RIGHT) / 2, y=-(Y_BOTTOM + Y_TOP) / 2)