import sand3d as s3d

SIDE = 50.8
LENGTH = 762
CUT_LENGTH = 19.05
CUT_DEPTH = 25.4
CUT_HEIGHT = 9.525

rail = s3d.box("ParametricRail", LENGTH, SIDE, SIDE)
s3d.cut(rail,
    s3d.at(s3d.box("Cut", CUT_LENGTH, CUT_DEPTH, CUT_HEIGHT), x=-558.8 + CUT_LENGTH / 2, y=-SIDE / 2 + CUT_DEPTH / 2, z=SIDE - CUT_HEIGHT),
    s3d.at(s3d.box("Cut", CUT_LENGTH, CUT_DEPTH, CUT_HEIGHT), x=-254 + CUT_LENGTH / 2, y=-SIDE / 2 + CUT_DEPTH / 2, z=SIDE - CUT_HEIGHT))