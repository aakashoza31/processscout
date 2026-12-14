import sand3d as s3d

BASE_RADIUS = 61.81
BASE_DEPTH = 25.4
BOSS_RADIUS = 14.49
BOSS_DEPTH = 12.7
BOSS_X = 25.65
BOSS_Y = 24.56
BASE_CENTER_X = -0.109
BASE_CENTER_Y = -0.109

part = s3d.cylinder("Part", 2 * BASE_RADIUS, BASE_DEPTH)
boss_left = s3d.at(s3d.cylinder("boss left", 2 * BOSS_RADIUS, BOSS_DEPTH), x=-BOSS_X - BASE_CENTER_X, y=BOSS_Y - BASE_CENTER_Y, z=BASE_DEPTH)
boss_right = s3d.at(s3d.cylinder("boss right", 2 * BOSS_RADIUS, BOSS_DEPTH), x=BOSS_X - BASE_CENTER_X, y=BOSS_Y - BASE_CENTER_Y, z=BASE_DEPTH)
s3d.join(part, boss_left, boss_right)