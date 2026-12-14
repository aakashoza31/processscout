import sand3d as s3d

BASE_RADIUS = 11.1125
BASE_THICKNESS = 1.27
BASE_EDGE_RADIUS = 0.508
COLLAR_RADIUS = 5.54
COLLAR_HEIGHT = 0.254
BOSS_OUTER_RADIUS = 4.0259
BOSS_INNER_RADIUS = 2.9
BOSS_HEIGHT = 3.048
BOSS_CHAMFER = 0.254

base = s3d.cylinder("plate", 2 * BASE_RADIUS, BASE_THICKNESS)
s3d.fillet(base, BASE_EDGE_RADIUS, edges="all")
collar = s3d.at(s3d.cylinder("collar", 2 * COLLAR_RADIUS, COLLAR_HEIGHT), z=BASE_THICKNESS)
s3d.join(base, collar)
boss = s3d.at(s3d.tube("boss", 2 * BOSS_OUTER_RADIUS, 2 * BOSS_INNER_RADIUS, BOSS_HEIGHT), z=BASE_THICKNESS)
s3d.join(base, boss)
s3d.chamfer(base, BOSS_CHAMFER, edges="top")