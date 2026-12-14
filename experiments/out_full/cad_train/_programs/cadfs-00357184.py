import sand3d as s3d

DIAMETER = 50.8
EXTRUSION_DEPTH = 635.0
CUT_X_START = -31.57
CUT_X_END = 31.93
CUT_DEPTH = 25.4
CUT_HEIGHT = 50.8
FILLET_RADIUS = 5.08

body = s3d.cylinder("MainBody", DIAMETER, EXTRUSION_DEPTH)
cutter = s3d.at(s3d.box("FrontCut", CUT_X_END - CUT_X_START, CUT_DEPTH, CUT_HEIGHT), x=(CUT_X_START + CUT_X_END) / 2, y=-CUT_DEPTH / 2)
s3d.cut(body, cutter)
s3d.fillet(body, FILLET_RADIUS, edges="top")