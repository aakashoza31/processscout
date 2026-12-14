import sand3d as s3d

ROD_RADIUS = 3.0
ROD_LENGTH = 165.1
CUT_DEPTH = 25.4
CUT_Y = -1.48
CUT_X_MIN = -4.72
CUT_X_MAX = 14.88
CUT_Y_MAX = -7.46

Y_SHIFT = -(ROD_RADIUS + CUT_Y) / 2
rod = s3d.cylinder("Rod", 2 * ROD_RADIUS, ROD_LENGTH)
rod = s3d.at(rod, y=Y_SHIFT)
cutter = s3d.box("chord cutter", 4 * ROD_RADIUS, 4 * ROD_RADIUS, ROD_LENGTH)
cutter = s3d.at(cutter, y=Y_SHIFT + CUT_Y - 2 * ROD_RADIUS)
rod = s3d.cut(rod, cutter)