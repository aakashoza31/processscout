import sand3d as s3d

WIDTH = 50.0
HEIGHT = 50.0
DEPTH = 50.0
HALF = 2.0
SIDE_BOSS_DEPTH = 1.0
SIDE_BOSS_CENTER_Z = 26.31
SIDE_BOSS_RADIUS = 7.53
TOP_BOSS_DEPTH = 1.0
TOP_BOSS_CENTER_X_1 = -13.11
TOP_BOSS_CENTER_X_2 = 14.27
TOP_BOSS_RADIUS_1 = 6.42
TOP_BOSS_RADIUS_2 = 6.57

body = s3d.box("MainSolid", WIDTH, HEIGHT, DEPTH)
side_boss = s3d.extrude("SideBoss", s3d.circle(2 * SIDE_BOSS_RADIUS), SIDE_BOSS_DEPTH)
side_boss = s3d.at(side_boss, x=0, y=-HEIGHT / 2, z=SIDE_BOSS_CENTER_Z, rx=90)
top_boss_1 = s3d.extrude("TopBoss_0", s3d.circle(2 * TOP_BOSS_RADIUS_1), TOP_BOSS_DEPTH)
top_boss_1 = s3d.at(top_boss_1, x=TOP_BOSS_CENTER_X_1, y=0, z=DEPTH)
top_boss_2 = s3d.extrude("TopBoss_1", s3d.circle(2 * TOP_BOSS_RADIUS_2), TOP_BOSS_DEPTH)
top_boss_2 = s3d.at(top_boss_2, x=TOP_BOSS_CENTER_X_2, y=0, z=DEPTH)
s3d.join(body, side_boss, top_boss_1, top_boss_2)