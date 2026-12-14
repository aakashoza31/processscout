import sand3d as s3d

BODY_WIDTH = 15.8
BODY_HEIGHT = 14.0
BODY_DEPTH = 13.4
BOSS_RADIUS = 6.4
BOSS_HEIGHT = 4.0
GROOVE_OUTER_RADIUS = 5.92
GROOVE_INNER_RADIUS = 5.41
GROOVE_DEPTH = 7.0
HOLE_RADIUS = 0.7
HOLE_DEPTH = 10.0

# Measured hole centres relative to the centred body footprint, rounded to 0.01 mm.
HOLE_CENTERS = [(-1.94, 2.77), (1.98, 2.68), (-1.64, 0.10), (1.54, 0.06)]

body = s3d.box("body", BODY_WIDTH, BODY_HEIGHT, BODY_DEPTH)
boss = s3d.at(s3d.cylinder("boss", 2 * BOSS_RADIUS, BOSS_HEIGHT), z=BODY_DEPTH)
s3d.join(body, boss)
groove_outer = s3d.at(s3d.cylinder("groove outer", 2 * GROOVE_OUTER_RADIUS, GROOVE_DEPTH), z=BODY_DEPTH + BOSS_HEIGHT - GROOVE_DEPTH)
groove_inner = s3d.at(s3d.cylinder("groove inner", 2 * GROOVE_INNER_RADIUS, GROOVE_DEPTH + 2), z=BODY_DEPTH + BOSS_HEIGHT - GROOVE_DEPTH - 1)
s3d.cut(groove_outer, groove_inner)
s3d.cut(body, groove_outer)
s3d.hole(body, 2 * HOLE_RADIUS, depth=HOLE_DEPTH, on=HOLE_CENTERS)