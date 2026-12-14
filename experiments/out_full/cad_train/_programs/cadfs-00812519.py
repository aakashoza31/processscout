import sand3d as s3d

RADIUS = 25.0
DEPTH = 150.0
START_Z = 25.0
CENTER_X = -1.8
CUT_LEFT_X = -16.39
CUT_RIGHT_X = 14.39
CUT_BOTTOM_Z = 109.03
CUT_TOP_Z = 136.1
CUT_DEPTH_EACH_SIDE = 25.0

body = s3d.cylinder("CylindricalBody", 2 * RADIUS, DEPTH)
cutter = s3d.at(s3d.box("RectangularCut", CUT_RIGHT_X - CUT_LEFT_X, 2 * CUT_DEPTH_EACH_SIDE, CUT_TOP_Z - CUT_BOTTOM_Z), x=(CUT_LEFT_X + CUT_RIGHT_X) / 2 - CENTER_X, z=CUT_BOTTOM_Z - START_Z)
s3d.cut(body, cutter)