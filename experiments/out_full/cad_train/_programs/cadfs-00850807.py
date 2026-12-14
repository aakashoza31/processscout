import sand3d as s3d

HEIGHT = 140
OFFSET = 25
X_A = 5.74
Y_A = 19.16
X_B = 19.46
Y_B = 4.61
X_C = 13.72
Y_C = -14.55

prism = s3d.extrude("HexagonalPrism", s3d.poly([(X_A, Y_A), (X_B, Y_B), (X_C, Y_C), (-X_A, -Y_A), (-X_B, -Y_B), (-X_C, -Y_C)]), HEIGHT)