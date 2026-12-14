import sand3d as s3d

BLOCK_LEN = 80.0
BLOCK_WID = 60.0
BLOCK_THK = 12.0
POCKET_W = 30.0
POCKET_H = 20.0
POCKET_DEPTH = 8.0
HOLE_DIA = 5.5
HOLE_PATTERN_RADIUS = 25.0
CS_DIA = 9.0
CS_DEPTH = 2.0
EDGE_FILLET = 2.0
TOP_CHAMFER = 0.8
RIB_THK = 2.0
RIB_OFFSET = 10.0

base = s3d.box("Part", BLOCK_LEN, BLOCK_WID, BLOCK_THK)
front = s3d.Frame((0, BLOCK_WID / 2, 1), normal=(0, -1, 0))
rect_cut = s3d.extrude("pocket rectangle", s3d.rect(POCKET_W, POCKET_H - POCKET_W), POCKET_DEPTH, on=front)
round_cut = s3d.extrude("pocket round end", s3d.circle(POCKET_W), POCKET_DEPTH, on=front)
s3d.join(rect_cut, round_cut)
s3d.cut(base, rect_cut)
s3d.hole(base, CS_DIA, on=s3d.ring(6, HOLE_PATTERN_RADIUS))
pad = s3d.extrude("raised pad", s3d.rect(BLOCK_LEN - 2 * RIB_OFFSET, BLOCK_WID - 2 * RIB_OFFSET, r=EDGE_FILLET), RIB_THK, on=base.face("top"))
s3d.chamfer(pad, TOP_CHAMFER, edges="top", angle=30)
s3d.join(base, pad)