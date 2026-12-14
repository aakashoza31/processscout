import sand3d as s3d

OUTER_RADIUS = 10.0
INNER_RADIUS = 7.55
BASE_DEPTH = 5.0038
RECESS_DEPTH = 2.9972
BOSS_RADIUS = 2.43
BOSS_HOLE_RADIUS = 1.51
SATELLITE_HOLE_RADIUS = 1.78
HOLE_CENTER_X = 3.35
HOLE_CENTER_Y = 3.69

body = s3d.cylinder("Body", OUTER_RADIUS * 2, BASE_DEPTH)
s3d.pocket(body, s3d.circle(INNER_RADIUS * 2), depth=(BASE_DEPTH - RECESS_DEPTH) / 2, on=body.face("top"))
boss = s3d.cylinder("Boss", BOSS_RADIUS * 2, (BASE_DEPTH - RECESS_DEPTH) / 2)
s3d.at(boss, z=RECESS_DEPTH / 2)
s3d.join(body, boss)
s3d.hole(body, BOSS_HOLE_RADIUS * 2)
s3d.hole(body, SATELLITE_HOLE_RADIUS * 2, on=s3d.ring(4, (HOLE_CENTER_X ** 2 + HOLE_CENTER_Y ** 2) ** 0.5))