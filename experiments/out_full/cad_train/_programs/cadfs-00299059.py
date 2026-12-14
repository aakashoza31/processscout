import sand3d as s3d

X_LEFT = -116.44
X_RIGHT = 10.56
Y_BOTTOM = -23.9
Y_TOP = 14.2
DEPTH = 25.4
CUT_X_LEFT = -29.17
CUT_X_RIGHT = -18.35
CUT_Z_BOTTOM = -16.54
CUT_Z_TOP = 6.02

body = s3d.box("Body", X_RIGHT - X_LEFT, Y_TOP - Y_BOTTOM, DEPTH)
cutter = s3d.at(s3d.box("CutTool", CUT_X_RIGHT - CUT_X_LEFT, (Y_TOP - Y_BOTTOM) * 3, CUT_Z_TOP - CUT_Z_BOTTOM), x=(CUT_X_LEFT + CUT_X_RIGHT) / 2 - (X_LEFT + X_RIGHT) / 2, y=0, z=CUT_Z_BOTTOM)
s3d.cut(body, cutter)