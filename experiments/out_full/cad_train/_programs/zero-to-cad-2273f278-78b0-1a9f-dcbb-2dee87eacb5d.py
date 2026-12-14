import sand3d as s3d
import math

FLANGE_OD = 80.0
FLANGE_THICKNESS = 10.0
BOSS_OD = 30.0
BOSS_HEIGHT = 20.0
HOLE_D = 10.0
COUNTERBORE_D = 20.0
COUNTERBORE_DEPTH = 8.0
FILLET_R = 2.0
RIB_WIDTH = 8.0
RIB_HEIGHT = 12.0
RIB_DEPTH = 3.0
HOLE_RADIUS_OFFSET = 25.0

flange = s3d.cylinder("flange", FLANGE_OD, FLANGE_THICKNESS)
boss = s3d.at(s3d.cylinder("boss", BOSS_OD, BOSS_HEIGHT), z=FLANGE_THICKNESS)
flange = s3d.join(flange, boss)
s3d.fillet(flange, FILLET_R, edges="top")
s3d.hole(flange, HOLE_D, on=s3d.ring(3, HOLE_RADIUS_OFFSET, start=0, angle=240))
