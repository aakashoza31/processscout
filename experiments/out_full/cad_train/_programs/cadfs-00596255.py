import sand3d as s3d

X0 = -1.83
Y0 = -3.19
X1 = -3.68
Y1 = -0.0233
X2 = -1.85
Y2 = 3.16
X3 = 1.81
Y3 = 3.18
X4 = 3.66
Y4 = 0.00648
X5 = 1.84
Y5 = -3.18
EXTRUSION_DEPTH = 25.0

prism = s3d.extrude("HexagonalPrism", [(X0, Y0), (X1, Y1), (X2, Y2), (X3, Y3), (X4, Y4), (X5, Y5)], EXTRUSION_DEPTH)