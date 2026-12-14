import sand3d as s3d

X1 = 1104.9
X2 = 1409.7
X3 = 1701.8
X4 = 2006.6
Z1 = -184.15
Z2 = -374.65
Z3 = -558.8
Z4 = -774.7
DEPTH = 1727.2

profile = s3d.poly([(0, 0), (X1, 0), (X1, Z1), (X2, Z1), (X2, Z2), (X3, Z2), (X3, Z3), (X4, Z3), (X4, Z4), (0, Z4)])
solid = s3d.extrude("SteppedSolid", profile, DEPTH, on=s3d.Frame((0, DEPTH / 2, 0), normal=(0, -1, 0), up=(0, 0, 1)))