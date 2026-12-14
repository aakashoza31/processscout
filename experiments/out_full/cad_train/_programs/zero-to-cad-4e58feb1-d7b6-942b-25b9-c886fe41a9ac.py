import sand3d as s3d

BOX_WIDTH = 10
BOX_DEPTH = 10
BOX_HEIGHT = 10
BOSS_RADIUS = 5
BOSS_HEIGHT = 2

base = s3d.box("Result", BOX_WIDTH, BOX_DEPTH, BOX_HEIGHT)
boss = s3d.at(s3d.cylinder("boss", BOSS_RADIUS * 2, BOSS_HEIGHT), z=BOX_HEIGHT)
s3d.join(base, boss)