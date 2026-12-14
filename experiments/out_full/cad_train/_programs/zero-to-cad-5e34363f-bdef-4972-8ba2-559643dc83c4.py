import sand3d as s3d
import math

OUTER_DIA = 100.0
FLANGE_THICKNESS = 12.0
RECESSED_DIA = 60.0
RECESSED_DEPTH = 5.0
HOLE_DIA = 6.0
COUNTERSINK_DIA = 12.0
COUNTERSINK_ANGLE = 82.0
HOLE_PATTERN_RADIUS = 25.0
HOLE_COUNT = 8
CHAMFER_SIZE = 1.0
RIB_THICKNESS = 2.0
RIB_WIDTH = 8.0
RIB_OFFSET = 12.0

flange = s3d.cylinder("Flange", OUTER_DIA, FLANGE_THICKNESS)
s3d.pocket(flange, s3d.circle(RECESSED_DIA), depth=RECESSED_DEPTH, on=flange.face("top"))
s3d.chamfer(flange, CHAMFER_SIZE, edges="top", angle=30.0)

rib = s3d.extrude("Underside rib", s3d.rect(RIB_WIDTH, RIB_THICKNESS), RIB_THICKNESS)
ribs = s3d.at(rib, on=s3d.ring(4, RIB_OFFSET))
s3d.join(flange, ribs)

s3d.hole(flange, HOLE_DIA, on=s3d.ring(HOLE_COUNT, HOLE_PATTERN_RADIUS), csk=(COUNTERSINK_DIA, COUNTERSINK_ANGLE))