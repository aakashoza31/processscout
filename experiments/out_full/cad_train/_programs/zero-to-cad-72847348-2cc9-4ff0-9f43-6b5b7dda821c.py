import sand3d as s3d

BASE_LEN = 80.0
BASE_WID = 60.0
BASE_THK = 5.0
FRAME_OUTER_LEN = 70.0
FRAME_OUTER_WID = 50.0
FRAME_HGT = 8.0
FRAME_WALL_THK = 4.0
RIB_BAND_WIDTH = 10.0
RIB_HEIGHT = 2.0
HOLE_RADIUS = 2.0
HOLE_DEPTH = 4.0
CHAMFER_EDGE = 1.0

base = s3d.extrude("base", s3d.rect(BASE_LEN, BASE_WID), BASE_THK)
s3d.chamfer(base, CHAMFER_EDGE, edges="side", angle=45)
frame_outer = s3d.extrude("frame", s3d.rect(FRAME_OUTER_LEN, FRAME_OUTER_WID), FRAME_HGT)
s3d.at(frame_outer, z=BASE_THK)
s3d.join(base, frame_outer)
cavity = s3d.extrude("cavity", s3d.rect(FRAME_OUTER_LEN - 2 * FRAME_WALL_THK, FRAME_OUTER_WID - 2 * FRAME_WALL_THK), FRAME_HGT + 1)
s3d.at(cavity, z=BASE_THK)
s3d.cut(base, cavity)
rib = s3d.extrude("rib", s3d.rect(FRAME_OUTER_LEN, RIB_BAND_WIDTH), RIB_HEIGHT)
s3d.at(rib, z=BASE_THK + FRAME_HGT)
s3d.join(base, rib)
s3d.hole(base, 2 * HOLE_RADIUS, depth=HOLE_DEPTH, on=[(-15, 0), (0, 0), (15, 0)])