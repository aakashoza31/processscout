import sand3d as s3d

BODY_WIDTH = 90
BODY_HEIGHT = 80
BODY_DEPTH = 50
BOSS_RADIUS = 2.5
BOSS_DEPTH = 8
BOSS_X = -2.39
BOSS_Y = 19.65

body = s3d.box("Body", BODY_WIDTH, BODY_HEIGHT, BODY_DEPTH)
boss = s3d.at(s3d.cylinder("Boss", 2 * BOSS_RADIUS, BOSS_DEPTH), x=BOSS_X, y=BOSS_Y, z=BODY_DEPTH)
s3d.join(body, boss)