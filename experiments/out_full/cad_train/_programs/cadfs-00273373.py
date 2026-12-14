import sand3d as s3d

BASE_RADIUS = 10.95
BASE_HEIGHT = 2.4
BASE_EDGE_RADIUS = 1.0
COLLAR_RADIUS = 5.2
COLLAR_HEIGHT = 1.0
BOSS_RADIUS = 4.0
BOSS_HEIGHT = 4.2
BOSS_CHAMFER = 0.4
BORE_RADIUS = 2.4
BORE_DEPTH = 2.5

base = s3d.cylinder("base", 2 * BASE_RADIUS, BASE_HEIGHT)
s3d.fillet(base, BASE_EDGE_RADIUS, edges="all")
collar = s3d.at(s3d.cylinder("collar", 2 * COLLAR_RADIUS, COLLAR_HEIGHT), z=BASE_HEIGHT)
s3d.chamfer(collar, BOSS_CHAMFER, edges="all")
s3d.join(base, collar)
boss = s3d.at(s3d.cylinder("boss", 2 * BOSS_RADIUS, BOSS_HEIGHT), z=BASE_HEIGHT)
s3d.chamfer(boss, BOSS_CHAMFER, edges="all")
s3d.join(base, boss)
s3d.hole(base, 2 * BORE_RADIUS, depth=BORE_DEPTH, on=(0, 0, BASE_HEIGHT + BOSS_HEIGHT))