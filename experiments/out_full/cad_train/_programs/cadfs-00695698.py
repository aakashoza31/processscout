import sand3d as s3d

OUTER_WIDTH = 50.0
OUTER_DEPTH = 40.0
OUTER_HEIGHT = 20.0
WALL = 1.0
BOTTOM = 1.0
CORNER_PAD = 5.0
CORNER_HOLE_RADIUS = 1.5
BOSS_OUTER_RADIUS = 2.5
BOSS_INNER_RADIUS = 1.5
BOSS_HEIGHT = 5.0

body = s3d.box("Body", OUTER_WIDTH, OUTER_DEPTH, OUTER_HEIGHT)
cavity = s3d.at(s3d.box("Cavity", OUTER_WIDTH - 2 * WALL, OUTER_DEPTH - 2 * WALL, OUTER_HEIGHT), z=BOTTOM)
body = s3d.cut(body, cavity)
pads = s3d.at(s3d.box("Corner pads", CORNER_PAD, CORNER_PAD, OUTER_HEIGHT - BOTTOM), z=BOTTOM)
pads = s3d.at(pads, on=s3d.grid(2, 2, OUTER_WIDTH - 2 * WALL - CORNER_PAD, OUTER_DEPTH - 2 * WALL - CORNER_PAD))
body = s3d.join(body, pads)
s3d.hole(body, 2 * CORNER_HOLE_RADIUS, depth=OUTER_HEIGHT / 2, on=s3d.grid(2, 2, OUTER_WIDTH - 2 * (CORNER_PAD / 2 + WALL / 2), OUTER_DEPTH - 2 * (CORNER_PAD / 2 + WALL / 2)).move(x=0, y=0))
bosses = s3d.at(s3d.tube("Bosses", 2 * BOSS_OUTER_RADIUS, 2 * BOSS_INNER_RADIUS, BOSS_HEIGHT), z=BOTTOM)
bosses = s3d.at(bosses, on=[s3d.Frame((-4.0, -4.0, 0)), s3d.Frame((11.0, 6.0, 0))])
body = s3d.join(body, bosses)