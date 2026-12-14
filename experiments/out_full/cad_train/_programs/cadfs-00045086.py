import sand3d as s3d

OUTER_RADIUS = 69
INNER_RADIUS = 60
FLANGE_THICKNESS = 0.762
BOSS_DEPTH = 12.7
SEGMENTS = 256
OVERLAP = 0.001

flange = s3d.at(s3d.cylinder("flange", 2 * OUTER_RADIUS, FLANGE_THICKNESS), z=BOSS_DEPTH)
boss = s3d.cylinder("boss", 2 * INNER_RADIUS, BOSS_DEPTH)
s3d.join(flange, boss)