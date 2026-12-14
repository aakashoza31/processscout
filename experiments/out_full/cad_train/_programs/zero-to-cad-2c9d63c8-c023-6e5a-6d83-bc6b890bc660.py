import sand3d as s3d

OUTER_LEN = 80.0
OUTER_WID = 50.0
OUTER_HGT = 20.0
WALL_THK = 2.0
INTERNAL_FILLET_RAD = 1.5
SNAP_LATCH_WIDTH = 6.0
SNAP_LATCH_HEIGHT = 12.0
SNAP_LATCH_THICK = 1.5
SNAP_LATCH_OFFSET = 8.0
CHAMFER_DIST = 0.5

housing = s3d.extrude("Housing", s3d.rect(OUTER_LEN, OUTER_WID, r=INTERNAL_FILLET_RAD), OUTER_HGT)
housing = s3d.at(housing, x=-SNAP_LATCH_THICK / 4)
cavity = s3d.extrude("Cavity", s3d.rect(OUTER_LEN - 2 * WALL_THK, OUTER_WID - 2 * WALL_THK, r=INTERNAL_FILLET_RAD), OUTER_HGT)
cavity = s3d.at(cavity, x=-SNAP_LATCH_THICK / 4)
s3d.cut(housing, cavity)
latch = s3d.box("Latch", SNAP_LATCH_THICK, SNAP_LATCH_WIDTH, SNAP_LATCH_HEIGHT)
latch = s3d.at(latch, x=OUTER_LEN / 2 + SNAP_LATCH_THICK / 2 - SNAP_LATCH_THICK / 4, y=-SNAP_LATCH_OFFSET, z=(OUTER_HGT - SNAP_LATCH_HEIGHT) / 2)
s3d.chamfer(latch, CHAMFER_DIST)
s3d.join(housing, latch)