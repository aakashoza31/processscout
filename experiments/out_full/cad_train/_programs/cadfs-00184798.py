import sand3d as s3d
SQUARE_SIDE = 200
BASE_DEPTH = 50
BOSS_RADIUS = 25
BOSS_DEPTH = 20
base = s3d.box("Base", SQUARE_SIDE, SQUARE_SIDE, BASE_DEPTH)
boss = s3d.at(s3d.cylinder("Boss", 2 * BOSS_RADIUS, BOSS_DEPTH), z=BASE_DEPTH)
s3d.join(base, boss)