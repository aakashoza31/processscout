import sand3d as s3d

LEFT_X = 158.22
LOWER_JOIN_X = 666.22
FAR_X = 1961.62
PROFILE_HEIGHT = 469.9
EXTRUSION_DEPTH = 508.0
CUT_END_X = 1072.62
CUT_LOWER_Y = -469.9
CUT_UPPER_Y = -222.25
CUT_DEPTH = 368.3

body = s3d.extrude("Wedge", s3d.poly([(-901.7, 234.95), (-393.7, 234.95), (901.7, -234.95), (-901.7, -234.95)]), EXTRUSION_DEPTH)
cutter = s3d.at(s3d.box("CutTool", CUT_END_X - LEFT_X, CUT_UPPER_Y - CUT_LOWER_Y, CUT_DEPTH), x=(CUT_END_X - FAR_X) / 2, y=(CUT_LOWER_Y + CUT_UPPER_Y) / 2 + PROFILE_HEIGHT / 2)
s3d.cut(body, cutter)