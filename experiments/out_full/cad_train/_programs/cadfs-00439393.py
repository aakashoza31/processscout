import sand3d as s3d

WIDTH = 42.5 * 2
HEIGHT = 90
DEPTH = 20
WALL_THICKNESS = 15
Y_CENTER = -2.52
CAVITY_DEPTH = DEPTH - WALL_THICKNESS
CAVITY_WIDTH = WIDTH - 2 * WALL_THICKNESS
CAVITY_HEIGHT = HEIGHT - 2 * WALL_THICKNESS

shell = s3d.extrude("Shelled rectangular solid", s3d.rect(WIDTH, HEIGHT), DEPTH)
s3d.pocket(shell, s3d.rect(CAVITY_WIDTH, CAVITY_HEIGHT), depth=CAVITY_DEPTH, on=shell.face("top"))