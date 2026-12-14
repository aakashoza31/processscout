import sand3d as s3d

BODY_RADIUS = 4.0
BORE_RADIUS = 1.6
BOSS_RADIUS = 2.4
BODY_HEIGHT = 9.6
BOSS_HEIGHT = 11.2 - BODY_HEIGHT
RECESS_RADIUS = 3.26
RECESS_DEPTH = 1.6

body = s3d.cylinder("Part", BODY_RADIUS * 2, BODY_HEIGHT)
boss = s3d.at(s3d.cylinder("Boss", BOSS_RADIUS * 2, BOSS_HEIGHT), z=BODY_HEIGHT)
s3d.join(body, boss)
s3d.hole(body, BORE_RADIUS * 2)
s3d.pocket(body, s3d.circle(RECESS_RADIUS * 2), depth=RECESS_DEPTH, on=body.face("bottom"))