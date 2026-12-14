import sand3d as s3d

MAIN_RADIUS = 16.5
MAIN_DEPTH = 58.0
BOSS_RADIUS = 3.5
BOSS_HEIGHT = 1.0

body = s3d.cylinder("SteppedCylinder", MAIN_RADIUS * 2, MAIN_DEPTH)
boss = s3d.at(s3d.cylinder("Boss", BOSS_RADIUS * 2, BOSS_HEIGHT), z=MAIN_DEPTH)
s3d.join(body, boss)