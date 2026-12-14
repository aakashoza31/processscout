import sand3d as s3d

MAIN_RADIUS = 14.5
MAIN_HEIGHT = 19.0
BOSS_RADIUS = 6.8
BOSS_HEIGHT = 6.0
SQUARE_HALF_WIDTH = 5.25
SQUARE_DEPTH = 10.0
SMALL_HOLE_RADIUS = 1.8
BOOLEAN_OVERLAP = 0.001

body = s3d.cylinder("Body", 2 * MAIN_RADIUS, MAIN_HEIGHT)
boss = s3d.at(s3d.cylinder("Boss", 2 * BOSS_RADIUS, BOSS_HEIGHT), z=MAIN_HEIGHT)
s3d.join(body, boss)
square = s3d.at(s3d.box("SquarePocket", 2 * SQUARE_HALF_WIDTH, 2 * SQUARE_HALF_WIDTH, SQUARE_DEPTH + BOOLEAN_OVERLAP), z=-BOOLEAN_OVERLAP)
s3d.cut(body, square)