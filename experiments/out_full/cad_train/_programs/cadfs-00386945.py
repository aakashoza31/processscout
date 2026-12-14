import sand3d as s3d

OUTER_RADIUS = 23.5
BASE_DEPTH = 50
BOSS_RADIUS = 13.5
BOSS_DEPTH = 1.9
SEGMENTS = 96

base = s3d.cylinder("SteppedCylinder", OUTER_RADIUS * 2, BASE_DEPTH)
boss = s3d.at(s3d.cylinder("boss", BOSS_RADIUS * 2, BOSS_DEPTH), z=BASE_DEPTH)
s3d.join(base, boss)