import sand3d as s3d
FIRST_DEPTH = 25.4
SECOND_DEPTH = 25.4
TOTAL_DEPTH = FIRST_DEPTH + SECOND_DEPTH
X_A = -31.6
Y_A = -34.93
X_B = -6.05
Y_B = 37.15
X_C = 30.26
Y_C = -14.62
PROFILE = s3d.poly([(X_A, Y_A), (X_B, Y_B), (X_C, Y_C)])
prism = s3d.extrude("TriangularPrism", PROFILE, TOTAL_DEPTH)
s3d.at(prism, x=-(X_A + X_B + X_C) / 3, y=-(Y_A + Y_B + Y_C) / 3)