import sand3d as s3d

BOX_LENGTH = 10
BOX_WIDTH = 10
BOX_HEIGHT = 10
RECT_WIDTH = 2
RECT_HEIGHT = 2
CUT_DEPTH = 2

body = s3d.box("result", BOX_LENGTH, BOX_WIDTH, BOX_HEIGHT)
cutter = s3d.at(s3d.box("square_blind_cutter", CUT_DEPTH + CUT_DEPTH / 100, RECT_WIDTH, RECT_HEIGHT), x=BOX_LENGTH / 2 + CUT_DEPTH / 200 - CUT_DEPTH / 2)
s3d.cut(body, cutter)