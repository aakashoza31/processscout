import sand3d as s3d

ROD_RADIUS = 12.7
ROD_LENGTH = 203.2
CUT_RADIUS = 12.7
CUT_CENTER_X = 203.27
CUT_DEPTH = 127.0
CUT_OFFSET = 25.4

rod = s3d.cylinder("Rod", 2 * ROD_RADIUS, ROD_LENGTH)
rod = s3d.at(rod, x=-ROD_LENGTH / 2, z=ROD_RADIUS, ry=90)