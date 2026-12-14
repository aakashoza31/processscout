import sand3d as s3d

X_LEFT = -4
X_INNER = 3
X_RIGHT = 5
Y_LOWER = -5.33
Y_MID = -3.33
Y_UPPER = 2.67
EXTRUSION_DEPTH = 10

body = s3d.extrude("ExtrudedProfile", s3d.poly([(X_LEFT - 0.5, Y_MID - 0.5), (X_INNER - 0.5, Y_MID - 0.5), (X_INNER - 0.5, Y_UPPER - 0.5), (X_RIGHT - 0.5, Y_UPPER - 0.5), (X_RIGHT - 0.5, Y_LOWER - 0.5), (X_LEFT - 0.5, Y_LOWER - 0.5)]), EXTRUSION_DEPTH)