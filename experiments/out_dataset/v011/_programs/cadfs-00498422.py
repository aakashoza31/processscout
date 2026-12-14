import sand3d as s3d

BASE_X = 100.6
BASE_Y = 102.59
BASE_X_OTHER = 102.59
BASE_Y_OTHER = 100.6
HEIGHT = 152.4
CUT_WIDTH = 118.51
CUT_HEIGHT = 111.65
CUT_OFFSET = 25.4
CUT_DEPTH = 203.2

base = s3d.poly([(-BASE_X, BASE_X_OTHER), (BASE_X_OTHER, BASE_Y), (BASE_X, -BASE_X_OTHER), (-BASE_X_OTHER, -BASE_Y)])
pyramid = s3d.loft("Pyramid", s3d.at(base, z=0), s3d.at(s3d.circle(0.001), z=HEIGHT))
cut = s3d.at(s3d.box("RemovalTool", CUT_WIDTH, CUT_HEIGHT, CUT_DEPTH), x=CUT_WIDTH/2, y=CUT_HEIGHT/2, z=CUT_OFFSET)
s3d.cut(pyramid, cut)