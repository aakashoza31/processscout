import sand3d as s3d

OUTER_RADIUS = 7.75
BOSS_RADIUS = 5.35
BASE_LENGTH = 100
BOSS_LENGTH = 10

base = s3d.cylinder("SteppedCylinder", OUTER_RADIUS * 2, BASE_LENGTH)
boss = s3d.at(s3d.cylinder("boss", BOSS_RADIUS * 2, BOSS_LENGTH), z=BASE_LENGTH)
s3d.join(base, boss)