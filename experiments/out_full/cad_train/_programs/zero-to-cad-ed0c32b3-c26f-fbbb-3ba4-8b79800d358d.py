import sand3d as s3d

BASE_LEN = 80.0
BASE_WID = 60.0
BASE_THK = 5.0
FILLET_BASE = 1.0
FRAME_OUTER_LEN = BASE_LEN - 10.0
FRAME_OUTER_WID = BASE_WID - 10.0
FRAME_HEIGHT = 8.0
FRAME_INNER_LEN = FRAME_OUTER_LEN - 20.0
FRAME_INNER_WID = FRAME_OUTER_WID - 20.0
RIB_LEN = FRAME_OUTER_LEN
RIB_WID = 6.0
RIB_HGT = 4.0
CHAMFER_TOP = 0.5
HOLE_DIA = 4.0
HOLE_PATTERN_RADIUS = 18.0

base = s3d.extrude("base", s3d.rect(BASE_LEN, BASE_WID, r=FILLET_BASE), BASE_THK)
outer = s3d.at(s3d.box("frame outer", FRAME_OUTER_LEN, FRAME_OUTER_WID, FRAME_HEIGHT), z=BASE_THK)
s3d.join(base, outer)
opening = s3d.at(s3d.box("frame opening", FRAME_INNER_LEN, FRAME_INNER_WID, FRAME_HEIGHT), z=BASE_THK)
s3d.cut(base, opening)
rib = s3d.at(s3d.extrude("rib", s3d.rect(RIB_LEN, RIB_WID, chamfer=CHAMFER_TOP), RIB_HGT), z=BASE_THK + FRAME_HEIGHT)
s3d.join(base, rib)
s3d.hole(base, HOLE_DIA, on=s3d.ring(5, HOLE_PATTERN_RADIUS))