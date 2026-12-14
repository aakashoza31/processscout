import sand3d as s3d

BASE_WIDTH = 50
BASE_DEPTH = 50
BASE_HEIGHT = 20
BOSS_RADIUS = 5
BOSS_HEIGHT = 10
CHAMFER = 0.5

base = s3d.box("Result", BASE_WIDTH, BASE_DEPTH, BASE_HEIGHT)
boss = s3d.cylinder("Boss", BOSS_RADIUS * 2, BOSS_HEIGHT)
s3d.chamfer(boss, CHAMFER, edges="top", angle=45)
boss = s3d.at(boss, on=base.face("top"))
s3d.join(base, boss)