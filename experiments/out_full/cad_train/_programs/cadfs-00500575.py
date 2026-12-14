import sand3d as s3d

X_A = -105.45
Y_A = -13.22
X_B = -38.2
Y_B = 27.17
X_C = 4.84
Y_C = 0
EXTRUSION_DEPTH = 25.4

PROFILE_WIDTH = X_C - X_A
PROFILE_DEPTH = Y_B - Y_A

prism = s3d.extrude("TriangularPrism", s3d.poly([(X_A - (X_A + X_C) / 2, Y_A - (Y_A + Y_B) / 2), (X_B - (X_A + X_C) / 2, Y_B - (Y_A + Y_B) / 2), (X_C - (X_A + X_C) / 2, Y_C - (Y_A + Y_B) / 2)]), EXTRUSION_DEPTH)