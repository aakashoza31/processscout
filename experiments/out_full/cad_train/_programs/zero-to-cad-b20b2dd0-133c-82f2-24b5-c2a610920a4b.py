import sand3d as s3d

BOX_LENGTH = 20
BOX_WIDTH = 10
BOX_HEIGHT = 5
NOTCH_WIDTH = 5
NOTCH_HEIGHT = 5
CUT_DEPTH = 2

part = s3d.box("Part", BOX_LENGTH, BOX_WIDTH, BOX_HEIGHT)
cutter = s3d.at(s3d.box("cutter", NOTCH_WIDTH, CUT_DEPTH + 1, NOTCH_HEIGHT + 2), y=BOX_WIDTH / 2 - CUT_DEPTH / 2, z=BOX_HEIGHT / 2)
s3d.cut(part, cutter)