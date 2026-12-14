import sand3d as s3d

BODY_LENGTH = 10.0
BODY_WIDTH = 4.0
BODY_HEIGHT = 5.0
RECESS_LENGTH = 9.0
RECESS_WIDTH = 3.0
RECESS_DEPTH = 4.0
BOSS_SPACING_HALF = 3.0
BOSS_RADIUS = 1.5
BOSS_HEIGHT = 1.0
BOSS_COUNT = 2

body = s3d.box("Body", BODY_LENGTH, BODY_WIDTH, BODY_HEIGHT)
s3d.pocket(body, s3d.rect(RECESS_LENGTH, RECESS_WIDTH), depth=RECESS_DEPTH, on=body.face("top"))
bosses = s3d.at(s3d.cylinder("Boss", BOSS_RADIUS * 2, BOSS_HEIGHT), on=s3d.grid(BOSS_COUNT, 1, BOSS_SPACING_HALF * 2), z=BODY_HEIGHT)
s3d.join(body, bosses)