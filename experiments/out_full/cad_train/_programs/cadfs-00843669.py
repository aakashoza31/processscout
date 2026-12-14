import sand3d as s3d
ROD_RADIUS = 7.239
ROD_LENGTH = 203.2
ROD_START = 0.0
HOLE_RADIUS = 3.175
HOLE_CENTER_HEIGHT = 6.35
HOLE_CUT_LENGTH = 50.8
rod = s3d.cylinder("ExtrudedRod", 2 * ROD_RADIUS, ROD_LENGTH)
rod = s3d.at(rod, z=ROD_START)
cutter = s3d.cylinder("TransverseCut", 2 * HOLE_RADIUS, HOLE_CUT_LENGTH)
cutter = s3d.at(cutter, x=-HOLE_CUT_LENGTH / 2, y=0, z=ROD_START + HOLE_CENTER_HEIGHT, ry=90)
rod = s3d.cut(rod, cutter)