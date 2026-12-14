import sand3d as s3d
OUTER_DIA = 80.0
INNER_DIA = 30.0
FLANGE_THK = 10.0
BOSS_DIA = 30.0
BOSS_HEIGHT = 20.0
HOLE_DIA = 5.0
HOLE_DEPTH = 30.0
HOLE_PATTERN_RADIUS = 30.0
NUM_HOLES = 6
FILLET_RADIUS = 2.0
RIB_THK = 2.0
RIB_WIDTH = 8.0
RIB_HEIGHT = 40.0
OVERLAP = 0.5
flange = s3d.tube("Flange", OUTER_DIA, INNER_DIA, FLANGE_THK)
boss = s3d.at(s3d.cylinder("Boss", BOSS_DIA, BOSS_HEIGHT), z=FLANGE_THK - OVERLAP)
s3d.join(flange, boss)
rib_z = FLANGE_THK + BOSS_HEIGHT - OVERLAP
rib_a = s3d.at(s3d.extrude("Rib", s3d.rect(RIB_WIDTH, RIB_HEIGHT, r=FILLET_RADIUS), RIB_THK), z=rib_z)
rib_b = s3d.at(s3d.extrude("Cross rib", s3d.rect(RIB_HEIGHT, RIB_WIDTH, r=FILLET_RADIUS), RIB_THK), z=rib_z)
s3d.join(flange, rib_a, rib_b)
s3d.hole(flange, HOLE_DIA, depth=FLANGE_THK - 1.5, on=s3d.ring(NUM_HOLES, HOLE_PATTERN_RADIUS).move(z=FLANGE_THK))