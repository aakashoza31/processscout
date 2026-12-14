import sand3d as s3d

DISK_RADIUS = 10
BASE_THICKNESS = 1
BAR_HALF_LENGTH = 13
BAR_HALF_WIDTH = 2.5
BOSS_OUTER_RADIUS = 3.85
BORE_RADIUS = 2.85
BOSS_HEIGHT = 6

base = s3d.cylinder("Part", 2 * DISK_RADIUS, BASE_THICKNESS)
bar = s3d.at(s3d.box("Crossbar", 2 * BAR_HALF_LENGTH, 2 * BAR_HALF_WIDTH, BASE_THICKNESS), z=0)
s3d.join(base, bar)
boss = s3d.at(s3d.cylinder("Boss", 2 * BOSS_OUTER_RADIUS, BOSS_HEIGHT), z=BASE_THICKNESS)
s3d.join(base, boss)
s3d.hole(base, 2 * BORE_RADIUS)