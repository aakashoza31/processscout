import sand3d as s3d
BOX_WIDTH = 1
BOX_DEPTH = 1
BOX_HEIGHT = 0.5
BOSS_RADIUS = 0.4
BOSS_HEIGHT = 0.5

part = s3d.box("Part", BOX_WIDTH, BOX_DEPTH, BOX_HEIGHT)
boss = s3d.at(s3d.cylinder("boss", 2 * BOSS_RADIUS, BOSS_HEIGHT), z=BOX_HEIGHT)
s3d.join(part, boss)
