import sand3d as s3d
import math

FLANGE_DIAMETER = 80.0
FLANGE_THICKNESS = 8.0
POCKET_DIAMETER = 40.0
POCKET_DEPTH = 4.0
HOLE_DIAMETER = 10.0
HOLE_RADIUS = 30.0
FILLET_RADIUS = 2.0
BOSS_DIAMETER = 20.0
BOSS_HEIGHT = 6.0
RIB_WIDTH = 10.0
RIB_LENGTH = 30.0
RIB_HEIGHT = 3.0

flange = s3d.cylinder("Flange", FLANGE_DIAMETER, FLANGE_THICKNESS)
s3d.pocket(flange, s3d.circle(POCKET_DIAMETER), depth=POCKET_DEPTH, on=flange.face("top"))
s3d.hole(flange, HOLE_DIAMETER, on=s3d.ring(5, HOLE_RADIUS))
boss = s3d.cylinder("Boss", BOSS_DIAMETER, BOSS_HEIGHT)
s3d.fillet(boss, FILLET_RADIUS, edges="top")
boss = s3d.at(boss, z=FLANGE_THICKNESS)
rib = s3d.at(s3d.box("Rib", RIB_WIDTH, RIB_LENGTH, RIB_HEIGHT), z=FLANGE_THICKNESS)
s3d.join(flange, boss, rib)