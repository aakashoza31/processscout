import sand3d as s3d
OUTER_DIA = 80.0
INNER_DIA = 70.0
WALL_THK = 5.0
HOUSING_H = 30.0
FLANGE_H = 8.0
FLANGE_OD = 90.0
FLANGE_ID = INNER_DIA + 2*WALL_THK
BOSS_OD = 6.0
BOSS_ID = 5.0
BOSS_LEN = 12.0
BOSS_OFFSET = 20.0
CHAMFER_DIST = 2.0
RIB_THK = 2.0
RIB_H = 10.0
RIB_W = 8.0
RIB_SPACING_DEG = 20.0

housing = s3d.cylinder("Housing", OUTER_DIA, HOUSING_H)
cavity = s3d.at(s3d.cylinder("Cavity", OUTER_DIA-2*WALL_THK, HOUSING_H-2*WALL_THK), z=WALL_THK)
s3d.cut(housing, cavity)
flange = s3d.at(s3d.tube("Flange", FLANGE_OD, FLANGE_ID, FLANGE_H), z=HOUSING_H-FLANGE_H)
s3d.join(housing, flange)
boss_r = INNER_DIA/2-WALL_THK-BOSS_OFFSET
boss = s3d.at(s3d.cylinder("Boss", BOSS_OD, BOSS_LEN), x=boss_r)
bosses = s3d.at(boss, on=s3d.ring(4, boss_r))
s3d.join(housing, bosses)
s3d.hole(housing, BOSS_ID, depth=BOSS_LEN+1)
ribs = s3d.at(s3d.box("Rib", RIB_W, RIB_THK, RIB_H), z=0, on=s3d.ring(int(360/RIB_SPACING_DEG), OUTER_DIA/2-RIB_THK/2))
s3d.join(housing, ribs)
s3d.chamfer(housing, CHAMFER_DIST, edges="top", angle=30)