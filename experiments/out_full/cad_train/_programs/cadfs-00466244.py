import sand3d as s3d
OUTER_RADIUS = 8.25
BOSS_RADIUS = 6.25
BORE_RADIUS = 3.1
BASE_DEPTH = 1.27
BOSS_DEPTH = 6.35
TOTAL_DEPTH = BASE_DEPTH + BOSS_DEPTH

base = s3d.tube("flange", 2 * OUTER_RADIUS, 2 * BORE_RADIUS, BASE_DEPTH)
boss = s3d.at(s3d.tube("boss", 2 * BOSS_RADIUS, 2 * BORE_RADIUS, BOSS_DEPTH), z=BASE_DEPTH)
s3d.join(base, boss)