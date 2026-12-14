import sand3d as s3d

OUTER_HALF_WIDTH = 12.7
OUTER_HALF_DEPTH = 12.7
BODY_HEIGHT = 12.7
CAVITY_HALF_WIDTH = 11.56
CAVITY_HALF_DEPTH = 11.44
CAVITY_DEPTH = 10.16
SQUARE_OPENING_HALF_WIDTH = 6.35
BOSS_RADIUS = 2.54
BOSS_LENGTH = 5.08
BORE_RADIUS = 1.524
BOSS_HEIGHT = 6.35

body = s3d.box("Enclosure", 2 * OUTER_HALF_WIDTH, 2 * OUTER_HALF_DEPTH, BODY_HEIGHT)
cavity = s3d.at(s3d.box("Cavity tool", 2 * CAVITY_HALF_WIDTH, 2 * CAVITY_HALF_DEPTH, CAVITY_DEPTH), z=BODY_HEIGHT - CAVITY_DEPTH)
s3d.cut(body, cavity)
opening = s3d.at(s3d.box("Floor opening tool", 2 * SQUARE_OPENING_HALF_WIDTH, 2 * SQUARE_OPENING_HALF_WIDTH, 2 * BODY_HEIGHT), z=-BODY_HEIGHT / 2)
s3d.cut(body, opening)

boss = s3d.cylinder("Side boss", 2 * BOSS_RADIUS, BOSS_LENGTH)
bosses = s3d.at(boss, on=[s3d.Frame((OUTER_HALF_WIDTH, 0, BOSS_HEIGHT), (1, 0, 0)), s3d.Frame((-OUTER_HALF_WIDTH, 0, BOSS_HEIGHT), (-1, 0, 0)), s3d.Frame((0, OUTER_HALF_DEPTH, BOSS_HEIGHT), (0, 1, 0)), s3d.Frame((0, -OUTER_HALF_DEPTH, BOSS_HEIGHT), (0, -1, 0))])
s3d.join(body, bosses)

bore_length = 2 * (OUTER_HALF_WIDTH + BOSS_LENGTH) + 2
x_bore = s3d.at(s3d.cylinder("X bore tool", 2 * BORE_RADIUS, bore_length), z=BOSS_HEIGHT, ry=90)
y_bore = s3d.at(s3d.cylinder("Y bore tool", 2 * BORE_RADIUS, bore_length), z=BOSS_HEIGHT, rx=90)
s3d.cut(body, x_bore, y_bore)