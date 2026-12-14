import sand3d as s3d

HALF_SIDE = 12.7
BASE_SIDE = 2 * HALF_SIDE
BASE_HEIGHT = 12.7
BOSS_HEIGHT = 12.7
OUTER_RADIUS = 9.525
INNER_RADIUS = 6.35
SEGMENTS = 96

base = s3d.box("Base", BASE_SIDE, BASE_SIDE, BASE_HEIGHT)
boss = s3d.at(s3d.cylinder("Boss", 2 * OUTER_RADIUS, BOSS_HEIGHT), z=BASE_HEIGHT)
s3d.join(base, boss)
s3d.hole(base, 2 * INNER_RADIUS, depth=BOSS_HEIGHT, on=base.face("top").move(z=0))