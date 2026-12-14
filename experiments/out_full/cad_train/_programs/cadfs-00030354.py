import sand3d as s3d

X_LEFT = -25.07
Y_LOWER = 34.92
Y_UPPER = 58.87
X_INNER = -3.53
X_LOWER_LEFT = -35.35
Y_BOTTOM_LEFT = -2.12
DEPTH = 68.84

profile = s3d.poly([(0, Y_LOWER - Y_BOTTOM_LEFT), (0, Y_UPPER - Y_BOTTOM_LEFT), (X_INNER - X_LEFT, Y_UPPER - Y_BOTTOM_LEFT), (0 - X_LEFT, 0 - Y_BOTTOM_LEFT), (X_LOWER_LEFT - X_LEFT, 0)])
solid = s3d.extrude("ExtrudedProfile", profile, DEPTH)
solid = s3d.at(solid, x=(X_LEFT + X_LOWER_LEFT) / -2, y=-(Y_BOTTOM_LEFT + Y_UPPER) / 2)