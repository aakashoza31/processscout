import sand3d as s3d

BASE_RADIUS = 30.0
BASE_DEPTH = 10.0
HOLE_RADIUS = 2.5
HOLE_OFFSET = 25.5
HOLE_COUNT = 4
LOWER_BOSS_RADIUS = 9.0
LOWER_BOSS_HEIGHT = 1.5
UPPER_BOSS_RADIUS = 7.5
UPPER_BOSS_HEIGHT = 10.0
SEGMENTS = 128

part = s3d.cylinder("Part", BASE_RADIUS * 2, BASE_DEPTH)
lower_boss = s3d.at(s3d.cylinder("LowerBoss", LOWER_BOSS_RADIUS * 2, LOWER_BOSS_HEIGHT), z=BASE_DEPTH)
s3d.join(part, lower_boss)
upper_boss = s3d.at(s3d.cylinder("UpperBoss", UPPER_BOSS_RADIUS * 2, UPPER_BOSS_HEIGHT), z=BASE_DEPTH + LOWER_BOSS_HEIGHT)
s3d.join(part, upper_boss)
s3d.hole(part, HOLE_RADIUS * 2, depth=BASE_DEPTH, on=s3d.ring(HOLE_COUNT, HOLE_OFFSET, start=0))