import sand3d as s3d

WIDTH = 150.0
HEIGHT = 150.0
DEPTH = 150.0
WALL_THICKNESS = 15.0
EXTRUDE_OFFSET = 25.0

shell = s3d.extrude("HollowRectangularShell", s3d.rect(WIDTH, HEIGHT), DEPTH)
s3d.pocket(shell, s3d.rect(WIDTH - 2 * WALL_THICKNESS, HEIGHT - 2 * WALL_THICKNESS), depth=DEPTH, on=shell.face("top"))