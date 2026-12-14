import sand3d as s3d

BLOCK_LEN = 80.0
BLOCK_WID = 50.0
BLOCK_HT = 20.0
POCKET_LEN = 40.0
POCKET_WID = 30.0
POCKET_DEPTH = 10.0
MOUNT_HOLE_DIA = 5.0
MOUNT_HOLE_SPACING = 30.0
CHAMFER_DIST = 2.0
body = s3d.box("Body", BLOCK_LEN, BLOCK_WID, BLOCK_HT)
pocket_frame = s3d.Frame((BLOCK_LEN / 2, 0, BLOCK_HT / 2), normal=(1, 0, 0), up=(0, 0, 1))
s3d.pocket(body, s3d.rect(POCKET_LEN, POCKET_WID), depth=POCKET_DEPTH, on=pocket_frame)
hole_frame = s3d.Frame((0, BLOCK_WID / 2, BLOCK_HT), normal=(0, 1, 0), up=(0, 0, 1))
s3d.hole(body, MOUNT_HOLE_DIA, on=s3d.grid(3, 1, MOUNT_HOLE_SPACING, on=hole_frame))
s3d.chamfer(body, CHAMFER_DIST, angle=30)