import sand3d as s3d

BASE_RADIUS = 19.05
HOLE_RADIUS = 11.96
BASE_OFFSET = 25.4
BASE_THICKNESS = 5.08
BOSS_X = 11.04
BOSS_Y = -15.53
BOSS_RADIUS = 6.61
BOSS_HEIGHT = 25.4

base = s3d.at(s3d.cylinder("Base", BASE_RADIUS * 2, BASE_THICKNESS), z=BASE_OFFSET)
s3d.hole(base, HOLE_RADIUS * 2)
boss = s3d.at(s3d.cylinder("Boss", BOSS_RADIUS * 2, BOSS_HEIGHT), x=BOSS_X, y=BOSS_Y, z=BASE_OFFSET + BASE_THICKNESS)
s3d.join(base, boss)