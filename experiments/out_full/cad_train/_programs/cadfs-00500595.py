import sand3d as s3d

X1 = 64.33
Y1 = 63.22
X2 = 22.58
Y2 = 87.32
X3 = 86.91
Y3 = 24.1
DEPTH = 200

prism = s3d.extrude("Hexagonal prism", s3d.poly([(X1, -Y1), (-X2, -Y2), (-X3, -Y3), (-X1, Y1), (X2, Y2), (X3, Y3)]), DEPTH)