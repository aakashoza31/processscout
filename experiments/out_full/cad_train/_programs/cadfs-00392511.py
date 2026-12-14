import sand3d as s3d

LENGTH = 200.0
WIDTH = 70.0
HEIGHT = 30.0
WALL = 1.0
FLOOR_THICKNESS = 1.0
POST_RADIUS = 2.11
POST_HOLE_RADIUS = 1.61
POST_HEIGHT = 7.0
LEDGE_LENGTH = 70.0
LEDGE_HEIGHT = 6.0

tray = s3d.box("Tray", LENGTH, WIDTH, HEIGHT)
cavity = s3d.box("Cavity", LENGTH - 2 * WALL, WIDTH - 2 * WALL, HEIGHT - FLOOR_THICKNESS + WALL)
s3d.at(cavity, z=FLOOR_THICKNESS)
s3d.cut(tray, cavity)

# Irregular post centre coordinates in millimetres, translated into the centred tray coordinate system and rounded to 0.01.
POST_CENTRES = [(-80.18, 24.26), (-81.45, -23.96), (-29.42, 9.03), (-29.42, -18.88)]
bosses = s3d.at(s3d.cylinder("Boss", 2 * POST_RADIUS, POST_HEIGHT), on=[s3d.Frame((x, y, FLOOR_THICKNESS)) for x, y in POST_CENTRES])
s3d.join(tray, bosses)
s3d.hole(tray, 2 * POST_HOLE_RADIUS, depth=POST_HEIGHT, on=[s3d.Frame((x, y, FLOOR_THICKNESS + POST_HEIGHT)) for x, y in POST_CENTRES])

ledge = s3d.box("Inner ledge", LEDGE_LENGTH, WALL, LEDGE_HEIGHT)
s3d.at(ledge, x=LEDGE_LENGTH / 2 + WALL - LENGTH / 2, y=0, z=FLOOR_THICKNESS)
s3d.join(tray, ledge)