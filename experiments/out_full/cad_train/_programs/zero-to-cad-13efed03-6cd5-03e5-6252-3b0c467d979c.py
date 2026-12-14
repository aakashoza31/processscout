import sand3d as s3d
import math

OUTER_DIA = 60.0
INNER_DIA = 30.0
COLLAR_LENGTH = 20.0
GROOVE_DEPTH = 3.0
GROOVE_WIDTH = 5.0
SET_SCREW_DIA = 4.0
SET_SCREW_MARGIN = 2.0
FILLET_RADIUS = 2.0
CHAMFER_DIST = 0.8
RIB_WIDTH = 4.0
RIB_LEN = COLLAR_LENGTH / 2.0
RIB_THICK = 2.0
OVERLAP = 0.5

base = s3d.cylinder("Collar", OUTER_DIA, COLLAR_LENGTH)
s3d.hole(base, INNER_DIA)
s3d.fillet(base, FILLET_RADIUS, edges="all")
groove = s3d.cylinder("Groove cutter", OUTER_DIA - 2 * GROOVE_DEPTH, GROOVE_WIDTH)
groove = s3d.at(groove, z=(COLLAR_LENGTH - GROOVE_WIDTH) / 2)
s3d.cut(base, groove)
s3d.hole(base, SET_SCREW_DIA, depth=OUTER_DIA + 10, on=s3d.ring(2, OUTER_DIA / 2 - SET_SCREW_MARGIN - SET_SCREW_DIA / 2).turn(ry=90))
rib = s3d.box("Rib", RIB_THICK, RIB_LEN, RIB_WIDTH)
rib = s3d.at(rib, x=OUTER_DIA / 2 + RIB_THICK / 2 - OVERLAP, y=0, z=(COLLAR_LENGTH - RIB_LEN) / 2)
s3d.join(base, rib)
s3d.chamfer(base, CHAMFER_DIST, angle=30)