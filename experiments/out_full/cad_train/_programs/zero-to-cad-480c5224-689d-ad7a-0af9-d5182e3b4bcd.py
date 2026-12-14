import sand3d as s3d

HEIGHT = 60
DIAMETER = 20
CUT_WIDTH = 3
CUT_DEPTH = 1
CUT_HEIGHT = 2.5
CUT_X = DIAMETER - CUT_WIDTH / 2
ROTATION_ANGLE = 0

body = s3d.at(s3d.cylinder("body", DIAMETER * 2, HEIGHT), z=-HEIGHT / 2)
cutter = s3d.at(s3d.box("cutter", CUT_WIDTH, CUT_DEPTH, CUT_HEIGHT), x=CUT_X)
s3d.cut(body, cutter)