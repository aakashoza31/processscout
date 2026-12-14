import sand3d as s3d

SHAFT_RADIUS = 10
SHAFT_HEIGHT = 30
BOSS_WIDTH = 24
BOSS_DEPTH = 24
BOSS_HEIGHT = 12
CIRCLE_SEGMENTS = 128

shaft = s3d.at(s3d.cylinder("shaft", 2 * SHAFT_RADIUS, SHAFT_HEIGHT), z=0)
boss = s3d.box("boss", BOSS_WIDTH, BOSS_DEPTH, BOSS_HEIGHT)
s3d.join(shaft, boss)
