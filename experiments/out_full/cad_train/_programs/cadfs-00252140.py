import sand3d as s3d

OUTER_RADIUS = 142.5
OUTER_DEPTH = 100.0
CAVITY_RADIUS = 100.0
CAVITY_DEPTH = 75.0
CAVITY_FLOOR = OUTER_DEPTH - CAVITY_DEPTH
BOSS_RADIUS = 50.0
BOSS_DEPTH = 50.0
BOSS_CENTER_Z = CAVITY_FLOOR + BOSS_DEPTH / 2.0

body = s3d.cylinder("Body", OUTER_RADIUS * 2, OUTER_DEPTH)
s3d.pocket(body, s3d.circle(CAVITY_RADIUS * 2), depth=CAVITY_DEPTH, on=body.face("top"))
boss = s3d.at(s3d.cylinder("Boss", BOSS_RADIUS * 2, BOSS_DEPTH), z=CAVITY_FLOOR)
s3d.join(body, boss)