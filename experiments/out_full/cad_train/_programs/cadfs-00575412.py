import sand3d as s3d

X1 = 2743.2
X2 = 2438.4
X3 = 1828.8
X4 = 1524.0
Y_LOWER = 812.8
Y_MID = 1625.6
Y_TOP = 1828.8
Z_OFFSET = 25.4
Z_DEPTH = 1219.2
OPEN_X_START = 304.8
OPEN_X_END = X4
OPEN_Z_START = 304.8
OPEN_Z_END = 914.4

profile = [(0, 0), (X1, 0), (X1, Y_MID), (X2, Y_MID), (X2, Y_TOP), (X3, Y_TOP), (X3, Y_MID), (X4, Y_MID), (X4, Y_LOWER), (0, Y_LOWER)]
part = s3d.extrude("MainSolid", s3d.poly(profile), Z_DEPTH)
s3d.at(part, x=-X1 / 2, y=-Y_TOP / 2)
cutter = s3d.box("OpeningCutter", OPEN_X_END - OPEN_X_START + 1, Y_LOWER + 1, OPEN_Z_END - OPEN_Z_START + 1)
s3d.at(cutter, x=(OPEN_X_START + OPEN_X_END) / 2 - X1 / 2, y=Y_LOWER / 2 - Y_TOP / 2, z=OPEN_Z_START - Z_OFFSET - 0.5)
s3d.cut(part, cutter)