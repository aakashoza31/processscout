import sand3d as s3d

FLANGE_OUTER_DIA = 80.0
FLANGE_THICKNESS = 10.0
CAVITY_DIA = 40.0
CAVITY_DEPTH = 6.0
CHAMFER_DIST = 1.0
HOLE_DIA = 6.0
HOLE_SPACING = 30.0
BOSS_DIA = 12.0
BOSS_HEIGHT = 5.0
RIB_COUNT = 8
RIB_LENGTH = 12.0
RIB_WIDTH = 4.0
RIB_THICKNESS = 2.0
OUTER_CHAMFER = 0.5

flange = s3d.extrude("Flange", s3d.circle(FLANGE_OUTER_DIA), FLANGE_THICKNESS)
s3d.pocket(flange, s3d.circle(CAVITY_DIA), depth=CAVITY_DEPTH, on=flange.face("top"))
s3d.hole(flange, HOLE_DIA, on=s3d.grid(2, 1, HOLE_SPACING).move(y=0))
boss = s3d.at(s3d.cylinder("Boss", BOSS_DIA, BOSS_HEIGHT), x=-FLANGE_OUTER_DIA / 4, z=FLANGE_THICKNESS)
s3d.join(flange, boss)
ribs = s3d.at(s3d.extrude("Radial rib", s3d.rect(RIB_WIDTH, RIB_LENGTH), RIB_THICKNESS), on=s3d.ring(RIB_COUNT, CAVITY_DIA / 2 + RIB_LENGTH / 2), z=FLANGE_THICKNESS / 2 - RIB_THICKNESS / 2)
s3d.join(flange, ribs)
s3d.chamfer(flange, OUTER_CHAMFER, angle=30)
