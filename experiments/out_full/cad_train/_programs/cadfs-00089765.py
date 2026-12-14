import sand3d as s3d

BASE_RADIUS = 76.2
BASE_DEPTH = 19.05
BOSS_RADIUS = 12.7
BOSS_DEPTH = 6.35
RING_RADIUS = 38.1
RING_DEPTH = 4.7625
SEGMENT_COUNT = 128

base = s3d.cylinder("Part", 2 * BASE_RADIUS, BASE_DEPTH)
boss = s3d.at(s3d.cylinder("Boss", 2 * BOSS_RADIUS, BOSS_DEPTH), z=BASE_DEPTH)
ring = s3d.at(s3d.tube("Ring", 2 * RING_RADIUS, 2 * BOSS_RADIUS, RING_DEPTH), z=BASE_DEPTH + BOSS_DEPTH)
s3d.join(base, boss, ring)