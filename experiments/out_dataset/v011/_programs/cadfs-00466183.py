import sand3d as s3d

BODY_RADIUS = 19
BODY_DEPTH = 35.5
BOSS_RADIUS = 10
BOSS_DEPTH = 5
TIP_RADIUS = 3
TIP_DEPTH = 12
HOLE_RADIUS = 1.625
HOLE_DEPTH = 8
HOLE_CIRCLE_RADIUS = 15
HOLE_COUNT = 3

part = s3d.at(s3d.cylinder("Part", BODY_RADIUS * 2, BODY_DEPTH), z=0)
boss = s3d.at(s3d.cylinder("Boss", BOSS_RADIUS * 2, BOSS_DEPTH), z=BODY_DEPTH)
tip = s3d.at(s3d.cylinder("Tip", TIP_RADIUS * 2, TIP_DEPTH), z=BODY_DEPTH + BOSS_DEPTH)
s3d.join(part, boss, tip)
s3d.hole(part, HOLE_RADIUS * 2, depth=HOLE_DEPTH, on=s3d.ring(HOLE_COUNT, HOLE_CIRCLE_RADIUS).move(z=0))