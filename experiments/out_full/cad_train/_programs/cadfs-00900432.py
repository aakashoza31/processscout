import sand3d as s3d

BASE_HALF_X = 49.83
BASE_HALF_Y = 47.98
BOSS_RADIUS = 37.3
TOP_HALF_X = 18.46
TOP_HALF_Y = 18.05
BASE_THICKNESS = 12.7
BOSS_HEIGHT = 25.4
TOP_HEIGHT = 7.62

part = s3d.extrude("Part", s3d.rect(2 * BASE_HALF_X, 2 * BASE_HALF_Y), BASE_THICKNESS)
boss = s3d.at(s3d.cylinder("Boss", 2 * BOSS_RADIUS, BOSS_HEIGHT), z=BASE_THICKNESS)
s3d.join(part, boss)
top = s3d.at(s3d.extrude("Top", s3d.rect(2 * TOP_HALF_X, 2 * TOP_HALF_Y), TOP_HEIGHT), z=BASE_THICKNESS + BOSS_HEIGHT)