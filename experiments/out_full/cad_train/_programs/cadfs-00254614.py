import sand3d as s3d

MAIN_RADIUS = 29.972
MAIN_DEPTH = 7.62
BOSS_X = -10.0
BOSS_Y = 15.71
BOSS_RADIUS = 3.66
BOSS_DEPTH = 12.7

main_body = s3d.cylinder("MainExtrusion", 2 * MAIN_RADIUS, MAIN_DEPTH)
boss = s3d.at(s3d.cylinder("AdditiveExtrusion", 2 * BOSS_RADIUS, BOSS_DEPTH), x=BOSS_X, y=BOSS_Y)
s3d.join(main_body, boss)