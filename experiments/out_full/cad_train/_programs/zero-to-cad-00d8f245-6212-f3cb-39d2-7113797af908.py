import sand3d as s3d

BASE_WIDTH = 10
BASE_DEPTH = 10
BASE_HEIGHT = 2
BOSS_WIDTH = 4
BOSS_DEPTH = 4
BOSS_HEIGHT = 2

base = s3d.box("Stepped solid base", BASE_WIDTH, BASE_DEPTH, BASE_HEIGHT)
boss = s3d.at(s3d.box("Stepped solid boss", BOSS_WIDTH, BOSS_DEPTH, BOSS_HEIGHT), z=BASE_HEIGHT)
s3d.join(base, boss)