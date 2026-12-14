import sand3d as s3d
import math

FLANGE_DIAMETER = 80.0
FLANGE_THICKNESS = 8.0
POCKET_DIAMETER = 30.0
POCKET_DEPTH = 4.0
HOLE_DIAMETER = 5.0
COUNTERSINK_DIAMETER = 9.0
COUNTERSINK_ANGLE = 82.0
HOLE_RADIUS_FROM_CENTER = 30.0
RIB_WIDTH = 6.0
RIB_HEIGHT = 4.0
CHAMFER_SIZE = 1.0

flange = s3d.at(s3d.cylinder("Flange", FLANGE_DIAMETER, FLANGE_THICKNESS), z=RIB_HEIGHT)
s3d.chamfer(flange, CHAMFER_SIZE, edges="top bottom")
rib = s3d.extrude("Rib", s3d.rect(RIB_WIDTH, RIB_HEIGHT), RIB_HEIGHT)
ribs = s3d.at(rib, on=s3d.ring(6, 0))
s3d.join(flange, ribs)
s3d.pocket(flange, s3d.circle(POCKET_DIAMETER), depth=POCKET_DEPTH, on=flange.face("top"))
s3d.hole(flange, HOLE_DIAMETER, on=s3d.Frame((HOLE_RADIUS_FROM_CENTER, 0, FLANGE_THICKNESS + RIB_HEIGHT)), csk=(COUNTERSINK_DIAMETER, COUNTERSINK_ANGLE))