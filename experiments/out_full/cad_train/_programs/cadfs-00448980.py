import sand3d as s3d

SIDE_LENGTH = 46
HEIGHT = 25
WALL_THICKNESS = 1

shell = s3d.box("OpenSquareShell", SIDE_LENGTH, SIDE_LENGTH, HEIGHT)
s3d.pocket(shell, s3d.rect(SIDE_LENGTH - 2 * WALL_THICKNESS, SIDE_LENGTH - 2 * WALL_THICKNESS), depth=HEIGHT - WALL_THICKNESS, on=shell.face("top"))