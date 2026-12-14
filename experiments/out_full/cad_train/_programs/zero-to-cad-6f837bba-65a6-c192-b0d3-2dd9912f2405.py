import sand3d as s3d

BASE_WIDTH = 20
BASE_DEPTH = 20
BASE_HEIGHT = 10
BOSS_WIDTH = 10
BOSS_DEPTH = 10
BOSS_HEIGHT = 5

base = s3d.box("stepped_block", BASE_WIDTH, BASE_DEPTH, BASE_HEIGHT)
boss = s3d.at(s3d.box("boss", BOSS_WIDTH, BOSS_DEPTH, BOSS_HEIGHT), z=BASE_HEIGHT)
s3d.join(base, boss)