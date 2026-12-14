import sand3d as s3d

FLANGE_RADIUS = 6
FLANGE_HEIGHT = 1
BOSS_RADIUS = 4.5
BOSS_HEIGHT = 2

flange = s3d.cylinder("flange", 2 * FLANGE_RADIUS, FLANGE_HEIGHT)
boss = s3d.at(s3d.cylinder("boss", 2 * BOSS_RADIUS, BOSS_HEIGHT), z=FLANGE_HEIGHT)
s3d.join(flange, boss)
