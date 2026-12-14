import sand3d as s3d
BOSS_RADIUS = 12.0
BOSS_HEIGHT = 20.0
SHOULDER_HEIGHT = BOSS_HEIGHT * 0.6
UPPER_RADIUS = BOSS_RADIUS / 2
EXTRUDE_RADIUS = 4.0
EXTRUDE_LENGTH = 3.0
lower = s3d.cylinder("lower_boss", 2 * BOSS_RADIUS, SHOULDER_HEIGHT)
upper = s3d.at(s3d.cylinder("upper_boss", 2 * UPPER_RADIUS, BOSS_HEIGHT - SHOULDER_HEIGHT), z=SHOULDER_HEIGHT)
s3d.join(lower, upper)
transverse = s3d.at(s3d.cylinder("extrude_cyl", 2 * EXTRUDE_RADIUS, EXTRUDE_LENGTH), x=EXTRUDE_LENGTH / 2, y=0, z=BOSS_HEIGHT, ry=90)
s3d.join(lower, transverse)