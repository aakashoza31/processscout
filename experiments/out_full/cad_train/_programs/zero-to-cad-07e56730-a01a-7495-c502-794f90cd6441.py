import sand3d as s3d

FLANGE_OUTER_DIA = 100.0
FLANGE_THICKNESS = 8.0
BOSS_DIA = 30.0
BOSS_HEIGHT = 12.0
RIB_HEIGHT = 6.0
RIB_WIDTH = 12.0
HOLE_DIA = 6.0
HOLE_PITCH_RADIUS = 40.0
CHAMFER_DIST = 0.8

base = s3d.cylinder("Flange", FLANGE_OUTER_DIA, FLANGE_THICKNESS)
boss = s3d.at(s3d.cylinder("Boss", BOSS_DIA, BOSS_HEIGHT), z=0)
rib = s3d.at(s3d.extrude("Rib", s3d.rect(FLANGE_OUTER_DIA, RIB_WIDTH), RIB_HEIGHT, taper=CHAMFER_DIST / RIB_HEIGHT * 45), z=FLANGE_THICKNESS)
s3d.join(base, boss, rib)
s3d.hole(base, HOLE_DIA, on=s3d.ring(8, HOLE_PITCH_RADIUS))