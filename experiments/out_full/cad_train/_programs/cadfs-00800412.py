import sand3d as s3d

LENGTH = 95.5
WIDTH = 57.5
HEIGHT = 25.0
WALL = 1.5
FLOOR = 2.0
SIDE_OPENING_WIDTH = 7.5
SIDE_OPENING_HEIGHT = 10.0

tray = s3d.box("Tray", LENGTH, WIDTH, HEIGHT)
cavity = s3d.at(s3d.box("Cavity", LENGTH - 2 * WALL, WIDTH - 2 * WALL, HEIGHT), z=FLOOR)
s3d.cut(tray, cavity)
side_opening = s3d.at(s3d.box("Side opening", SIDE_OPENING_WIDTH, 2 * WALL, SIDE_OPENING_HEIGHT), y=-WIDTH / 2 + WALL / 2)
s3d.cut(tray, side_opening)