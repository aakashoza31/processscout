import sand3d as s3d

BASE_WIDTH = 40
BASE_DEPTH = 30
BASE_HEIGHT = 10
POCKET_WIDTH = 20
POCKET_DEPTH = 10
POCKET_CUT_DEPTH = 5

base = s3d.box("base", BASE_WIDTH, BASE_DEPTH, BASE_HEIGHT)
s3d.pocket(base, s3d.rect(POCKET_WIDTH, POCKET_DEPTH), depth=POCKET_CUT_DEPTH, on=base.face("top"))