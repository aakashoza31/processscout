import sand3d as s3d

BASE_WIDTH = 80.0
BASE_DEPTH = 60.0
BASE_HEIGHT = 10.0
POCKET_WIDTH = 40.0
POCKET_DEPTH = 30.0
POCKET_CUT_DEPTH = 5.0
POCKET_CENTER_DIA = 15.0
GROOVE_WIDTH = 5.0
GROOVE_DEPTH = 2.0
CHAMFER_SIZE = 1.0
TAB_WIDTH = 10.0
TAB_HEIGHT = 4.0
TAB_LENGTH = 6.0

base = s3d.extrude("base", s3d.rect(BASE_WIDTH, BASE_DEPTH, chamfer=CHAMFER_SIZE), BASE_HEIGHT)
s3d.pocket(base, s3d.rect(POCKET_WIDTH, POCKET_DEPTH), depth=POCKET_CUT_DEPTH, on=base.face("top"))
s3d.hole(base, POCKET_CENTER_DIA, depth=POCKET_CUT_DEPTH, on=base.face("top"))
# Groove as a shallow rectangular annular profile, cut down from the top.
groove_outer = s3d.rect(BASE_WIDTH, BASE_DEPTH)
groove_inner = s3d.rect(BASE_WIDTH - 2 * GROOVE_WIDTH, BASE_DEPTH - 2 * GROOVE_WIDTH)
groove_tool = s3d.extrude("groove cutter", groove_outer, GROOVE_DEPTH)
groove_tool = s3d.cut(groove_tool, s3d.extrude("groove core", groove_inner, GROOVE_DEPTH))
groove_tool = s3d.at(groove_tool, z=BASE_HEIGHT - GROOVE_DEPTH)
s3d.cut(base, groove_tool)
tab = s3d.box("tab", TAB_WIDTH, TAB_LENGTH, TAB_HEIGHT)
tab = s3d.at(tab, x=0, y=BASE_DEPTH / 2 + TAB_LENGTH / 2, z=(BASE_HEIGHT - TAB_HEIGHT) / 2)
s3d.join(base, tab)