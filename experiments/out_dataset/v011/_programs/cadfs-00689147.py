import sand3d as s3d

HALF_WIDTH = 21.082
BODY_WIDTH = 2 * HALF_WIDTH
BODY_DEPTH = 47.244
CORNER_RADIUS = 7.62
BOSS_RADIUS = 12.7
BOSS_HEIGHT = 3.175
SHAFT_RADIUS = 2.5
SHAFT_HEIGHT = 38.1
HOLE_OFFSET = 15.494
HOLE_RADIUS = 1.4986

body = s3d.extrude("Part", s3d.rect(BODY_WIDTH, BODY_WIDTH), BODY_DEPTH)
s3d.soften(body, CORNER_RADIUS, angle=30)
s3d.hole(body, 2 * HOLE_RADIUS, on=s3d.grid(2, 2, 2 * HOLE_OFFSET, 2 * HOLE_OFFSET))
boss = s3d.at(s3d.cylinder("Circular boss", 2 * BOSS_RADIUS, BOSS_HEIGHT), z=BODY_DEPTH)
shaft = s3d.at(s3d.cylinder("Central shaft", 2 * SHAFT_RADIUS, SHAFT_HEIGHT), z=BODY_DEPTH + BOSS_HEIGHT)
s3d.join(boss, shaft)