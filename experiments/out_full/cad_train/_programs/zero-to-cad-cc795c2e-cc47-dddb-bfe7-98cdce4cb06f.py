import sand3d as s3d

BOX_WIDTH = 10
BOX_DEPTH = 10
BOX_HEIGHT = 5
RECT_WIDTH = 2
RECT_DEPTH = 2
CUT_DEPTH = 2
ROTATION_ANGLE = 45

base = s3d.box("result", BOX_WIDTH, BOX_DEPTH, BOX_HEIGHT)
cutter = s3d.at(s3d.box("bottom_pocket_cutter", RECT_WIDTH, RECT_DEPTH, CUT_DEPTH), z=0, rz=ROTATION_ANGLE)
s3d.cut(base, cutter)