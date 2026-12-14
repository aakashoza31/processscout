import sand3d as s3d
import math

LENGTH = 80.0
WIDTH = 40.0
THICKNESS = 8.0
POCKET_LEN = 50.0
POCKET_WID = 20.0
POCKET_DEPTH = 5.0
FILLET_RAD = 1.5
CHAMFER_DIST = 0.8
HOLE_DIA = 4.0
HOLE_OFFSET = 6.0
RIB_H = 2.0
RIB_W = 4.0
RIB_SPACING = 15.0

base = s3d.box("result", LENGTH, WIDTH, THICKNESS)
s3d.chamfer(base, CHAMFER_DIST, angle=30)
s3d.pocket(base, s3d.rect(POCKET_LEN, POCKET_WID), depth=POCKET_DEPTH, on=base.face("top"))
s3d.hole(base, HOLE_DIA, on=s3d.grid(2, 2, LENGTH - 2 * HOLE_OFFSET, WIDTH - 2 * HOLE_OFFSET))
s3d.fillet(base, FILLET_RAD, edges="top")