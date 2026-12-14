import sand3d as s3d

X0 = -48.8
Y0 = 51.15
X1 = 10.91
Y1 = 53.26
X2 = 36.37
Y2 = 27.92
X3 = 21.47
Y3 = -19.36
X4 = -46.22
Y4 = -11.97
DEPTH = 25.4

s3d.extrude("ExtrudedSketch", s3d.poly([(X0, Y0), (X1, Y1), (X2, Y2), (X3, Y3), (X4, Y4)]), DEPTH)