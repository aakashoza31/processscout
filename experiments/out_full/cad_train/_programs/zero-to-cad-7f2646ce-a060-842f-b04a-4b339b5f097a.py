import sand3d as s3d

BASE_WIDTH = 10
BASE_DEPTH = 10
BASE_THICKNESS = 1
BOSS_RADIUS = 2
BOSS_HEIGHT = 5

base = s3d.box("Base", BASE_WIDTH, BASE_DEPTH, BASE_THICKNESS)
boss = s3d.at(s3d.cylinder("Boss", 2 * BOSS_RADIUS, BOSS_HEIGHT), z=BASE_THICKNESS / 2)
s3d.join(base, boss)