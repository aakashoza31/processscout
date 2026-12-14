import sand3d as s3d
ROD_RADIUS = 3.175
ROD_LENGTH = 25.4
CUT_CENTER_X = 25.6
CUT_RADIUS = 3.17
CUT_DEPTH = 50.8
rod = s3d.at(s3d.cylinder("rod", ROD_RADIUS * 2, ROD_LENGTH), ry=90, x=-ROD_LENGTH / 2, z=ROD_RADIUS)
s3d.hole(rod, CUT_RADIUS * 2, depth=CUT_DEPTH, on=(CUT_CENTER_X - ROD_LENGTH / 2, 0))