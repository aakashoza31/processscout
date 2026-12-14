import sand3d as s3d

BASE_WIDTH = 38.1
BASE_DEPTH = 25.4
BOSS_RADIUS = 6.35
BOSS_HEIGHT = 25.4
HOLE_DIAMETER = 10.16

part = s3d.box("Part", BASE_WIDTH, BASE_WIDTH, BASE_DEPTH)
boss = s3d.at(s3d.cylinder("boss", BOSS_RADIUS * 2, BOSS_HEIGHT), z=BASE_DEPTH)
s3d.join(part, boss)
s3d.hole(part, HOLE_DIAMETER)
