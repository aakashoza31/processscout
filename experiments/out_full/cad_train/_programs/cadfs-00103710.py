import sand3d as s3d

LENGTH = 90.0
WIDTH = 60.0
HEIGHT = 40.0
WALL = 1.0
FLOOR = 1.0
BOSS_OUTER_DIAMETER = 5.2
BOSS_INNER_DIAMETER = 3.2
BOSS_HEIGHT = 10.0
RECT_WIDTH = 9.15
RECT_HEIGHT = 13.22
CUT_DEPTH = 2.0
SMALL_Y_SPAN = 10.73
SMALL_X_SPAN = 2.97
WALL_CIRCLE_DIAMETER = 10.83

body = s3d.box("Enclosure", LENGTH, WIDTH, HEIGHT)
cavity = s3d.at(s3d.box("Cavity", LENGTH - 2 * WALL, WIDTH - 2 * WALL, HEIGHT - FLOOR), z=FLOOR)
s3d.cut(body, cavity)

def boss(x, y):
    return s3d.at(s3d.tube("Boss", BOSS_OUTER_DIAMETER, BOSS_INNER_DIAMETER, BOSS_HEIGHT), x=x, y=y, z=FLOOR)

# Measured floor-boss centres, expressed relative to the enclosure centre and rounded to 0.01 mm.
BOSS_CENTRES = [(-22.06, -20.37), (-25.44, 2.84), (28.66, 14.45), (25.99, -27.08)]
s3d.join(body, [boss(x, y) for x, y in BOSS_CENTRES])

rect_x = (-28.25 + -19.11) / 2 - 7.67
rect_z = (11.43 + 24.65) / 2
rect = s3d.at(s3d.box("Rectangular wall recess", RECT_WIDTH, CUT_DEPTH, RECT_HEIGHT), x=rect_x, y=WIDTH / 2 - CUT_DEPTH / 2, z=rect_z)
s3d.cut(body, rect)

small = s3d.at(s3d.box("Small wall recess", CUT_DEPTH, SMALL_Y_SPAN, SMALL_X_SPAN), x=-LENGTH / 2 + CUT_DEPTH / 2, y=-16.76 + 1.57, z=20.78)
s3d.cut(body, small)

circle = s3d.at(s3d.cylinder("Circular wall recess", WALL_CIRCLE_DIAMETER, CUT_DEPTH), x=LENGTH / 2 - CUT_DEPTH / 2, y=14.16 + 1.57, z=19.32, ry=90)
s3d.cut(body, circle)