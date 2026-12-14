import sand3d as s3d

BASE_RADIUS = 47.39
BASE_HEIGHT = 17.55
BOSS_RADIUS = 17.11
BOSS_HEIGHT = 51.78

base = s3d.cylinder("base", 2 * BASE_RADIUS, BASE_HEIGHT)
boss = s3d.at(s3d.cylinder("boss", 2 * BOSS_RADIUS, BOSS_HEIGHT - BASE_HEIGHT), z=BASE_HEIGHT)
s3d.join(base, boss)