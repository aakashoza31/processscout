import sand3d as s3d

OUTER_WIDTH = 88.9
OUTER_HEIGHT = 152.4
OUTER_DEPTH = 25.4
CUT_WIDTH = 81.73
CUT_HEIGHT = 13.83
CUT_DEPTH = 151.13

body = s3d.box("ParametricSolid", OUTER_WIDTH, OUTER_HEIGHT, OUTER_DEPTH)
cutter = s3d.at(s3d.box("InternalPassage", CUT_WIDTH, CUT_DEPTH + 0.01, CUT_HEIGHT), x=0.0174, y=0.635, z=6.42)
s3d.cut(body, cutter)