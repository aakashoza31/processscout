import sand3d as s3d

WIDTH = 5.0
DEPTH = 4.0
HEIGHT = 4.0
NOTCH_RADIUS = 1.0
NOTCH_CUT_DEPTH = 4.1
BOSS_RADIUS = 1.0
BOSS_LENGTH = 1.0
BOSS_X = -0.5
BOSS_Z = 2.0

body = s3d.at(s3d.box("Part", WIDTH, DEPTH, HEIGHT), y=1)
s3d.hole(body, 2 * NOTCH_RADIUS, on=(WIDTH / 2, -1), depth=NOTCH_CUT_DEPTH)
boss = s3d.at(s3d.cylinder("Boss", 2 * BOSS_RADIUS, BOSS_LENGTH), x=BOSS_X, y=-1, z=BOSS_Z, rx=90)
s3d.join(body, boss)