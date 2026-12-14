import sand3d as s3d

WIDTH = 38.1
TOP_THICKNESS = 9.525
STEM_WIDTH = 9.525
STEM_HEIGHT = 28.575
DEPTH = 38.1
CUT_DEPTH = 25.4
CUT_HEIGHT = 6.35
CUT_ONE_Z = 25.4
CUT_TWO_Z_HEIGHT = 25.4

upper = s3d.at(s3d.box("upper", WIDTH, TOP_THICKNESS, DEPTH), y=14.2875)
support = s3d.at(s3d.box("support", STEM_WIDTH, STEM_HEIGHT, DEPTH), y=-4.7625)
cut_one = s3d.at(s3d.box("cut one", CUT_DEPTH, CUT_HEIGHT, CUT_ONE_Z), x=6.35, y=6.35)
s3d.cut(support, cut_one)
cut_two = s3d.at(s3d.box("cut two", CUT_DEPTH, CUT_HEIGHT, CUT_TWO_Z_HEIGHT), x=6.35, y=-6.35, z=12.7)
s3d.cut(support, cut_two)
s3d.merge(upper, support)