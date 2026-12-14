import sand3d as s3d

BOSS_WIDTH = 20.0
BOSS_THICKNESS = 4.0
BOSS_HEIGHT = 30.0
CHAMFER_DIST = 1.0

boss = s3d.box("MountingBoss", BOSS_WIDTH, BOSS_THICKNESS, BOSS_HEIGHT)
s3d.chamfer(boss, CHAMFER_DIST, edges="all", angle=30)
s3d.at(boss, y=-12.0)