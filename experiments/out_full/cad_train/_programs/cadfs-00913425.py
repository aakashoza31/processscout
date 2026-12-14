import sand3d as s3d

WIDTH = 152.4
HEIGHT = 101.6
DEPTH = 101.6
OFFSET = 25.4
CUT_DEPTH = 50.8
SMALL_CUT_WIDTH = 25.4
SMALL_CUT_DEPTH = 12.7
NOTCH_WIDTH = 50.8
NOTCH_HEIGHT = 25.4

body = s3d.extrude("ParametricSolid", s3d.poly([(-WIDTH / 2, HEIGHT / 2), (WIDTH / 2, HEIGHT / 2), (WIDTH / 2, -HEIGHT / 2), (0, 0), (-WIDTH / 2, -HEIGHT / 2)]), DEPTH)
e3 = s3d.at(s3d.box("E3_Cut", CUT_DEPTH, NOTCH_HEIGHT, DEPTH), x=WIDTH / 2 - CUT_DEPTH / 2, y=-HEIGHT / 2 + NOTCH_HEIGHT / 2)
s3d.cut(body, e3)
e4 = s3d.at(s3d.box("E4_Cut", SMALL_CUT_DEPTH, SMALL_CUT_DEPTH, SMALL_CUT_WIDTH), x=-WIDTH / 2 + SMALL_CUT_DEPTH / 2, y=0, z=SMALL_CUT_WIDTH / 2)
s3d.cut(body, e4)
e5 = s3d.at(s3d.box("E5_Cut", SMALL_CUT_DEPTH, SMALL_CUT_DEPTH, SMALL_CUT_WIDTH), x=WIDTH / 2 - SMALL_CUT_DEPTH / 2, y=0, z=SMALL_CUT_WIDTH / 2)
s3d.cut(body, e5)
e6 = s3d.at(s3d.box("E6_ThroughCut", NOTCH_WIDTH, NOTCH_HEIGHT, DEPTH * 2), x=NOTCH_WIDTH / 2, y=HEIGHT / 2 - NOTCH_HEIGHT / 2, z=-DEPTH / 2)
s3d.cut(body, e6)