import sand3d as s3d

HEIGHT = 10
RADIUS = 5
CUT_WIDTH = 2
CUT_DEPTH = 2
CUT_HEIGHT = 10
CUT_Z = 5

result = s3d.cylinder("result", RADIUS * 2, HEIGHT)
cutter = s3d.at(s3d.box("cutter", CUT_WIDTH, CUT_DEPTH, CUT_HEIGHT), z=CUT_Z - CUT_HEIGHT / 2)
s3d.cut(result, cutter)