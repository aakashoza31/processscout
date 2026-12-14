import sand3d as s3d

BASE_WIDTH = 12
BASE_DEPTH = 12
BASE_HEIGHT = 6
BOSS_RADIUS = 4
BOSS_HEIGHT = 4

base = s3d.box("Solid", BASE_WIDTH, BASE_DEPTH, BASE_HEIGHT)
boss = s3d.at(s3d.cylinder("boss", 2 * BOSS_RADIUS, BOSS_HEIGHT), z=BASE_HEIGHT)
s3d.join(base, boss)