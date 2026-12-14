import sand3d as s3d

CONSTRUCTION_RADIUS = 58.36
EXTRUSION_DEPTH = 304.8
X0 = -30.6
Y0 = 49.7
X1 = 37.81
Y1 = 44.46
X2 = 53.97
Y2 = -22.22
X3 = -4.45
Y3 = -58.19
X4 = -56.72
Y4 = -13.75

part = s3d.extrude("ExtrudedPentagonalProfile", s3d.poly([(X0, Y0), (X1, Y1), (X2, Y2), (X3, Y3), (X4, Y4)]), EXTRUSION_DEPTH)