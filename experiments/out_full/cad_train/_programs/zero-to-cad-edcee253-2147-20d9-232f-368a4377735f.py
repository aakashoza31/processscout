import sand3d as s3d

BLOCK_LEN = 80.0
BLOCK_WID = 40.0
BLOCK_THK = 10.0
CENTER_GAP_W = 20.0
CENTER_GAP_H = 30.0
HOLE_DIA = 5.0
HOLE_OFF = 5.0
RIB_THK = 3.0
RIB_HGT = 6.0
SIDE_RELIEF_LEN = 15.0
SIDE_RELIEF_WID = 10.0
RELIEF_DEPTH = 4.0
OUTER_CHAMFER = 1.0
RIB_CHAMFER = 0.5

base = s3d.extrude("Clamp", s3d.poly([(-BLOCK_LEN / 2, -BLOCK_WID / 2), (BLOCK_LEN / 2, -BLOCK_WID / 2), (BLOCK_LEN / 2, BLOCK_WID / 2), (BLOCK_LEN / 4, BLOCK_WID / 2), (BLOCK_LEN / 4, BLOCK_WID / 4), (-BLOCK_LEN / 4, BLOCK_WID / 4), (-BLOCK_LEN / 4, BLOCK_WID / 2), (-BLOCK_LEN / 2, BLOCK_WID / 2)]), BLOCK_THK)
s3d.pocket(base, s3d.rect(CENTER_GAP_W, CENTER_GAP_H), depth=BLOCK_THK)
s3d.pocket(base, s3d.rect(SIDE_RELIEF_LEN, SIDE_RELIEF_WID), depth=RELIEF_DEPTH, on=base.face("bottom").move(x=BLOCK_LEN / 2 - SIDE_RELIEF_LEN / 2))
s3d.chamfer(base, OUTER_CHAMFER, edges="side")
rib = s3d.at(s3d.box("Rib", BLOCK_LEN - 2 * HOLE_OFF, RIB_THK, RIB_HGT), z=BLOCK_THK)
s3d.join(base, rib)
s3d.chamfer(base, RIB_CHAMFER, edges="side")
s3d.hole(base, HOLE_DIA, on=[(BLOCK_LEN / 2 - HOLE_OFF, BLOCK_WID / 2 - HOLE_OFF), (-BLOCK_LEN / 2 + HOLE_OFF, BLOCK_WID / 2 - HOLE_OFF), (-BLOCK_LEN / 2 + HOLE_OFF, -BLOCK_WID / 2 + HOLE_OFF), (BLOCK_LEN / 2 - HOLE_OFF, -BLOCK_WID / 2 + HOLE_OFF)])