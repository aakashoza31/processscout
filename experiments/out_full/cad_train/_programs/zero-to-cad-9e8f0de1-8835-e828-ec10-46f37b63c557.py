import sand3d as s3d

BLOCK_LEN = 80
BLOCK_WID = 60
BLOCK_HT = 20
TAB_LEN = 40
TAB_WID = 30
TAB_HT = 10
HOLE_DIA = 8
HOLE_CLEARANCE = 0.5
HOLE_DIA_EFF = HOLE_DIA + 2 * HOLE_CLEARANCE
CHAMFER_DIST = 0.5

TAB_CENTER_Y = BLOCK_WID / 2 - TAB_WID / 2

base = s3d.box("result", BLOCK_LEN, BLOCK_WID, BLOCK_HT)
tab = s3d.at(s3d.box("tab", TAB_LEN, TAB_WID, TAB_HT), y=TAB_CENTER_Y, z=BLOCK_HT)
s3d.join(base, tab)
s3d.hole(base, HOLE_DIA_EFF, on=(0, TAB_CENTER_Y))
s3d.chamfer(base, CHAMFER_DIST, edges="top")