import sand3d as s3d

BLOCK_LEN = 80
BLOCK_WID = 50
BLOCK_HT = 30
CAVITY_DIA = 20
RIB_THK = 5
RIB_HT = 8
OVERLAP = 0.5
MOUNT_HOLE_DIA = 6
MOUNT_HOLE_OFFSET = 15
CHAMFER_LEN = 1

base = s3d.box("base", BLOCK_LEN, BLOCK_WID, BLOCK_HT)
rim_profile = s3d.rect(BLOCK_LEN + 2 * RIB_THK, BLOCK_WID + 2 * RIB_THK, chamfer=CHAMFER_LEN)
rim = s3d.extrude("outer_rib", rim_profile, RIB_HT)
rim = s3d.at(rim, z=BLOCK_HT - RIB_HT + OVERLAP)
s3d.cut(rim, s3d.at(s3d.box("inner_rib_cutter", BLOCK_LEN, BLOCK_WID, RIB_HT + 1), z=BLOCK_HT - RIB_HT + OVERLAP - 0.5))
s3d.join(base, rim)
s3d.hole(base, CAVITY_DIA)
s3d.hole(base, MOUNT_HOLE_DIA, on=s3d.Frame((0, 0, MOUNT_HOLE_OFFSET), normal=(1, 0, 0)))