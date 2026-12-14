import sand3d as s3d
BLOCK_LEN = 80.0
BLOCK_WID = 50.0
BLOCK_THK = 12.0
ARC_CTRL_X = BLOCK_LEN + 20.0
ARC_CTRL_Y = BLOCK_WID / 2.0
POCKET_LEN = 30.0
POCKET_WID = 20.0
POCKET_DEPTH = 8.0
HOLE_DIA = 8.0
HOLE_OFF_X = 20.0
HOLE_OFF_Y = 10.0
base = s3d.extrude("Base", s3d.poly([(0, 0), (BLOCK_LEN, 0), s3d.arc(through=(ARC_CTRL_X, ARC_CTRL_Y), to=(0, BLOCK_WID))]), BLOCK_THK)
s3d.pocket(base, s3d.rect(POCKET_LEN, POCKET_WID), depth=POCKET_DEPTH, on=base.face("top"))