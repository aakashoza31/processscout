import sand3d as s3d

BASE_RADIUS = 10.95
BASE_HEIGHT = 2.7
BASE_EDGE_RADIUS = 1.0
BASE_BOTTOM_RADIUS = 1.4
BOSS_RADIUS = 3.92
BOSS_HEIGHT = 4.2
BOSS_CHAMFER = 0.8
SHOULDER_RADIUS = 5.8
SHOULDER_HEIGHT = 0.8
BORE_RADIUS = 2.44
BORE_DEPTH = 2.9

base = s3d.cylinder("base", BASE_RADIUS * 2, BASE_HEIGHT)
s3d.fillet(base, BASE_EDGE_RADIUS, edges="all")
shoulder = s3d.at(s3d.cylinder("shoulder", SHOULDER_RADIUS * 2, SHOULDER_HEIGHT), z=BASE_HEIGHT)
s3d.fillet(shoulder, BASE_EDGE_RADIUS, edges="all")
s3d.join(base, shoulder)
boss = s3d.at(s3d.cylinder("boss", BOSS_RADIUS * 2, BOSS_HEIGHT), z=BASE_HEIGHT)
s3d.chamfer(boss, BOSS_CHAMFER, edges="all")
s3d.join(base, boss)
s3d.hole(base, BORE_RADIUS * 2, depth=BORE_DEPTH, on=s3d.Frame((0, 0, BASE_HEIGHT + BOSS_HEIGHT)))