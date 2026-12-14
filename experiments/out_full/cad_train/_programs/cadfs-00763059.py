import sand3d as s3d

X0 = 0.0
Y0 = 0.0
X1 = -66.548
Y1 = 0.0
X2 = -169.48
Y2 = 37.46
X3 = -159.37
Y3 = 9.68
X4 = -157.94
Y4 = 10.2
X5 = -166.93
Y5 = 34.91
X6 = -66.82
Y6 = -1.524
X7 = 0.0
Y7 = -1.524
EXTRUSION_DEPTH = 1828.8

X_SHIFT = -(X0 + X2) / 2
Y_SHIFT = -(Y2 + Y6) / 2
PROFILE_POINTS = [
    (X0 + X_SHIFT, Y0 + Y_SHIFT),
    (X1 + X_SHIFT, Y1 + Y_SHIFT),
    (X2 + X_SHIFT, Y2 + Y_SHIFT),
    (X3 + X_SHIFT, Y3 + Y_SHIFT),
    (X4 + X_SHIFT, Y4 + Y_SHIFT),
    (X5 + X_SHIFT, Y5 + Y_SHIFT),
    (X6 + X_SHIFT, Y6 + Y_SHIFT),
    (X7 + X_SHIFT, Y7 + Y_SHIFT),
]
solid = s3d.extrude("ParametricSolid", s3d.poly(PROFILE_POINTS), EXTRUSION_DEPTH)