import sand3d as s3d

BLOCK_WIDTH = 50.8
BLOCK_HEIGHT = 50.8
BLOCK_DEPTH = 101.6
BOSS_DIAMETER = 25.4
BOSS_DEPTH = 0.254
BOSS_X = 1.28
BOSS_Y = 1.16

body = s3d.box("Body", BLOCK_WIDTH, BLOCK_HEIGHT, BLOCK_DEPTH)
boss = s3d.at(s3d.cylinder("CircularExtrusion", BOSS_DIAMETER, BOSS_DEPTH), x=BOSS_X, y=BOSS_Y, z=-BOSS_DEPTH)
s3d.join(body, boss)