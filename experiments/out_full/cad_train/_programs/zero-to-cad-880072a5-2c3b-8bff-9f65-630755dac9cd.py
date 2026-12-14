import sand3d as s3d

BASE_DIAMETER = 10
BASE_HEIGHT = 5
BOSS_DIAMETER = 6
BOSS_HEIGHT = 4

base = s3d.extrude("hexagonal base", s3d.polygon(6, BASE_DIAMETER), BASE_HEIGHT)
boss = s3d.at(s3d.cylinder("cylindrical boss", BOSS_DIAMETER, BOSS_HEIGHT), z=BASE_HEIGHT)
s3d.join(base, boss)