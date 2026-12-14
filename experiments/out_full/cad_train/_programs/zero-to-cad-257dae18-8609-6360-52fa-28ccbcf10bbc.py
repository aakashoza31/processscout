import sand3d as s3d

BASE_LEN = 80.0
BASE_WID = 60.0
BASE_THK = 6.0
FRAME_OFFSET = 8.0
FRAME_THK = 4.0
FRAME_HEIGHT = 12.0
RIB_WIDTH = 10.0
RIB_HEIGHT = 4.0
HOLE_DIA = 3.0
HOLE_DEPTH = 5.0
CHAMFER_SZ = 0.5

FRAME_LEN = BASE_LEN - 2 * FRAME_OFFSET
FRAME_WID = BASE_WID - 2 * FRAME_OFFSET
INNER_LEN = FRAME_LEN - 2 * FRAME_THK
INNER_WID = FRAME_WID - 2 * FRAME_THK
FRAME_TOP_Z = BASE_THK + FRAME_HEIGHT
RIB_TOP_Z = FRAME_TOP_Z + RIB_HEIGHT

base = s3d.extrude("Part", s3d.rect(BASE_LEN, BASE_WID, chamfer=CHAMFER_SZ), BASE_THK)
frame = s3d.at(s3d.box("Frame", FRAME_LEN, FRAME_WID, FRAME_HEIGHT), z=BASE_THK)
s3d.join(base, frame)
pocket = s3d.at(s3d.box("Pocket", INNER_LEN, INNER_WID, FRAME_HEIGHT - FRAME_THK + 1.0), z=FRAME_TOP_Z - FRAME_THK)
s3d.cut(base, pocket)
rib = s3d.at(s3d.box("Rib", FRAME_LEN, RIB_WIDTH, RIB_HEIGHT), z=FRAME_TOP_Z)
s3d.join(base, rib)
s3d.hole(base, HOLE_DIA, depth=HOLE_DEPTH, on=[(-30, -12), (-30, 0), (-30, 12), (0, -6), (0, 6), (30, -8), (30, 4), (30, 16)])